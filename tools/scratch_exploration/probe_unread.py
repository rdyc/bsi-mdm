import xml.etree.ElementTree as ET, collections, urllib.parse as up
U=lambda s: up.unquote_plus(s) if s else s
XSI='{http://www.w3.org/2001/XMLSchema-instance}type'
cfg=collections.defaultdict(collections.Counter)
logname_mismatch=[]; us=collections.Counter(); us_ex=[]
dyn=[]; pdt=collections.Counter(); samp=collections.Counter(); tun=collections.Counter()
fd=collections.Counter(); fdd=[]
ann=[]; fc=[]; ocfg=collections.Counter(); wfcfg=collections.Counter()
for ev,el in ET.iterparse('../src/MDM_BSI_UAT.xml',events=('end',)):
    t=el.tag.split('}')[-1]
    if t=='Mapping':
        nm=U(el.get('name'))
        for c in el.iter():
            ct=c.tag.split('}')[-1]
            if ct in ('dateFormat','highPrecisionEnabled','optimizationLevel','overrideTracingLevel','sortOrder','sessionLogSaveRunCount','sessionLogSaveType'):
                cfg[ct][c.get('value')]+=1
            if ct=='sessionLogFileName' and U(c.get('value'))!=nm: logname_mismatch.append((nm,U(c.get('value'))))
            if ct=='OptimizerConfig': ocfg[c.get('pushdownType')]+=1
            if ct=='streamingConfig': ocfg[('stream',c.get('batchInterval'),c.get('cacheRefreshInterval'))]+=1
        el.clear()
    elif t=='ProfileTuning':
        tun[tuple(sorted(el.attrib.items()))]+=1
    elif t=='samplingPolicy': samp[el.get('samplingType')]+=1
    elif t=='FunctionDefinition':
        fd[(el.get('functionType'),el.get('verbosePolicy'),el.get('enabled'))]+=1
    elif t=='FilterCriteria': fdd.append(el.attrib)
    elif t=='WorkflowFeatureconfig': wfcfg[tuple(sorted(el.attrib.items()))]+=1
for k,v in cfg.items(): print(k,dict(v))
print('log name mismatches',len(logname_mismatch),logname_mismatch[:10])
print('optimizer/stream',dict(ocfg))
print('profile tuning',[(dict(k),v) for k,v in tun.items()])
print('sampling',dict(samp))
print('profile functions',dict(fd))
print('drilldown filters',fdd)
print('wf feature cfg',dict(wfcfg))
