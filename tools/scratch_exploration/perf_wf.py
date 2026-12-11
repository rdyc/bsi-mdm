import json, sys, re, collections
p = sys.argv[1]; wfn = sys.argv[2]
m = json.load(open(p, encoding='utf-8'))
id2n = m['mapIds']
w = next(x for x in m['workflows'] if x['name'] == wfn)
T = {t['name']: t for t in w['tasks']}
out = collections.defaultdict(list); inn = collections.defaultdict(list)
for f in w['flows']:
    out[f['from']].append(f); inn[f['to']].append(f)
def lab(t):
    if t['type'] == 'MappingTask': return 'MAP ' + (id2n.get(t['mapping_id']) or '?')
    if t['type'] == 'CommandTask':
        c = t['command'] or ''; mm = re.search(r'-wf\s+(\S+)', c)
        if mm: return 'CMD wf ' + mm.group(1) + (' (wait)' if re.search(r'-w\s+true|-wait', c) else ' (NO wait)')
        mm = re.search(r'-opn\s+"?([^"\s]+)', c)
        if mm: return 'CMD profile ' + mm.group(1).split('/')[-1]
        return 'CMD ' + c[:60]
    return t['type'].replace('Task', '')
print('workflow', wfn, '| tasks', len(w['tasks']), '| flows', len(w['flows']))
# walk from start, print the structure level by level
start = next(t['name'] for t in w['tasks'] if t['type'] == 'StartTask')
seen = set(); level = [start]; n = 0
while level and n < 40:
    nxt = []
    row = []
    for x in level:
        if x in seen: continue
        seen.add(x); row.append(x)
        for f in out[x]: nxt.append(f['to'])
    if row: print('L%02d'%n, ' | '.join('%s [%s]'%(x, lab(T[x])) for x in row)[:520])
    level = nxt; n += 1
