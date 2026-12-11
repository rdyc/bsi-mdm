import json, sys, re, collections
m = json.load(open(sys.argv[1], encoding='utf-8')); id2n = m['mapIds']
W = {w['name']: w for w in m['workflows']}
def order(name):
    w = W[name]; T = {t['name']: t for t in w['tasks']}; out = collections.defaultdict(list)
    for f in w['flows']: out[f['from']].append(f['to'])
    start = next(t['name'] for t in w['tasks'] if t['type'] == 'StartTask')
    lv = [start]; seen = set(); res = []
    while lv:
        nxt = []; row = []
        for n in lv:
            if n in seen: continue
            seen.add(n)
            t = T[n]; c = t.get('command') or ''
            mm = re.search(r'startWorkflow.*?-wf\s+(\S+)', c)
            if mm: row.append(mm.group(1))
            elif t['type'] == 'MappingTask' and id2n.get(t['mapping_id']) not in ('m_get_wf_status', 'm_write_status'): row.append('MAP:' + id2n.get(t['mapping_id'], '?'))
            nxt += [x for x in out[n] if 'FAILED' not in (T[x].get('command') or '')]
        if row: res.append(row)
        lv = nxt
    return res
for n in sys.argv[2:]:
    print('=== %s' % n)
    for i, row in enumerate(order(n), 1):
        print('  step %2d: %s' % (i, (' + '.join(row[:6]) + (' + ... (%d)' % len(row) if len(row) > 6 else ''))[:200]))
