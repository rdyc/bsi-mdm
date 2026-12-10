import xml.etree.ElementTree as ET, collections, urllib.parse as up
U=lambda s: up.unquote_plus(s) if s else s
T=lambda e:e.tag.split('}')[-1]
cfg=collections.defaultdict(collections.Counter); odd=[]
ann=collections.Counter(); annex=[]
us=collections.Counter(); usex=[]
dyn=collections.Counter(); pd=[]
ob=collections.Counter(); cmd=collections.Counter()
for ev,el in ET.iterparse('../src/MDM_BSI_UAT.xml',events=('end',)):
    t=T(el)
    if t=='TaskInstance':
        wn=el.get('name')
        at=el.find('anonymousTask')
        if at is not None:
            mc=at.find('mappingTaskConfig')
            if mc is not None:
                for c in mc:
                    ct=T(c)
                    if ct in('sessionLogFileName','sessionLogFileDirectory','javaClasspath','clusterIdentifier'): continue
                    v=c.get('value'); cfg[ct][v]+=1
                    if ct=='sessionLogSaveType': pass
                if U(mc.find('sessionLogFileName').get('value') if mc.find('sessionLogFileName') is not None else '')!=U(el.get('name')): odd.append(el.get('name'))
            for a in at.findall('annotations/Annotation'):
                for nv in a.iter():
                    if T(nv)=='nameValuePairs' or nv.get('key1'):
                        pass
            cc=at.find('commandTaskConfig')
            if cc is not None: cmd[(cc.find('workingDirectory') is not None and cc.find('workingDirectory').get('value'), )]+=1
        for o in el.findall('outputBindings/OutputBinding'):
            ob[(o.get('type') or '')+'|'+str(sorted(o.attrib.keys()))[:80]]+=1
    elif t=='Annotation':
        k=tuple((c.attrib) for c in el.iter() if c.get('key1') or c.get('key'))
        annex.append([dict(c.attrib) for c in el.iter() if c is not el][:6])
    elif t in('AbstractTransformation','Transformation'):
        pass
for k,v in cfg.items(): print(k,dict(v))
print('session log name != task name:',len(odd))
print('command wd',dict(cmd)); print('outbind',dict(ob))
seen=set()
for a in annex:
    s=str([ {k.split('}')[-1]:U(v)[:60] for k,v in d.items() if k.split('}')[-1] not in('id',)} for d in a])
    key=s[:80]
    if key in seen: continue
    seen.add(key); print(s[:400])
