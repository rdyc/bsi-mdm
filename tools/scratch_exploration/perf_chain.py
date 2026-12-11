import json, re, sys, collections
def load(p): return json.load(open(p, encoding='utf-8'))
def children(w):
    out = []
    for t in w['tasks']:
        c = t.get('command') or ''
        mm = re.search(r'startWorkflow.*?-wf\s+(\S+)', c)
        if mm: out.append(mm.group(1))
    return out
def maxpar(w):
    """largest number of tasks that can start together after a parallel gateway = widest fan-out of any gateway"""
    out = collections.defaultdict(list)
    for f in w['flows']: out[f['from']].append(f['to'])
    T = {t['name']: t for t in w['tasks']}
    best = 0
    for n, tos in out.items():
        if T[n]['type'] == 'ParallelAndGatewayTask': best = max(best, len(tos))
    return best
for tag, p in (('UAT', 'tmp/model_uat.json'), ('BSI', 'tmp/model_bsi.json')):
    m = load(p); W = {w['name']: w for w in m['workflows']}
    print('=====', tag)
    for root in ('wf_main', 'wf_main_pll', 'wf_main_independent'):
        if root not in W: print('  ', root, '-> not in this export'); continue
        w = W[root]; ch = children(w)
        print('  %-22s tasks %3d | child workflows started: %2d | widest parallel gateway: %d' % (root, len(w['tasks']), len(ch), maxpar(w)))
        print('        children:', ', '.join(ch)[:300])
