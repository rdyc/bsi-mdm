import sys
import xml.etree.ElementTree as ET
path=sys.argv[1]; kind=sys.argv[2]; idx=int(sys.argv[3]); out=sys.argv[4]
i=0
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t==kind:
        if i==idx:
            open(out,'wb').write(ET.tostring(el))
            print(el.attrib.get('name'), len(ET.tostring(el)))
            break
        i+=1
        el.clear()
