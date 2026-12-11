import json, re, collections, os, csv
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
MP = {x['name']: x for x in M['mappings']}; T = {t['name']: t for t in M['tables']}; id2n = M['mapIds']; W = {w['name']: w for w in M['workflows']}
def show(k, *a): print(k.ljust(7), *a)
# F-20 wf_customer: full table list
tb = set()
for t in W['wf_customer']['tasks']:
    if t['type']=='MappingTask':
        for tx in MP[id2n[t['mapping_id']]]['transformations']:
            if tx['type'] in ('SourceTx','TargetTx'): tb.add((tx['type'][:3], tx.get('table') or tx['name']))
show('F-20', sorted(tb))
# F-11 PROCESSED_DATE
c = [t for t in MP['m_prf_appel']['targetCols'] if t['col']=='PROCESSED_DATE'][0]; show('F-11', 'PROCESSED_DATE', c['sources'], c['logic'][:2], c['const'])
# F-02: m_cust_all GELAR ports by branch and whether the branch's source table has GELAR
mc = MP['m_cust_all']
dead = [d for d in mc['deadInputs'] if 'GELAR' in str(d)]; show('F-02', 'dead GELAR sample', dead[:2])
byb = collections.Counter(str(d).split('.')[0] if isinstance(d, str) else d.get('tx') for d in dead); show('F-02', dict(byb))
# F-18 proper CSV
f = os.path.join(here, '..', '..', 'src', 'IDQ_Cleansing', 'Reference_Gelar_Belakang.dic')
vm = collections.defaultdict(set); n = 0
for r in csv.reader(open(f, encoding='utf-8-sig', errors='replace', newline='')):
    if not r: continue
    n += 1
    std = (r[0] or '').strip()
    for v in r[1:]:
        if v.strip(): vm[v.strip().upper()].add(std)
show('F-18', 'rows', n, 'variants under 2+ standards:', len([k for k,v in vm.items() if len(v)>1]), {k: sorted(v) for k,v in vm.items() if len(v)>1 and k in ('SPO.','MBA.','S.BC.IP.','SMHK.','AP.')})
show('F-18', 'first rows', list(csv.reader(open(f, encoding='utf-8-sig', errors='replace', newline='')))[:2][0][:4])
