import sys, re
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
want=set(sys.argv[2].split(','))
seen=set()
def clean(s): return re.sub(r' xmlns:[a-zA-Z0-9]*="[^"]*"','',s)
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t=="Mapping":
        for a in el.iter('AbstractTransformation'):
            ty=a.get(XSI)
            if ty in want and ty not in seen:
                seen.add(ty)
                s=clean(ET.tostring(a).decode())
                print("=====",ty,el.get('name'),len(s)); print(s[:3500])
        el.clear()
        if seen>=want: break
