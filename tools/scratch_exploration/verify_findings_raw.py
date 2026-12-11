"""Independent re-read of the raw XML (no imx.py) for claims the model cannot confirm. Prints counts only."""
import sys, re, collections, urllib.parse
import xml.etree.ElementTree as ET
SRC = sys.argv[1]
U = urllib.parse.unquote_plus
L = lambda t: t.split('}')[-1]
opt = collections.Counter(); mt = 0; startwf_w = collections.Counter(); sp_sql = 0
mapnames = collections.Counter(); dso_lookup = collections.Counter(); pk_t = {}
wfvars = {}
for ev, el in ET.iterparse(SRC, events=('end',)):
    t = L(el.tag)
    if t == 'Workflow':
        for a in el.iter():
            if L(a.tag) == 'anonymousTask' and 'Mapping' in (a.get('{http://www.w3.org/2001/XMLSchema-instance}type') or ''):
                mt += 1
                cfg = [c for c in a.iter() if L(c.tag) == 'mappingTaskConfig' or 'ptimiz' in L(c.tag)]
                for c in a.iter():
                    for k, v in c.attrib.items():
                        if 'ptimiz' in k or 'ptimiz' in L(c.tag): opt[(L(c.tag), L(k), v)] += 1
        el.clear()
    elif t == 'Mapping': mapnames[el.get('name')] += 1; el.clear()
    elif t in ('Table',): el.clear()
print('mapping tasks in raw XML:', mt)
print('optimiser attributes on mapping tasks:', dict(opt))
print('Mapping elements:', sum(mapnames.values()), 'distinct names', len(mapnames), 'duplicated', {k: v for k, v in mapnames.items() if v > 1})
