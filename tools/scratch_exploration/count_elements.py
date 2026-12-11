import sys, xml.etree.ElementTree as ET
tags = set()
for ev, el in ET.iterparse(sys.argv[1], events=('end',)):
    tags.add(el.tag.split('}')[-1]); el.clear()
print(sys.argv[1], 'distinct element types:', len(tags))
