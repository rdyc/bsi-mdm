"""List element types and attributes inside Workflow elements (raw XML, no imx.py). Counts only."""
import sys, collections
import xml.etree.ElementTree as ET
L = lambda t: t.split('}')[-1]
elems = collections.Counter(); attrs = collections.defaultdict(collections.Counter); wfattrs = collections.Counter(); n = 0
for ev, el in ET.iterparse(sys.argv[1], events=('end',)):
    t = L(el.tag)
    if t == 'Workflow':
        n += 1
        for k in el.attrib: wfattrs[L(k)] += 1
        for c in el.iter():
            if c is el: continue
            elems[L(c.tag)] += 1
            for k in c.attrib: attrs[L(c.tag)][L(k)] += 1
        el.clear()
    elif t in ('Mapping', 'Table'): el.clear()
print('workflows', n); print('Workflow attributes:', dict(wfattrs))
for e, c in elems.most_common(): print('%-34s %6d  attrs: %s' % (e, c, ', '.join(sorted(attrs[e]))[:150]))
