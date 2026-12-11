import os, re
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'findings.py')
s = open(p, encoding='utf-8').read()
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80])
    s = s.replace(old, new)

# ---- F-02
sub("""    stg_lack = [t['table'] for mp in m['mappings'] if mp['name'].startswith('m_cust_all_to_ldg_') for t in mp['transformations'] if t['type'] == 'TargetTx' and 'CUSTOMER' in t['table']]
""", """    stg_lack = sorted({t['table'] for mp in m['mappings'] if mp['name'].startswith('m_cust_all_to_ldg_') for t in mp['transformations'] if t['type'] == 'TargetTx' and 'CUSTOMER' in t['table']})
    _tdef = {t['name']: t for t in m['tables']}
    _has_g = lambda tn: tn in _tdef and any(c['name'].upper() == 'GELAR_DEPAN' for c in _tdef[tn]['columns'])
    _mc = mp_of('m_cust_all')
    _srcs = [t['table'] for t in _mc['transformations'] if t['type'] == 'SourceTx'] if _mc else []
    _src_with = [t for t in _srcs if _has_g(t)]
""")
sub("""'GELAR_DEPAN / GELAR_BELAKANG exist in every STG_* table and in every C_LDG_CUSTOMER_* landing table (the MDM side), but NOT in CUSTOMER_ALL or in the %d C_LDG_CUSTOMER_*_STG tables in between. '
        'In m_cust_all %d Expression input ports named GELAR_* have no source (they are not read from STG and are not written to CUSTOMER_ALL). '""",
    """'GELAR_DEPAN / GELAR_BELAKANG exist in %d of the %d staging tables that m_cust_all reads and in the C_LDG_CUSTOMER_* landing tables (the MDM side), but NOT in CUSTOMER_ALL or in the %d C_LDG_CUSTOMER_*_STG tables in between. '
        'In m_cust_all %d Expression input ports named GELAR_* have no source (they are not read from STG and are not written to CUSTOMER_ALL). '""")
sub("""% (len(stg_lack), len(gel), len({a['mapping'] for a in gl_ldg})),
        'm_cust_all: %d unconnected GELAR ports;""", """% (len(_src_with), len(_srcs), len(stg_lack), len(gel), len({a['mapping'] for a in gl_ldg})),
        'm_cust_all: %d unconnected GELAR ports;""")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
