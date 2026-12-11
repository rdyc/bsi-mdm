import sys, collections, urllib.parse
import xml.etree.ElementTree as ET
L = lambda t: t.split('}')[-1]; U = urllib.parse.unquote_plus
XSI = '{http://www.w3.org/2001/XMLSchema-instance}type'
rec = collections.Counter(); endm = collections.Counter(); wd = collections.Counter(); so = collections.Counter(); ptype = collections.Counter()
outb = collections.Counter(); ib_types = collections.Counter(); ib_par = collections.Counter(); nv = collections.Counter(); ann_src = collections.Counter(); ex = []
for ev, el in ET.iterparse(sys.argv[1], events=('end',)):
    t = L(el.tag)
    if t == 'Workflow':
        wn = U(el.get('name'))
        for c in el.iter('Characteristic'): rec[(c.get('enableRecovery'), c.get('enableAutoRecovery'), c.get('loglevel'))] += 1
        for a in el.iter('anonymousTask'):
            endm[(a.get(XSI) or '').split(':')[-1] + ':' + str(a.get('endMode'))] += 1
        for c in el.iter('commandTaskConfig'):
            for x in c: so[(L(x.tag), x.get('value'))] += 1
        for o in el.iter('OutputBinding'):
            for out in o.findall('output'): outb[(out.get('taskOutput') or out.get('output') or out.get('name'))] += 1
        for b in el.iter('InputBinding'):
            v = b.find('value'); ib_types[(v.get(XSI) or '').split(':')[-1] if v is not None else None] += 1
            i = b.find('input')
            if i is not None and i.get('name'): ib_par[i.get('name')] += 1
        for a in el.iter('Annotation'):
            ann_src[a.get('source')] += 1
        for p in el.iter('NameValuePair'): nv[p.get('name')] += 1
        for p in el.iter('UserDefinedParameter'): ex.append((wn, p.get('name'), p.get('precision')))
        el.clear()
    elif t in ('Mapping', 'Table'): el.clear()
print('Characteristic (recovery, autoRecovery, loglevel):', dict(rec)); print('endMode:', dict(endm)); print('commandTaskConfig:', dict(so))
print('output binding kinds:', dict(outb.most_common(8))); print('input binding value types:', dict(ib_types)); print('top bound input names:', ib_par.most_common(8))
print('NameValuePair names:', dict(nv)); print('annotation source:', dict(ann_src)); print('user parameters:', ex)
