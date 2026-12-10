import sys
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t in("Folder","Project"):
        print(t, el.get('name'))
        for c in el.iter('contents'):
            print("   ", {k.split('}')[-1]:v for k,v in c.attrib.items()})
    if t in("Mapping","Workflow","Table"): el.clear()
