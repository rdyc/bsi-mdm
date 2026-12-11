import json, re, collections, os
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
F = {f['id']: f for f in json.load(open(os.path.join(here, '..', 'tmp', 'findings.json'), encoding='utf-8'))['findings']}
MP = {x['name']: x for x in M['mappings']}; W = {w['name']: w for w in M['workflows']}
id2n = M['mapIds']
def show(k, *a): print(k.ljust(8), *a)

# F-06 environment
show('F-06', 'project', M['meta']['project'], 'annotation', M['meta']['projectAnn'], 'source file', M['meta']['source'])
wv = {v['name']: v['initial'] for w in M['workflows'] for v in w['vars'] if v['name'] in ('v_service_name','v_domain_name','v_mrs_name','v_user')}
show('F-06', {k: v for k, v in wv.items()})
show('F-06', 'connections', [(c.get('name'), c.get('id')) for c in M['connections'] if 'tg' in (c.get('name') or '').lower() or 'stg' in (c.get('name') or '').lower()][:6])

# F-02 counts
tb = {t['name'] for t in M['tables']}
stg = sorted(n for n in tb if re.match(r'(?i)C_LDG_CUSTOMER_.*_STG$', n)); lc = sorted(n for n in MP if re.match(r'm_ldg_customer_', n))
show('F-02', 'C_LDG_CUSTOMER_*_STG tables', len(stg), '| m_ldg_customer_* mappings', len(lc), '| text says 15 and 14')
mc = MP['m_cust_all']
g = [p for t in mc['transformations'] if t['type']=='ExpressionTx' for p in (t.get('exprs') or [])]
show('F-02', 'm_cust_all unconnected GELAR ports (model deadInputs):', sum(1 for d in mc['deadInputs'] if 'GELAR' in str(d)), '| text says 32')
show('F-07', 'union branches in m_cust_all:', sum(1 for t in mc['transformations'] if t['type']=='SourceTx'), '| text says 20')

# F-04 / F-35
ch = [t for t in W['wf_main']['tasks'] if re.search(r'startWorkflow', t.get('command') or '')]
show('F-04', 'wf_main child workflows', len(ch), 'with -w', sum(1 for t in ch if re.search(r'(^|\s)-w(\s|$)', t['command'])), '| source wf', sum(1 for t in ch if re.search(r'-wf\s+wf_source_', t['command'])))
mt = [t for t in W['wf_main']['tasks'] if t['type']=='MappingTask']
bk = ('m_get_wf_status','m_write_status','m_get_last_update_date','m_get_last_update_date_ms','m_cek_status_dwh_repl')
show('F-35', 'wf_main mapping tasks', len(mt), 'bookkeeping', sum(1 for t in mt if id2n.get(t['mapping_id']) in bk))
cnt = collections.Counter(id2n.get(t['mapping_id']) for w in M['workflows'] for t in w['tasks'] if t['type']=='MappingTask'); show('F-35', {k: cnt[k] for k in bk}, 'total', sum(cnt[k] for k in bk))

# F-21 pushdown / optimisation level / mapping tasks
pd = [x['name'] for x in M['mappings'] if x.get('pushdown')]; show('F-21', 'pushdown mappings', len(pd), 'of', len(M['mappings']), collections.Counter(x['pushdown'] for x in M['mappings'] if x.get('pushdown')))
show('F-21', 'mapping tasks total', cnt and sum(1 for w in M['workflows'] for t in w['tasks'] if t['type']=='MappingTask'), '| text says 378')

# F-30 duplicates in evidence
ev = F['F-30']['evidence'].split(', '); show('F-30', 'objects', len(F['F-30']['objects']), 'unique', len(set(F['F-30']['objects'])), '| evidence repeats:', [k for k,v in collections.Counter(ev).items() if v>1][:3])
# F-34 lookups per profiling mapping
mpl = {p['name']: p for p in M['mapplets']}
def nlk(x):
    n = sum(1 for t in x['transformations'] if t['type']=='LookupTx')
    for t in x['transformations']:
        if t['type']=='MappletTx' and t.get('mapplet') in mpl: n += sum(1 for y in mpl[t['mapplet']]['transformations'] if y['type']=='LookupTx')
    return n
pr = {n: nlk(x) for n, x in MP.items() if n.startswith('m_prf_')}; show('F-34', 'lookups per m_prf_* mapping', collections.Counter(pr.values()), 'count', len(pr))
mt_types = collections.Counter(t['type'] for t in MP['m_prf_appel']['transformations']); show('F-34', dict(mt_types))
