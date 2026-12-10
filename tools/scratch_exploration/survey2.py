import sys, collections, re
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
at=collections.Counter(); ex=collections.Counter(); vars_=collections.Counter(); seqattrs=collections.Counter()
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]
    if t=="Workflow":
        for a in el.iter('anonymousTask'): at[a.get(XSI)]+=1
        for a in el.iter('workflowVariables'): vars_[(a.get('name'))]+=1
        for a in el.iter('SequenceFlow'):
            for k in a.attrib: seqattrs[k.split('}')[-1]]+=1
        el.clear()
print("TASKS",at.most_common()); print("VARS",vars_.most_common(40)); print("SEQ",seqattrs)
