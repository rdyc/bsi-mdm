import json, re, collections, os, glob
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
MP = {x['name']: x for x in M['mappings']}; T = {t['name']: t for t in M['tables']}; id2n = M['mapIds']; W = {w['name']: w for w in M['workflows']}
def show(k, *a): print(k.ljust(7), *a)
# F-11 properly: target columns with no sources in m_prf_*
c = collections.defaultdict(list)
for n, x in MP.items():
    if n.startswith('m_prf_'):
        for t in x['targetCols']:
            if not t['sources']: c[t['col']].append(n)
show('F-11', {k: len(v) for k, v in c.items()}, '| of', sum(1 for n in MP if n.startswith('m_prf_')), 'profiling mappings')
# F-02: which STG_ tables carry GELAR
has = lambda tn: any(col['name'].upper()=='GELAR_DEPAN' for col in T[tn]['columns'])
stg = sorted(n for n in T if n.upper().startswith('STG_')); show('F-02', 'STG tables with GELAR:', [n for n in stg if has(n)][:20])
show('F-02', 'STG tables without GELAR (sample):', [n for n in stg if not has(n)][:12])
src = [t for t in MP['m_cust_all']['transformations'] if t['type']=='SourceTx']; show('F-02', 'm_cust_all source tables', len(src), [t['table'] for t in src][:5])
show('F-02', 'those sources with GELAR column:', sum(1 for t in src if t['table'] in T and has(t['table'])), 'of', len(src))
# F-20 wf_customer
def tabs(wf):
    out = []
    for t in W[wf]['tasks']:
        if t['type']=='MappingTask':
            x = MP.get(id2n.get(t['mapping_id']))
            for tx in (x['transformations'] if x else []):
                if tx['type'] in ('SourceTx','TargetTx'): out.append((x['name'], tx['type'], (tx.get('table') or tx['name'])))
    return out
show('F-20', 'wf_customer tables:', tabs('wf_customer'))
# F-09 control chars
ctrl = re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f]'); n = 0; ms = set(); chars = collections.Counter()
for p in M['mapplets']:
    for t in p['transformations']:
        for e in t.get('exprs', []) or []:
            if ctrl.search(e['expr']): n += 1; ms.add(p['name']); chars.update(hex(ord(ch)) for ch in ctrl.findall(e['expr']))
show('F-09', 'expressions', n, 'mapplets', len(ms), chars)
# F-16 profile binding mismatch
bad = collections.Counter()
mid = {p['id']: p['name'] for p in M['mapplets']}
for p in M['profiles']:
    for r in p['rules']:
        mn = mid.get(r['ruleMapplet'])
        if mn and mn != r['name']: bad[(r['name'], mn)] += 1
show('F-16', dict(bad))
# F-18 dic duplicates
import io
f = os.path.join(here, '..', '..', 'src', 'IDQ_Cleansing', 'Reference_Gelar_Belakang.dic')
rows = [l.rstrip('\r\n').split('|') for l in open(f, encoding='utf-8-sig', errors='replace')] if os.path.exists(f) else []
vm = collections.defaultdict(set)
for r in rows:
    if len(r) >= 3:
        std = r[1].strip() if len(r) > 1 else ''
        for v in r[2:]:
            if v.strip(): vm[v.strip().upper()].add(std)
show('F-18', 'dic exists', os.path.exists(f), 'lines', len(rows), 'variants under >1 standard:', {k: sorted(v) for k, v in vm.items() if len(v) > 1} and len([k for k, v in vm.items() if len(v) > 1]))
show('F-18', 'sample row:', rows[:2])
