"""Every element path below Workflow with its attribute names (raw XML). Used to build and to check wf parsing."""
import sys, collections
import xml.etree.ElementTree as ET
L = lambda t: t.split('}')[-1]
paths = collections.Counter(); attrs = collections.defaultdict(collections.Counter)
def walk(e, p):
    for c in e:
        q = p + '/' + L(c.tag); paths[q] += 1
        for k in c.attrib: attrs[q][L(k)] += 1
        walk(c, q)
for ev, el in ET.iterparse(sys.argv[1], events=('end',)):
    t = L(el.tag)
    if t == 'Workflow':
        for k in el.attrib: attrs['Workflow'][L(k)] += 1
        walk(el, 'Workflow'); el.clear()
    elif t in ('Mapping', 'Table'): el.clear()
for p, n in sorted(paths.items()):
    print('%6d %s  [%s]' % (n, p, ', '.join('%s:%d' % kv for kv in sorted(attrs[p].items()))))
