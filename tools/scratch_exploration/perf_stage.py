import json, re, sys, collections
m = json.load(open(sys.argv[1], encoding='utf-8')); id2n = m['mapIds']
W = {w['name']: w for w in m['workflows']}
def struct(name):
    w = W[name]; T = {t['name']: t for t in w['tasks']}
    out = collections.defaultdict(list)
    for f in w['flows']: out[f['from']].append(f['to'])
    maps = [t for t in w['tasks'] if t['type'] == 'MappingTask']
    gws = [(n, len(v)) for n, v in out.items() if T[n]['type'] == 'ParallelAndGatewayTask']
    # longest path counted in mapping tasks (DAG assumed; guard cycles)
    memo = {}
    def lp(n, seen=()):
        if n in memo: return memo[n]
        if n in seen: return 0
        best = max([lp(x, seen + (n,)) for x in out[n]] or [0])
        memo[n] = best + (1 if T[n]['type'] == 'MappingTask' else 0); return memo[n]
    start = next(t['name'] for t in w['tasks'] if t['type'] == 'StartTask')
    return len(maps), gws, lp(start)
print('%-26s %5s %-14s %s' % ('workflow', 'maps', 'longest chain', 'parallel gateways (fan-out)'))
for n in ('wf_source_wise', 'wf_data_cleansing', 'wf_cust_all_to_ldg', 'wf_ldg_pt_dq_mdm', 'wf_ref_mdm_dq', 'wf_hist_surrounding', 'wf_profiling', 'wf_customer', 'wf_core_banking'):
    if n in W:
        a, g, l = struct(n); print('%-26s %5d %-14s %s' % (n, a, str(l) + ' mappings', g))
