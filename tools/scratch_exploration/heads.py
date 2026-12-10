import sys, re
import xml.etree.ElementTree as ET
path=sys.argv[1]
want={"Folder","Project","InfaJDBCConnectInfo","OracleNativeConnectInfo","SQLServerNativeConnectInfo","ReferenceTable","RestEndpoint","FlatByteDataSource","ProfileDefinition","ApplicationSpec"}
seen={}
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t in want:
        a={k.split('}')[-1]:v for k,v in el.attrib.items()}
        print(t,{k:v[:80] for k,v in a.items() if k in('name','id','description','location','connectString','userName','dbName')})
    if t in ("Mapping","Workflow","Table") : el.clear()
