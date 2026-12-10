import os, zipfile, urllib.parse as up
import xml.etree.ElementTree as ET
vals = set()
for ev, el in ET.iterparse('src/MDM_BSI_UAT.xml', events=('end',)):
    if el.tag == 'Variable' and (el.get('name') or '').lower() == 'v_pwd':
        iv = el.find('initialValue')
        if iv is not None:
            for k, x in iv.attrib.items():
                if k.endswith('Value') or k == 'value': vals.add(x)
cands = set()
for v in vals:
    if v: cands |= {v, up.unquote_plus(v), up.quote(v)}
targets = ['docs', 'tools/tmp', 'README.md', 'AGENTS.md', 'run_all.py', 'tools/README.md'] + ['tools/' + f for f in os.listdir('tools') if f.endswith('.py')]
files = []
for t in targets:
    if os.path.isfile(t): files.append(t)
    elif os.path.isdir(t): files += [os.path.join(d, f) for d, _, fs in os.walk(t) for f in fs]
hits = []
for p in files:
    b = open(p, 'rb').read()
    if p.endswith('.xlsx'):
        z = zipfile.ZipFile(p); t = ''.join(z.read(i).decode('utf-8', 'ignore') for i in z.namelist())
    else:
        t = b.decode('latin-1') + b.decode('utf-8', 'ignore')
    hits += [p for c in cands if c in t]
print('values', len(vals), 'files scanned', len(files), 'hits', hits)
