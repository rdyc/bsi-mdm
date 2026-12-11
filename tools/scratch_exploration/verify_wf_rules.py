import json, re, collections, os
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
F = json.load(open(os.path.join(here, '..', 'tmp', 'findings.json'), encoding='utf-8'))['findings']
for f in F:
    if f['title'].startswith(('Command output', 'Command tasks use')): print(f['id'], f['detail'][:330]); print('   EV:', f['evidence'][:240])
cmds = [(w['name'], t) for w in M['workflows'] for t in w['tasks'] if t['type'] == 'CommandTask']
rel = [(n, t) for n, t in cmds if re.search(r'(^|[\s>;(])(~/|\./|\.\./)', t['command'] or '')]
print('relative-path commands:', len(rel), collections.Counter(re.search(r'(~/|\./|\.\./)[\w.]*', t['command']).group(0) for n, t in rel).most_common(4))
cut = [(n, t) for n, t in cmds if re.search(r'\b(cat|head|tail)\b', t['command'] or '')]
print('commands with cat/head/tail:', len(cut))
for n, t in cut[:3]: print('  ', n, t['name'], re.sub(r'(-(?:pd|pda)\s+)\S+', r'\1***', (t['command'] or ''))[:110], '| outBindings', t['outBindings'])
print('command outputs captured into a variable:', collections.Counter(o['source'] for n, t in cmds for o in t['outBindings']))
