import sys, re, urllib.parse, collections
import xml.etree.ElementTree as ET
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
path=sys.argv[1]
def clean(s): return urllib.parse.unquote_plus(re.sub(r' xmlns:[a-zA-Z0-9]*="[^"]*"','',s))
dsoattrs=collections.Counter(); tgtvals=collections.Counter(); 
for ev,el in ET.iterparse(path,events=("end",)):
    t=el.tag.split('}')[-1]; n=el.get('name')
    if t=="Mapping":
        for a in el.iter('anonymousDso'):
            ty=a.get(XSI).split(':')[1]
            for k,v in a.attrib.items():
                k=k.split('}')[-1]
                if k not in('id','name','tableDefinitions','tableDefinition','type'):
                    dsoattrs[(ty,k)]+=1
                    if k in('loadType','truncateTargetTable','selectDistinct','sqlOverride'): tgtvals[(ty,k,v[:60])]+=1
        if n=='mpl_alamat_gabungan':
            s=clean(ET.tostring(el).decode())
            i=s.find('Lookup_Reference_Kota_Provinsi'); print(s[i-300:i+2200])
            j=s.find('<instances>'); print("INSTANCES"); print(s[j:j+200])
            for inst in el.iter('Instance'):
                if inst.get('name','').startswith('Lookup') or inst.get('name')=='Router':
                    print("INST",clean(ET.tostring(inst).decode())[:2200]); 
        el.clear()
    elif t in("Workflow","Table"): el.clear()
for k,v in sorted(dsoattrs.items()): print(k,v)
for k,v in sorted(tgtvals.items()): print(k,v)
