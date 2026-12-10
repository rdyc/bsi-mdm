import xml.etree.ElementTree as ET, collections, urllib.parse as up, json
U=lambda s: up.unquote_plus(s) if s else s
T=lambda e:e.tag.split('}')[-1]
m=json.load(open('tmp/model.json',encoding='utf-8'))
id2n={x['id']:x['name'] for x in m['mapplets']}
bound=set(); dfn=set(); outs=collections.Counter()
for ev,el in ET.iterparse('../src/MDM_BSI_UAT.xml',events=('end',)):
    if T(el)=='ProfileDefinition' and U(el.get('name'))=='PRF_WISE':
        for d in el.iter('DerivedFieldSet'):
            bound.add(id2n.get(d.get('ruleMapplet'))); dfn.add(d.get('name'))
            outs[id2n.get(d.get('ruleMapplet'))]+=len(d.findall('ruleOutputs/RuleOutput'))
        el.clear()
print('DerivedFieldSet names',len(dfn),'bound mapplets',len(bound),'names not equal mapplet names:',sorted(dfn-bound)[:5],sorted(bound-dfn)[:5])
allr={n for n in id2n.values() if n.startswith('r_')}
print('r_* total',len(allr),'missing from profile:',sorted(allr-bound))
print('outputs total',sum(outs.values()),'rules with 0 outputs:',sorted(k for k,v in outs.items() if v==0)[:10])
# which mapplets do m_prf mappings instantiate
use=collections.Counter()
for mp in m['mappings']:
    if mp['name'].startswith('m_prf_'):
        for t in mp.get('transformations',[]):
            if t.get('type','').startswith('Mapplet') or 'mapplet' in str(t.get('type','')).lower():
                use[t.get('mapplet') or t.get('name')]+=1
print('m_prf mapplet instances sample',list(use.items())[:5],len(use))
dk=[k for k in use if 'desa_kel' in str(k)]; print('desa_kelurahan used in m_prf:',dk)
