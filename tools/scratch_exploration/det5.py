import sys, imx, re, collections
import xml.etree.ElementTree as ET
def cl(s): return re.sub(r' xmlns:\w+="[^"]*"','',s)
n=0
for ev,el in ET.iterparse(sys.argv[1],events=('end',)):
    t=imx.L(el.tag)
    if t=='Table' and n<1 and el.find('uniqueKeys') is not None:
        n+=1; print(el.get('primaryKey')); print(cl(ET.tostring(el.find('uniqueKeys'),encoding='unicode'))[:700])
    if t in('Mapping','Table','Workflow'): el.clear()
m,mg=imx.build(sys.argv[1],progress=lambda *a:None)
fp=m['folderPath']
print(collections.Counter(fp.values()).most_common(20))
for p in m['profiles'][:17]: print(p['name'],'|',(p['desc'] or '')[:90].replace('\n',' '),'|',[r.get('name') for r in p['records']],[t['name'] for t in p['tasks']])
