import json, re, sys, collections
m = json.load(open(sys.argv[1], encoding='utf-8')); id2n = m['mapIds']; wn = sys.argv[2]
w = next(x for x in m['workflows'] if x['name'] == wn); T = {t['name']: t for t in w['tasks']}
out = collections.defaultdict(list)
for f in w['flows']: out[f['from']].append(f)
start = next(t['name'] for t in w['tasks'] if t['type'] == 'StartTask')
def lab(n):
    t = T[n]
    return ('MAP ' + (id2n.get(t['mapping_id']) or '?')) if t['type'] == 'MappingTask' else t['type'].replace('Task', '')
seen = set(); level = [start]; i = 0
while level and i < 14:
    row = []; nxt = []
    for n in level:
        if n in seen: continue
        seen.add(n); row.append(n); nxt += [f['to'] for f in out[n]]
    if row: print('L%02d (%2d)' % (i, len(row)), ' | '.join(lab(n) for n in row)[:330])
    level = nxt; i += 1
