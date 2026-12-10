import sys, collections
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t=="Folder" and el.get('name')=='Core':
        print(ET.tostring(el).decode()[:1500])
    if t=="Mapping":
        ismp = any(a.get(XSI)=='mapplet:MappletInputTx' for a in el.iter('AbstractTransformation'))
        np = len(el.findall('parameters'))
        print("MAP", "MAPPLET" if ismp else "mapping", el.get('name'), "params=%d"%np, "outs=%d"%len(el.findall('outputs')))
        el.clear()
    elif t=="Workflow":
        print("WF", el.get('name')); el.clear()
