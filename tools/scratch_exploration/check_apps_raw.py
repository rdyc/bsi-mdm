import sys, collections, urllib.parse
import xml.etree.ElementTree as ET
L = lambda t: t.split('}')[-1]
wf_ids = {}; apps = []
for ev, el in ET.iterparse(sys.argv[1], events=('end',)):
    t = L(el.tag)
    if t == 'Workflow': wf_ids[el.get('{http://www.w3.org/XML/1998/namespace}id') or el.get('id')] = urllib.parse.unquote_plus(el.get('name') or ''); el.clear()
    elif t == 'ApplicationSpec': apps.append(el)
    elif t in ('Mapping', 'Table'): el.clear()
print('workflow objects', len(wf_ids), '| applications', len(apps))
for a in apps:
    feats = [f for f in a.iter() if L(f.tag) == 'Feature']
    refs = [f.get('workflow') or f.get('object') or next((v for k, v in f.attrib.items() if 'orkflow' in k), None) for f in feats]
    miss = [r for r in refs if r not in wf_ids]
    print(a.get('name'), 'features', len(feats), 'refs to a workflow not in this file:', len(miss), '| attr names:', sorted({L(k) for f in feats[:1] for k in f.attrib}))
