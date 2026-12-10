import sys, re, urllib.parse
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
def clean(s): return re.sub(r' xmlns:[a-zA-Z0-9]*="[^"]*"','',s)
seen=set()
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t=="Workflow":
        for a in el.iter('anonymousTask'):
            ty=a.get(XSI)
            if ty in ('command:CommandTask','basic:AssignmentTask','basic:ExclusiveGatewayTask') and ty not in seen:
                seen.add(ty); print("=====",el.get('name'),ty); print(urllib.parse.unquote_plus(clean(ET.tostring(a).decode()))[:2500])
        el.clear()
    elif t in ("Mapping","Table"): el.clear()
