import sys, re, urllib.parse
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
def clean(s): return urllib.parse.unquote_plus(re.sub(r' xmlns:[a-zA-Z0-9]*="[^"]*"','',s))
mask=lambda s: re.sub(r'(?i)(password|pwd)(="|=)[^"\s]+', r'\1\2***', s)
done=set()
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t in("Folder","Project") and t not in done and el.get('name') in('Core','MDM_BSI'):
        print("=====",t); print(clean(ET.tostring(el).decode())[:1500]); 
    if t in ("OracleNativeConnectInfo","InfaJDBCConnectInfo","SQLServerNativeConnectInfo") and t not in done:
        done.add(t); print("=====",t); print(mask(clean(ET.tostring(el).decode()))[:1800])
    if t=="ProfileDefinition" and t not in done:
        done.add(t); print("=====",t); print(clean(ET.tostring(el).decode())[:3500])
    if t=="RestEndpoint": print("=====",t); print(clean(ET.tostring(el).decode())[:2500])
    if t=="FlatByteDataSource": print("=====",t); print(clean(ET.tostring(el).decode())[:1500])
    if t=="ReferenceTable" and t not in done:
        done.add(t); print("=====",t); print(clean(ET.tostring(el).decode())[:2500])
    if t in ("Mapping","Workflow","Table"): el.clear()
