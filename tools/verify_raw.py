"""Independent spot-check: re-read raw XML (no imx.py code) and compare with generated docs."""
import re, sys, random, urllib.parse
import xml.etree.ElementTree as ET
import os
# usage: python verify_raw.py [export.xml] [docs_dir]   (defaults: ../src/MDM_BSI_UAT.xml and ../docs)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SRC = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, "src", "MDM_BSI_UAT.xml")
DOC = (os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(ROOT, "docs")) + os.sep
U = urllib.parse.unquote_plus
res = {}
for ev, el in ET.iterparse(SRC, events=('end',)):
    t = el.tag.split('}')[-1]
    if t == 'Mapping' and el.get('name') in ('m_NOS_CLASSIC_GADAI', 'm_int_loan'):
        res[el.get('name')] = [(U(d.get('name')), U(d.get('sqlQuery') or ''), [f.get('name') for f in d.iter('StructuralFeature')]) for d in el.iter('anonymousDso') if d.get('sqlQuery')]
        res[el.get('name') + '_tgt'] = [(d.get('name'), d.get('truncateTargetTable'), d.get('updateStrategy')) for d in el.iter('anonymousDso') if 'Write' in (d.get('{http://www.w3.org/2001/XMLSchema-instance}type') or '')]
        el.clear()
    elif t in ('Table', 'Workflow'): el.clear()
# 1. gadai: tail of select list in raw SQL vs ports
for name, q, feats in res['m_NOS_CLASSIC_GADAI'][:1]:
    tail = re.sub(r'\s+', ' ', q)
    i = tail.lower().rfind('processed_date')
    print('RAW SQL tail  :', tail[max(0, i - 60):i + 40])
    print('RAW PORTS 99-103:', feats[98:103])
doc = open(DOC + 'findings_dummy', 'a') if False else None
t = open(DOC + '08_Findings_and_Recommendations.md', encoding='utf-8').read()
sec = [x for x in re.split(r'(?m)^## ', t) if x.startswith('F-') and 'SQL override column order' in x.splitlines()[0]]
print('DOC finding "SQL override column order":', ('n/a (finding not present in this export)' if not sec else 'update_time' in sec[0][:1200]))
# 2. m_int_loan target flags vs doc page
if 'm_int_loan_tgt' in res and os.path.exists(DOC + 'mappings/m_int_loan.md'):
    print('RAW m_int_loan targets:', res['m_int_loan_tgt'])
    p = open(DOC + 'mappings/m_int_loan.md', encoding='utf-8').read()
    print('DOC page mentions UpdateElseInsert:', 'UpdateElseInsert' in p)
else:
    print('m_int_loan check: n/a (mapping not in this export)')
# 3. workflow ct_prf_wise
for ev, el in ET.iterparse(SRC, events=('end',)):
    tg = el.tag.split('}')[-1]
    if tg == 'Workflow' and el.get('name') == 'wf_profiling':
        for a in el.iter('anonymousTask'):
            if a.get('name') == 'ct_prf_wise': print('RAW ct_prf_wise:', re.sub(r'(-pd\s+)\S+', r'\1***', U(a.get('command'))))
        el.clear()
    elif tg in ('Mapping', 'Table'): el.clear()
if os.path.exists(DOC + 'workflows/wf_profiling.md'):
    w = open(DOC + 'workflows/wf_profiling.md', encoding='utf-8').read()
    print('DOC has PRF_NOS_WISE:', 'PRF_NOS_WISE' in w, '(only meaningful if the raw line above was printed)')
else:
    print('wf_profiling check: n/a (workflow not in this export)')
