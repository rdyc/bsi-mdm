import sys, collections, urllib.parse
import xml.etree.ElementTree as ET
L = lambda t: t.split('}')[-1]; U = urllib.parse.unquote_plus
XSI = '{http://www.w3.org/2001/XMLSchema-instance}type'
seen = set(); vars_ = {}
def short(d): return {L(k): U(v)[:90] for k, v in d.items()}
for ev, el in ET.iterparse(sys.argv[1], events=('end',)):
    t = L(el.tag)
    if t == 'Workflow' and U(el.get('name')) in ('wf_main', 'wf_run_maping'):
        for v in el.iter('Variable'): vars_[v.get('{http://www.w3.org/XML/1998/namespace}id') or next((x for k, x in v.attrib.items() if k.endswith('id')), None)] = v.get('name')
        for ti in el.iter('TaskInstance'):
            a = ti.find('anonymousTask'); ty = (a.get(XSI) or '').split(':')[-1] if a is not None else ''
            for b in ti.iter('InputBinding'):
                i = b.find('input'); v = b.find('value')
                key = (ty, (i.get(XSI) if i is not None else None), (v.get(XSI) if v is not None else None))
                if key in seen: continue
                seen.add(key); print(ty, '| input', short(i.attrib) if i is not None else None, '| value', short(v.attrib) if v is not None else None, '| task', U(ti.get('name')))
            for b in ti.iter('OutputBinding'):
                o = b.find('output'); g = b.find('target')
                key = ('out', (o.get(XSI) if o is not None else None), (g.get(XSI) if g is not None else None))
                if key in seen: continue
                seen.add(key); print('OUT', ty, '| output', short(o.attrib), '| target', short(g.attrib), [ (L(c.tag), short(c.attrib)) for c in g][:2])
        el.clear()
    elif t in ('Mapping', 'Table'): el.clear()
print('variable ids sample', list(vars_.items())[:3])
