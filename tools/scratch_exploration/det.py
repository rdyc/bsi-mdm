import sys, re, urllib.parse
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
def clean(s): return urllib.parse.unquote_plus(re.sub(r' xmlns:[a-zA-Z0-9]*="[^"]*"','',s))
d=set()
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    n=el.get('name')
    if t=="Mapping" and n=='mpl_gender_standalone':
        s=clean(ET.tostring(el).decode())
        print("=== MAPPLET",len(s)); print(s[:2000]); 
        i=s.find('MappletOutputTx'); print('...OUT...',s[i-200:i+1500])
    if t=="Mapping" and n=='m_APPEL':
        for a in el.iter('AbstractTransformation'):
            if a.get(XSI)=='joiner:JoinerTx':
                for ji in a.iter('JoinerDataInterface'):
                    print("JOINIF",{k.split('}')[-1]:v for k,v in ji.attrib.items()})
                break
        for p in el.findall('parameters'): print("PARAM",clean(ET.tostring(p).decode())[:500])
    if t=="Mapping" and len(el.findall('parameters'))>0 and 'P' not in d:
        d.add('P'); print("=== PARAMS in",n)
        for p in el.findall('parameters')[:3]: print(clean(ET.tostring(p).decode())[:700])
    if t=="ApplicationSpec" and n=='App_Main':
        print("=== APP",clean(ET.tostring(el).decode())[:2500])
    if t=="Table" and el.findall('annotations') and 'T' not in d:
        d.add('T'); print("=== TABLE ANN",n,clean(ET.tostring(el.find('annotations')).decode())[:600]); print(clean(ET.tostring(el.find('uniqueKeys')).decode())[:500] if el.find('uniqueKeys') is not None else '')
    if t in ("Mapping","Workflow","Table"): el.clear()
