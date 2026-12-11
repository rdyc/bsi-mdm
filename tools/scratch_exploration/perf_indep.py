import json, sys, re, collections
m = json.load(open(sys.argv[1], encoding='utf-8')); id2n = m['mapIds']; M = {x['name']: x for x in m['mappings']}
W = {w['name']: w for w in m['workflows']}
def rw(wf):
    r = set(); wr = set()
    for t in W[wf]['tasks']:
        if t['type'] != 'MappingTask': continue
        x = M.get(id2n.get(t['mapping_id']))
        if not x: continue
        for tx in x['transformations']:
            tb = (tx.get('table') or tx['name']).upper()
            if tx['type'] == 'SourceTx': r.add((tb, tx.get('conn')))
            if tx['type'] == 'TargetTx': wr.add((tb, tx.get('conn')))
            if tx['type'] == 'LookupTx': r.add((((tx.get('lookupTable') or tx['name']).upper()), tx.get('lookupConn')))
    return r, wr
names = ['wf_clone_dwh_dev', 'wf_ref_mdm_dq', 'wf_customer', 'wf_core_banking']
data = {n: rw(n) for n in names}
for n in names: print('%-18s reads %3d tables, writes %3d tables' % (n, len(data[n][0]), len(data[n][1])))
print()
for i, a in enumerate(names):
    for b in names[i+1:]:
        ra, wa = data[a]; rb, wb = data[b]
        # a conflict is: one writes what the other reads or writes (the shared control table is listed separately)
        c1 = {x for x in wa & rb}; c2 = {x for x in wb & ra}; c3 = {x for x in wa & wb}
        ctl = {x for x in (c1 | c2 | c3) if 'TABLE_REFRESH_CONTROL' in x[0]}
        real = (c1 | c2 | c3) - ctl
        print('%-18s vs %-18s | real data overlap: %-3s %s | only the control table: %s' % (a, b, len(real), sorted(real)[:3], bool(ctl)))
