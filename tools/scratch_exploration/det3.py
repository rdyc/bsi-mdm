import sys, re, urllib.parse, collections
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
def L(k): return k.split('}')[-1]
def clean(s): return urllib.parse.unquote_plus(re.sub(r' xmlns:[a-zA-Z0-9]*="[^"]*"','',s))
fieldattrs=collections.Counter(); done=set(); nolink=[]
for ev,el in ET.iterparse(path,events=("end",)):
    t=L(el.tag); n=el.get('name')
    if t=="Mapping":
        for e in el.iter():
            tg=L(e.tag)
            if tg.endswith('Field') and e.get(XSI):
                for k in e.attrib: fieldattrs[(tg,L(k))]+=1
        if el.findall('parameters') and 'P' not in done:
            done.add('P'); print("PARAMS",n); print(clean(ET.tostring(el.findall('parameters')[0]).decode())[:900])
        # unlinked target features
        feats={}; 
        for tx in el.iter('AbstractTransformation'):
            if tx.get(XSI)=='target:TargetTx':
                ct=tx.find('anonymousDso/ownedCapabilityTypes/ComplexType')
                allf=[f.get([k for k in f.attrib if k.endswith('}id')][0]) for f in ct.iter('StructuralFeature')]
                nolink.append((n,tx.get('name'),len(allf),tx))
        if n=='m_prf_bsi_smart' and 'prf' not in done:
            done.add('prf'); c=collections.Counter(a.get(XSI) for a in el.iter('AbstractTransformation')); print("PRF mapping tx",c)
            c2=collections.Counter(a.get('name') for a in el.iter('AbstractTransformation') if a.get(XSI)=='mapplet:MappletTx'); print(c2.most_common(8))
        el.clear()
    elif t in("Workflow","Table"): el.clear()
for k,v in sorted(fieldattrs.items()): print(k,v)
