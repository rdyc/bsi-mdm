"""Troubleshooting guide, generated from the model so it cannot drift from the export.

Three views for someone who has a failed or wrong run in front of them:
  1. by workflow  : who starts it, what it runs in order, how it decides to stop, which status variable / log file belongs to which step
  2. by table     : which mappings read or write it, and which workflow runs each mapping
  3. by symptom   : a short checklist per kind of problem, pointing at the pages that answer it

Everything here is read from model.json and findings.json. Nothing about run behaviour is claimed: where the export does not
say what happens at run time, the text says so.
"""
import re, collections


def _order(w):
    """Tasks of a workflow in the order the flow graph reaches them (breadth first from the first task)."""
    out = collections.defaultdict(list)
    for f in w['flows']: out[f['from']].append(f)
    first = next((t['name'] for t in w['tasks'] if t['id'] == w.get('first')), None) or (w['tasks'][0]['name'] if w['tasks'] else None)
    seen = []; q = [first] if first else []
    while q:
        n = q.pop(0)
        if n in seen: continue
        seen.append(n); q += [f['to'] for f in out[n]]
    rest = [t['name'] for t in w['tasks'] if t['name'] not in seen]      # tasks the graph does not reach
    return seen + rest, out


def build(m, F, esc, table, page, f_by_obj, fm):
    """Return the Markdown text of the troubleshooting guide."""
    W = {w['name']: w for w in m['workflows']}; MP = {x['name']: x for x in m['mappings']}; id2n = m['mapIds']
    starts = collections.defaultdict(list)                               # workflow -> workflows that start it
    for w in m['workflows']:
        for t in w['tasks']:
            mm = re.search(r'startWorkflow.*?-wf\s+(\S+)', t.get('command') or '')
            if mm: starts[mm.group(1)].append((w['name'], t['name']))
    inapp = collections.defaultdict(list)
    wid = {w['id']: w['name'] for w in m['workflows']}
    for a in m['apps']:
        for f in a['features']:
            if f.get('workflow') in wid: inapp[wid[f['workflow']]].append(a['name'])
    ran = collections.defaultdict(list)                                  # mapping -> [(workflow, task)]
    for w in m['workflows']:
        for t in w['tasks']:
            if t['type'] == 'MappingTask' and id2n.get(t['mapping_id']): ran[id2n[t['mapping_id']]].append((w['name'], t['name']))

    L = []
    L.append('# 11 Troubleshooting guide\n')
    L.append('Use this page when a run failed, ran for too long, or loaded wrong data. Every list below is generated from the export, so it matches the other documents. '
             'The export has **no run history, logs or timings**, so this guide tells you *where to look* and *what should have happened*, not what did happen.\n')
    L.append('## Start here: which symptom do you have?\n')
    L.append(table(['Symptom', 'Where to look first'], [
        ['A workflow failed or stopped early', '[By workflow](#by-workflow) for its steps and branch conditions, then the status files under *How a failure is signalled*.'],
        ['A workflow will not start (`infacmd` error)', 'Section *Start-up problems*, and the finding "infacmd calls name an application or a workflow that is not in this export".'],
        ['A table is empty, or has old data', '[By table](#by-table): find the mapping that writes it, then the workflow that runs that mapping.'],
        ['A column holds wrong, cut or NULL values', 'The mapping page (column mapping table), and the findings on truncation, SQL column order and unconnected ports.'],
        ['The batch takes too long', 'The findings "The main workflow runs its stages one after another" and the performance findings. The export has no timings: measure first.'],
        ['A restart repeats work or skips a step', '*Recovery and restart* below.'],
    ]))

    # ------------------------------------------------------------ how a failure is signalled
    L.append('\n## How a failure is signalled\n')
    main = W.get('wf_main')
    exit_tasks = [(w['name'], t['name']) for w in m['workflows'] for t in w['tasks'] for o in t['outBindings'] if o['source'] == 'exitCode']
    sf = collections.Counter(); logs = collections.Counter()
    for w in m['workflows']:
        for t in w['tasks']:
            c = t.get('command') or ''
            for p in re.findall(r'(/[\w./-]+\.log)', c): (sf if 'status_wf' in p else logs)[p.rsplit('/', 1)[0]] += 1
    stat_maps = [n for n in ('m_get_wf_status', 'm_write_status', 'm_get_last_update_date', 'm_get_last_update_date_ms', 'm_cek_status_dwh_repl', 'm_job_log_status') if n in MP]
    L.append('Status travels through five channels in this project. When a run goes wrong, check all three, because a step can fail in one and look fine in another.\n')
    L.append(table(['Channel', 'Where', 'Written by', 'Read by'], [
        ['Exit code of `infacmd ... startWorkflow -w`', 'Variable `v_exit_code`, captured by %s only' % (', '.join('`%s/%s`' % x for x in exit_tasks) or 'no task'), 'The command task that starts a child workflow', 'Not read by the gateways: they test the `v_status_*` variables below'],
        ['Status variables `v_status_*`, `v_at_status_*`', 'Workflow variables of the parent. Gateway conditions test them (for example `$var:v_status_1=0`)', 'Mapping tasks (`taskStatus` output) and assignment tasks', 'Exclusive gateways: one branch continues, the default branch ends the workflow'],
        ['Status files', ', '.join('`%s` (%d command tasks)' % kv for kv in sf.most_common()) or '(none found)', 'Command tasks named `ct_failed_*` (`echo "<workflow> FAILED" > ...`)', 'Command tasks that `cat` or `head` the file'],
        ['Child workflow logs', ', '.join('`%s` (%d command tasks)' % kv for kv in logs.most_common()) or '(none found)', 'The `startWorkflow` command redirects its output (`> <path>.log`)', 'Command tasks such as `ct_get_info`'],
        ['Status table', '`WORKFLOW_RUNNING_STATUS`', 'Mapping `m_write_status` (%d launches)' % sum(len(ran.get(n, [])) for n in ('m_write_status',)), 'Mappings %s' % ', '.join('`%s`' % n for n in stat_maps if n != 'm_write_status')],
    ]))
    L.append('\nThe status paths are fixed text in the commands (see the finding "Status is exchanged through log files in hard-coded OS paths"). If a path does not exist or is not writable on the host that runs the command, the write can fail, and a later step may then read an old file (the export does not show how the command task reacts to that, so check the task log).\n')

    # ------------------------------------------------------------ start-up problems
    L.append('\n## Start-up problems\n')
    apps = {a['name'] for a in m['apps']}
    avals = collections.defaultdict(list)
    for w in m['workflows']:
        for v in w['vars']:
            if v['name'] == 'v_apps_name' and v['initial']: avals[v['initial']].append(w['name'])
    L.append('`infacmd wfs startWorkflow` needs the application name (`-a`), the workflow name (`-wf`), the domain and service (`-dn`, `-sn`) and a user. They come from workflow variables. Check each against the domain:\n')
    L.append(table(['Variable', 'Values in this export', 'Workflows using each value', 'Defined in this export?'], [
        ['`v_apps_name`'] + [', '.join('`%s`' % k for k in sorted(avals)), '; '.join('%s: %d' % (k, len(v)) for k, v in sorted(avals.items())), '; '.join('`%s` %s' % (k, 'yes' if k in apps else '**no**') for k in sorted(avals))],
    ] + [[('`%s`' % vn)] + [', '.join('`%s`' % x for x in sorted({v['initial'] for w in m['workflows'] for v in w['vars'] if v['name'] == vn and v['initial']})),
                            '', 'not an export object'] for vn in ('v_service_name', 'v_domain_name', 'v_mrs_name')]))
    notdef = sorted({k for k in starts if k not in W})
    if notdef:
        L.append('\nWorkflows that are started by name but not defined in this export: %s. If a start fails with "workflow not found", check these first.\n' % ', '.join('`%s`' % n for n in notdef))
    noapp = sorted(n for n in W if n not in inapp)
    if noapp:
        L.append('\nWorkflows that are in no application, so they cannot be started with `infacmd` until deployed: %s.\n' % ', '.join('`%s`' % n for n in noapp))
    L.append('\nThe password is passed as `${var:v_pwd}` in %d command tasks. A wrong or expired password makes every one of them fail the same way, so check it first when many start commands fail together. What each failure then does depends on the branch after it (see the gateways under *By workflow*).\n' %
             sum(1 for w in m['workflows'] for t in w['tasks'] if any(b['value'] == '${var:v_pwd}' for b in t['bindings'])))

    # ------------------------------------------------------------ recovery and restart
    L.append('\n## Recovery and restart\n')
    rows = []
    for n, w in sorted(W.items()):
        ch = w['chars'][0] if w['chars'] else {}
        nr = sum(1 for t in w['tasks'] if t['notes'].get('allowtaskrestart') == 'false')
        rows.append([n, ch.get('enableRecovery') or '-', ch.get('enableAutoRecovery') or '-', nr or '-', ', '.join(inapp.get(n, [])) or '**none**'])
    L.append('A failed workflow can only be recovered from the point of failure if recovery is on. A mapping task marked "not restartable" is not run again on recovery (what the service does instead is *Needs verification*). `-` means not set.\n')
    L.append(table(['Workflow', 'Recovery', 'Auto-recovery', 'Tasks not restartable', 'Application'], rows))

    # ------------------------------------------------------------ by workflow
    L.append('\n## By workflow\n')
    L.append('For each workflow: who starts it, then every step in the order the flow reaches it, with the branch conditions. A gateway shows what it tests and which branch is the default. '
             'The full settings of a workflow are on its page under `workflows/`.\n')
    for n in sorted(W):
        w = W[n]; order, out = _order(w); T = {t['name']: t for t in w['tasks']}
        by = sorted({a for a, _ in starts.get(n, [])})
        L.append('\n### `%s`\n' % n)
        L.append('Page: [workflows/%s.md](workflows/%s.md). Started by: %s. Application: %s.%s\n' % (
            n, page({'id': w['id'], 'name': n}) if False else n, ', '.join('`%s`' % x for x in by) or '(no workflow starts it)', ', '.join(inapp.get(n, [])) or '**none**',
            (' Findings that name it: %s.' % '; '.join('"%s"' % fm[i]['title'] for i in f_by_obj.get(n, []))) if f_by_obj.get(n) else ''))
        rows = []
        for i, name in enumerate(order, 1):
            t = T.get(name)
            if not t: continue
            ty = t['type'].replace('Task', '')
            if t['type'] == 'MappingTask':
                what = 'runs mapping `%s`' % id2n.get(t['mapping_id'])
                st = [o['to'] for o in t['outBindings'] if o['source'] == 'taskStatus']
                if st: what += '; status -> `%s`' % st[0]
            elif t['type'] == 'CommandTask':
                c = re.sub(r'(-(?:pd|pda)\s+)\S+', r'\1***', t.get('command') or '')
                mm = re.search(r'startWorkflow.*?-wf\s+(\S+)', c)
                if mm: what = 'starts workflow `%s`%s' % (mm.group(1), '' if mm.group(1) in W else ' (**not defined here**)')
                else: what = '`%s`' % esc(c, 110)
            elif t['type'] == 'AssignmentTask':
                what = 'sets %s' % (', '.join('`%s`' % o['to'] for o in t['outBindings'] if o['to']) or 'a variable')
            elif t['type'] in ('ExclusiveGatewayTask', 'ParallelAndGatewayTask'):
                br = []
                for f in out[name]:
                    br.append('%s%s -> `%s`' % ('default: ' if f['default'] else '', ('`%s`' % f['cond']) if f['cond'] else 'always', f['to']))
                what = ('decides: ' if t['type'] == 'ExclusiveGatewayTask' else 'runs in parallel: ') + '; '.join(br)
            elif t['type'] == 'EndTask':
                what = 'ends the workflow' + (' as **%s**' % t['endMode'].lower() if t.get('endMode') else '')
            else:
                what = ''
            rows.append([i, name, ty, what])
        L.append(table(['#', 'Task', 'Type', 'What it does'], rows))

    # ------------------------------------------------------------ by table
    L.append('\n## By table\n')
    L.append('Find a table to see which mappings write and read it, and which workflow runs each mapping. Tables used only as DUMMY placeholders are left out.\n')
    wr = collections.defaultdict(set); rd = collections.defaultdict(set)
    for x in m['mappings']:
        for t in x['transformations']:
            tb = t.get('table') or t.get('lookupTable')
            if not tb or tb.upper().startswith('DUMMY_'): continue
            if t['type'] == 'TargetTx': wr[tb].add(x['name'])
            elif t['type'] in ('SourceTx', 'LookupTx'): rd[tb].add(x['name'])
    def runner(mp):
        r = ran.get(mp, [])
        return ', '.join(sorted({w for w, _ in r})[:3]) + (' ...' if len({w for w, _ in r}) > 3 else '') if r else '**no workflow**'
    rows = []
    for tb in sorted(set(wr) | set(rd), key=str.upper):
        wm = sorted(wr.get(tb, [])); rm = sorted(rd.get(tb, []))
        rows.append(['`%s`' % tb, ', '.join('[%s](mappings/%s.md)' % (x, page(MP[x])) for x in wm[:4]) + (' (+%d)' % (len(wm) - 4) if len(wm) > 4 else '') or '-',
                     '; '.join(sorted({runner(x) for x in wm}))[:90] if wm else '-', (', '.join('[%s](mappings/%s.md)' % (x, page(MP[x])) for x in rm[:4]) + (' (+%d)' % (len(rm) - 4) if len(rm) > 4 else '')) if rm else '-'])
    L.append(table(['Table', 'Written by', 'Run by workflow', 'Read by'], rows))

    # ------------------------------------------------------------ by finding
    L.append('\n## Findings that can explain a failure\n')
    L.append('Findings are numbered by severity and renumbered on each run. Search by title in [08](08_Findings_and_Recommendations.md).\n')
    sel = [f for f in F if f['cat'] in ('Orchestration', 'Data Mapping', 'Security', 'Configuration') and f['sev'] in ('Critical', 'High', 'Medium')]
    L.append(table(['ID', 'Severity', 'Title', 'Objects'], [[f['id'], f['sev'], f['title'], ', '.join(f['objects'][:4]) + (' ...' if len(f['objects']) > 4 else '')] for f in sel]))
    L.append('\n## What this guide cannot tell you\n')
    L.append('* **What happened in a run.** There are no logs, timings, row counts or error messages in the export. Read the Developer / Monitor logs on the domain.\n'
             '* **What a stored procedure does.** Several steps run `CALL SP_...` from a pre/post SQL; the procedure bodies are not in the export.\n'
             '* **Whether the names exist in the target domain.** Applications and workflows named in commands may be deployed elsewhere.\n'
             '* **Data values.** A truncation or conversion finding says a value *could* be cut; it takes a query on the data to know.\n')
    return '\n'.join(L) + '\n'
