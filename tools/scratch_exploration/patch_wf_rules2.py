import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'wf_rules.py'); s = open(p, encoding='utf-8').read()
a = s.index("    # ---------------------------------------------------------------- 3. command tasks")
b = s.index("    # ---------------------------------------------------------------- 5. declared variables")
new = '''    # ---------------------------------------------------------------- 3. command output that is captured into a variable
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

'''
s = s[:a] + new + s[b:]
open(p, 'w', encoding='utf-8').write(s); print('ok')
