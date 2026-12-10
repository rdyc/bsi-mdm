import sys
import xml.etree.ElementTree as ET
path=sys.argv[1]
rows=[]
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t=="Mapping":
        rows.append((len(ET.tostring(el)),el.get('name'),el.get('{http://com.informatica.imx}id') or [v for k,v in el.attrib.items() if k.endswith('}id')][0]))
        el.clear()
rows.sort(reverse=True)
print(len(rows))
for r in rows[:12]: print(r)
for r in rows[-3:]: print(r)
