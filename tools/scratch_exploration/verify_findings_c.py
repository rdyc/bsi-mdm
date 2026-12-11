import json, re, collections, os
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
F = {f['id']: f for f in json.load(open(os.path.join(here, '..', 'tmp', 'findings.json'), encoding='utf-8'))['findings']}
MP = {x['name']: x for x in M['mappings']}; T = {t['name']: t for t in M['tables']}
def show(k, *a): print(k.ljust(7), *a)
# F-02: GELAR in tables
def has(tn, col): return tn in T and any(c['name'].upper() == col for c in T[tn]['columns'])
stg = [n for n in T if n.upper().startswith('STG_')]; show('F-02', 'STG_* tables', len(stg), 'with GELAR_DEPAN', sum(has(n,'GELAR_DEPAN') for n in stg))
land = sorted(n for n in T if re.match(r'C_LDG_CUSTOMER_(?!.*_STG)', n.upper())); mid = sorted(n for n in T if re.match(r'C_LDG_CUSTOMER_.*_STG$', n.upper()))
show('F-02', 'landing C_LDG_CUSTOMER_* (no _STG):', len(land), 'with GELAR', sum(has(n,'GELAR_DEPAN') for n in land), '| in-between _STG:', len(mid), 'with GELAR', sum(has(n,'GELAR_DEPAN') for n in mid), '| CUSTOMER_ALL has GELAR:', has('CUSTOMER_ALL','GELAR_DEPAN'))
# F-08 / F-11 : targetCols with no sources
c = [c for c in MP['m_cust_all']['targetCols'] if c['col']=='NAMA_PASANGAN_NO_TITLE']; show('F-08', 'NAMA_PASANGAN_NO_TITLE sources', c[0]['sources'] if c else None, 'logic', (c[0]['logic'] if c else '')[:2])
nosrc = collections.Counter(c['col'] for n, x in MP.items() if n.startswith('m_prf_') for c in x['targetCols'] if not c['sources'] and not c['logic'])
show('F-11', 'm_prf_* columns without source:', dict(nosrc), '| mappings:', sum(1 for n in MP if n.startswith('m_prf_')))
show('F-11', 'finding objects:', F['F-11']['objects'], '| m_prf_view_customer_360_bak in mappings:', 'm_prf_view_customer_360_bak' in MP)
# F-13 str->date: show a case and verify no TO_DATE
r = F['F-13']['rows'][:1]; show('F-13', r)
for r in F['F-13']['rows'][:3]:
    c = next(c for c in MP[r['mapping']]['targetCols'] if c['target']==r['target'] and c['col']==r['column']); show('F-13', r['mapping'], r['target'], r['column'], c['srcDet'], '| logic has TO_DATE:', bool(re.search('TO_DATE', ' '.join(c['logic']), re.I)), '| db', c['dbType'])
# F-23 ROWID
rw = F['F-23']['rows']; show('F-23', 'rows', len(rw), 'ROWID_OBJECT', sum(1 for i in rw if i['column']=='ROWID_OBJECT'), 'kinds', collections.Counter(i['kind'] for i in rw))
show('F-23', collections.Counter((i['srcType'], i['dbType']) for i in rw).most_common(4))
# F-14 'always NULL' check: ports with no upstream link
show('F-14', 'dead inputs per mapping:', {n: len(MP[n]['deadInputs']) for n in ('m_cust_all','CopyOf_m_cust_all','m_cust_all_rec','CopyOf_m_int_hc_asscend')})
# F-03 verify position 101/102 straight from model SQL order
x = MP['m_NOS_CLASSIC_GADAI']; s = [t for t in x['transformations'] if t['type']=='SourceTx' and (t['dsoAttrs'] or {}).get('sqlQuery')]
q = re.sub(r'\s+', ' ', s[0]['dsoAttrs']['sqlQuery']); cols = [p for p in s[0].get('ports', [])]
show('F-03', 'ports', len(cols), cols[98:103], '| sql tail:', q[q.lower().rfind('processed_date')-40:][:90])
