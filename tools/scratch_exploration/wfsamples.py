import sys, re, urllib.parse
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
def clean(s): return re.sub(r' xmlns:[a-zA-Z0-9]*="[^"]*"','',s)
seen=set()
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t=="Workflow" and el.get('name') in ('wf_main','wf_run_job_mdm'):
        for ti in el.iter('taskInstances'):
            a=ti.find('anonymousTask'); ty=a.get(XSI) if a is not None else None
            if ty in ('command:CommandTask','basic:AssignmentTask','basic:ExclusiveGatewayTask') and ty not in seen:
                seen.add(ty); print("=====",ty); print(urllib.parse.unquote_plus(clean(ET.tostring(ti).decode()))[:3000])
        for v in el.iter('workflowVariables'):
            print("VAR", urllib.parse.unquote_plus(clean(ET.tostring(v).decode()))[:600]); break
        for f in el.iter('SequenceFlow'):
            if f.get('condition'): print("COND", urllib.parse.unquote_plus(f.get('condition')))
    if t in ("Mapping","Workflow","Table"): el.clear()
