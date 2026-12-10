import xml.etree.ElementTree as ET, collections, urllib.parse as up, re
U=lambda s: up.unquote_plus(s) if s else s
T=lambda e:e.tag.split('}')[-1]
XT='{http://www.w3.org/2001/XMLSchema-instance}type'
rows=[]
shown=0
for ev,el in ET.iterparse('../src/MDM_BSI_UAT.xml',events=('end',)):
    if T(el)=='ProfileDefinition':
        nm=U(el.get('name'))
        ann=el.find('annotations/Annotation'); desc=U(ann.get('body')) if ann is not None else ''
        dfs=list(el.iter('DerivedFieldSet'))
        rb=list(el.iter('RuleFieldBinding')); ro=list(el.iter('RuleOutput'))
        nobind=[b for b in rb if not b.get('sourceColumn')]
        names=collections.Counter(d.get('name') for d in dfs)
        dup=[k for k,v in names.items() if v>1]
        rows.append((nm,len(dfs),len(set(names)),len(rb),len(ro),len(nobind),dup[:3],desc.replace('\r\n',' | ')[:230]))
        if shown<1:
            shown=1
            d=dfs[0]; print(ET.tostring(d,encoding='unicode')[:1500])
        el.clear()
for r in rows: print(r)
