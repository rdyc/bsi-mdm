import xml.etree.ElementTree as ET, collections, urllib.parse as up
U=lambda s: up.unquote_plus(s) if s else s
T=lambda e:e.tag.split('}')[-1]
XT='{http://www.w3.org/2001/XMLSchema-instance}type'
odd=[]; us=[]; dl=[]; ann=[]
for ev,el in ET.iterparse('../src/MDM_BSI_UAT.xml',events=('end',)):
    t=T(el)
    if t=='TaskInstance':
        at=el.find('anonymousTask'); mc=at.find('mappingTaskConfig') if at is not None else None
        if mc is not None:
            ln=U(mc.find('sessionLogFileName').get('value'))
            if ln!=U(el.get('name')): odd.append((U(el.get('name')),ln,U(at.get('mapping') or '')))
    elif t=='Mapping':
        nm=U(el.get('name'))
        for tx in el.findall('transformations/AbstractTransformation'):
            ty=tx.get(XT) or ''
            if 'UpdateStrategy' in ty:
                us.append((nm,U(tx.get('name')),{k.split('}')[-1]:U(v) for k,v in tx.attrib.items() if k.split('}')[-1] not in('id','name')}))
            if 'Lookup' in ty and tx.find('dynamicCacheFields') is not None:
                dl.append((nm,U(tx.get('name')),{k.split('}')[-1]:U(v)[:80] for k,v in tx.attrib.items() if k.split('}')[-1] not in('id','name')}))
    elif t=='Annotation':
        ann.append([(c.get('name'),c.get('value'),c.get('key1'),c.get('value1')) for c in el.iter() if c is not el and (c.get('name') or c.get('value') or c.get('key1'))])
print('log!=task',len(odd)); [print(' ',o) for o in odd[:6]]
print('update strategy tx',len(us))
c=collections.Counter(str(sorted(a.items())) for _,_,a in us); [print(v,k[:300]) for k,v in c.most_common(6)]
print('dyn lookups',len(dl)); c=collections.Counter(str(sorted(a.items())) for _,_,a in dl); [print(v,k[:300]) for k,v in c.most_common(5)]
print(collections.Counter(str(a) for a in ann).most_common(8))
