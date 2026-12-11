import sys, collections, urllib.parse
import xml.etree.ElementTree as ET
L = lambda t: t.split('}')[-1]; U = urllib.parse.unquote_plus
XSI = '{http://www.w3.org/2001/XMLSchema-instance}type'
par = collections.Counter(); lit = []; shown = set()
for ev, el in ET.iterparse(sys.argv[1], events=('end',)):
    t = L(el.tag)
    if t == 'Workflow':
        pm = {c: p for p in el.iter() for c in p}
        for tag in ('Annotation', 'Characteristic', 'UserDefinedParameter', 'OutputBinding', 'commandTaskConfig', 'clusterIdentifier', 'javaClasspath', 'sessionLogFileDirectory', 'InputBinding'):
            for e in el.iter(tag):
                par[(tag, L(pm[e].tag) if e in pm else None)] += 1
                if tag not in shown:
                    shown.add(tag); print(tag, {L(k): U(v)[:60] for k, v in e.attrib.items()}, [(L(c.tag), {L(k): U(v)[:50] for k, v in c.attrib.items()}) for c in e][:4])
        for b in el.iter('InputBinding'):
            v = b.find('value'); i = b.find('input')
            if v is not None and L(v.get(XSI) or '').endswith('LiteralValue') or (v is not None and 'Literal' in (v.get(XSI) or '')):
                lit.append((i.get('name') if i is not None else None, (v.get('valueLiteral') or v.get('stringValue') or '')[:40]))
        el.clear()
    elif t in ('Mapping', 'Table'): el.clear()
print(dict(par))
print('literal bindings (name, value) distinct:', collections.Counter((n, v if not (n or '').lower().startswith(('v_pwd', 'pwd')) else '***') for n, v in lit).most_common(14))
