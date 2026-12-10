import sys, collections
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
tx=collections.Counter(); ti=collections.Counter(); attrs=collections.defaultdict(collections.Counter)
dso=collections.Counter(); conn=collections.Counter()
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t=="Mapping":
        for a in el.iter('AbstractTransformation'):
            ty=a.get(XSI); tx[ty]+=1
            for k in a.attrib: attrs[ty][k.split('}')[-1]]+=1
        for a in el.iter('anonymousDso'): dso[a.get(XSI)]+=1
        for a in el.iter('DSORuntimeConfig'): conn[(a.get('connectionName'))]+=1
        el.clear()
    elif t=="Workflow":
        for a in el.iter('taskInstances'): ti[a.get(XSI)]+=1
        el.clear()
print("TX",tx.most_common()); print("TI",ti.most_common()); print("DSO",dso.most_common()); print("CONN",conn.most_common())
for k,v in attrs.items(): print(k,dict(v))
