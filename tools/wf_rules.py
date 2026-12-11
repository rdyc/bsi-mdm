"""Workflow-configuration rules. Imported by findings.py.

These read the settings stored on workflows and tasks: recovery, restartability, command-task settings, variables.
They are static: the export does not show what the Data Integration Service does on a failure, so every finding is Needs verification
unless the export itself holds the contradiction.
"""
import re, collections


def _used_vars(w):
    """Variable names a workflow actually reads or writes: commands, conditions, expressions, bindings, outputs."""
    txt = ' '.join([(t['command'] or '') for t in w['tasks']] + [(f['cond'] or '') for f in w['flows']] + [a['expr'] for t in w['tasks'] for a in t['assign']])
    s = set(re.findall(r'\$\{var:(\w+)\}', txt)) | set(re.findall(r'\$var:(\w+)', txt)) | set(re.findall(r'\b(v_\w+)\b', txt))
    s |= {re.sub(r'^\$\{var:|\}$', '', b['value']) for t in w['tasks'] for b in t['bindings'] if b['value'] and b['value'].startswith('${var:')}
    s |= {o['to'] for t in w['tasks'] for o in t['outBindings'] if o['to']}
    s |= {a.get('var') for t in w['tasks'] for a in t['assign'] if a.get('var')}
    return s


def run(m, add):
    W = {w['name']: w for w in m['workflows']}
    if not W: return
    rec = lambda w: (w['chars'][0].get('enableRecovery') == 'true') if w.get('chars') else False
    auto = lambda w: (w['chars'][0].get('enableAutoRecovery') == 'true') if w.get('chars') else False
    id2n = m['mapIds']

    # ---------------------------------------------------------------- 1. recovery on, but tasks marked not restartable
    clash = {n: [t['name'] for t in w['tasks'] if t['notes'].get('allowtaskrestart') == 'false'] for n, w in W.items() if rec(w)}
    clash = {n: v for n, v in clash.items() if v}
    if clash:
        add('Medium', 'Orchestration', 'Recovery is on, but some mapping tasks are marked not restartable',
            sorted(clash),
            'In %d workflows recovery is enabled (enableRecovery=true) and %d mapping tasks inside them carry allowtaskrestart=false. '
            'The two settings pull in opposite directions: the workflow can be recovered, but these tasks are flagged as not to be run again. '
            'What the Data Integration Service does with such a task when it recovers the workflow is a product behaviour that the export does not show.'
            % (len(clash), sum(len(v) for v in clash.values())),
            '; '.join('%s: %d task(s), e.g. %s' % (n, len(v), v[0]) for n, v in sorted(clash.items(), key=lambda kv: -len(kv[1]))[:6]),
            'Decide per task whether it can be repeated safely. If it can, set allowtaskrestart to true. If it cannot (for example it appends rows), keep it false and write down how a failed run is recovered. Test one failure in a non-production domain.',
            'Needs verification')

    # ---------------------------------------------------------------- 2. orchestrators without recovery
    main = [n for n in ('wf_main', 'wf_main_independent', 'wf_run_maping') if n in W]
    norec = [n for n, w in W.items() if not rec(w)]
    if norec:
        top = [n for n in norec if n in main or n.startswith('wf_main')]
        add('Low', 'Orchestration', 'Recovery is not enabled on %d of %d workflows' % (len(norec), len(W)),
            norec,
            'enableRecovery is not set on %d workflows, including %s. %d workflows have it on and %d also set auto-recovery. '
            'Without recovery, a workflow that fails part-way is started again from the beginning, so the stages that already finished run a second time. '
            'Whether that matters depends on how long they take and whether they can be repeated; the export shows neither. '
            'Note: wf_main starts its stages with infacmd and waits, so the children could have their own recovery while the parent does not.'
            % (len(norec), ', '.join(top[:5]) or 'none of the wf_main workflows',
               sum(1 for w in W.values() if rec(w)), sum(1 for w in W.values() if auto(w))),
            ', '.join(norec[:10]) + (' ...' if len(norec) > 10 else ''),
            'List which workflows are meant to be restarted from the point of failure and turn recovery on for those. Check with the operations team how a failed wf_main run is restarted today.',
            'Needs verification')

    # ---------------------------------------------------------------- 3. command output that is captured into a variable
    cmds = [(n, t) for n, w in W.items() for t in w['tasks'] if t['type'] == 'CommandTask' and t.get('cmdCfg') is not None]
    cap = []
    for n, t in cmds:
        if not any(o['source'] == 'stdOut' for o in t['outBindings']): continue
        lim = int(t['cmdCfg'].get('stdOutLength') or 0)
        cutn = re.search(r'cut\s+-c\s*1-(\d+)', t['command'] or '')
        asked = int(cutn.group(1)) if cutn else None
        cap.append((n, t, lim, asked))
    over = [c for c in cap if c[3] and c[3] > c[2]]
    if over:
        add('Low', 'Orchestration', 'A command asks for more output than the task captures',
            sorted({n for n, *_ in over}),
            '%d command task(s) keep their output in a workflow variable. %s '
            'Anything past the capture limit is dropped before the workflow reads it. The export does not show how long the real output is.'
            % (len(cap), ' '.join('%s/%s limits the command to %d characters (cut -c1-%d) but the task captures only %d (stdOutLength).' % (n, t['name'], a_, a_, l_) for n, t, l_, a_ in over)),
            '; '.join('%s/%s: captures %d, command allows %d' % (n, t['name'], l_, a_) for n, t, l_, a_ in over),
            'Raise stdOutLength to at least the length the command can print, or shorten the output in the command. Check that the status text is not cut in a real run.',
            'Needs verification')

    # ---------------------------------------------------------------- 5. declared variables that nothing uses
    unused = {}
    for n, w in W.items():
        u = _used_vars(w)
        un = [v['name'] for v in w['vars'] if v['name'] not in u]
        if un: unused[n] = (un, len(w['vars']))
    tot = sum(len(v[0]) for v in unused.values())
    if tot >= 10:
        worst = sorted(unused.items(), key=lambda kv: -len(kv[1][0]))[:5]
        add('Low', 'Hygiene', '%d workflow variables are declared but never read or written' % tot,
            sorted(unused),
            '%d variables in %d of %d workflows are not used in any command, expression, condition, binding or output of the workflow that declares them. '
            'Most sit in the wf_main_pll_* and recover workflows, which look like copies of wf_main with its full variable list kept. '
            'They do no harm, but they make each workflow harder to read and to compare with its parent.'
            % (tot, len(unused), len(W)),
            '; '.join('%s: %d of %d' % (n, len(v[0]), v[1]) for n, v in worst),
            'Remove the unused variables when the workflows are next changed.',
            'Confirmed in export')
