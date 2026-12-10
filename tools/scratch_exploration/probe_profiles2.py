import xml.etree.ElementTree as ET, collections, urllib.parse as up, json
U=lambda s: up.unquote_plus(s) if s else s
T=lambda e:e.tag.split('}')[-1]
m=json.load(open('tmp/model.json',encoding='utf-8'))
k=next(iter(m['mapplets'])); print('mapplet keys sample:',k, list(m['mapplets'][k].keys())[:12] if isinstance(m['mapplets'],dict) else '')
ml=m['mapplets']
items=ml.items() if isinstance(ml,dict) else [(x.get('id'),x) for x in ml]
id2name={}; ninputs={}
for i,x in items:
    id2name[x.get('id',i)]=x['name']
rule_mapplets={n for n in id2name.values() if n.startswith('r_')}
print('rule mapplets r_*:',len(rule_mapplets))
per=collections.defaultdict(lambda: collections.Counter())
inputs=collections.defaultdict(set)
for ev,el in ET.iterparse('../src/MDM_BSI_UAT.xml',events=('end',)):
    if T(el)=='ProfileDefinition':
        nm=U(el.get('name'))
        for d in el.iter('DerivedFieldSet'):
            per[nm][id2name.get(d.get('ruleMapplet'),'?'+str(d.get('ruleMapplet')))]+=1
            inputs[d.get('name')].add(len(d.findall('ruleFieldBindings/RuleFieldBinding')))
        el.clear()
used=set()
for p,c in per.items(): used|=set(c)
print('bound rule mapplets (distinct):',len(used),' unknown ids:',[u for u in used if u.startswith('?')][:5])
print('rule mapplets never bound by any profile:',sorted(rule_mapplets-used))
sets=[frozenset(c) for c in per.values()]
print('profiles with identical rule set:',collections.Counter(sets).most_common(1)[0][1],'of',len(sets))
for p,c in per.items():
    if frozenset(c)!=sets[0]: print('DIFF',p,sorted(set(c)^set(sets[0]))[:6])
dups=[(p,n) for p,c in per.items() for n,v in c.items() if v>1]; print('mapplet bound >1x in a profile:',dups[:5])
print('rule input counts per binding:',collections.Counter(len(v) for v in inputs.values()))
