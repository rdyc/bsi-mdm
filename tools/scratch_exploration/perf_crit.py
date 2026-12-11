import json, sys, re, collections
m = json.load(open(sys.argv[1], encoding='utf-8')); id2n = m['mapIds']
W = {w['name']: w for w in m['workflows']}
w = W['wf_main']; T = {t['name']: t for t in w['tasks']}
# the ordered stages = the startWorkflow commands in flow order along the success path
out = collections.defaultdict(list)
for f in w['flows']: out[f['from']].append(f)
start = next(t['name'] for t in w['tasks'] if t['type'] == 'StartTask')
order = []; seen = set(); frontier = [start]
while frontier:
    nxt = []
    for n in frontier:
        if n in seen: continue
        seen.add(n); t = T[n]
        mm = re.search(r'-wf\s+(\S+)', t.get('command') or '')
        if mm and 'startWorkflow' in (t.get('command') or ''): order.append((n, mm.group(1)))
        for f in out[n]:
            if 'FAILED' in (T[f['to']].get('command') or ''): continue
            nxt.append(f['to'])
    frontier = nxt
print('wf_main start order of child workflows (each waits for the one before, except the fan-out groups):')
grp = []; prev = None
src = [c for _, c in order if c.startswith('wf_source_')]
for _, c in order:
    if c.startswith('wf_source_'):
        if prev != 'src': print('  [parallel group] %d source workflows' % len(src)); prev = 'src'
        continue
    print('  ->', c); prev = c
