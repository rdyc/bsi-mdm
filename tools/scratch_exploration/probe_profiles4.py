import xml.etree.ElementTree as ET, urllib.parse as up
U=lambda s: up.unquote_plus(s) if s else s
T=lambda e:e.tag.split('}')[-1]
stack=[]; seen=set(); outs=set(); fil=None
for ev,el in ET.iterparse('../src/MDM_BSI_UAT.xml',events=('start','end')):
    t=T(el)
    if ev=='start': stack.append(t); continue
    stack.pop()
    if t=='Annotation':
        b=U(el.get('body') or '')
        par=stack[-2] if len(stack)>1 else ''
        key=(par,b[:70])
        if b and key not in seen and par!='ProfileDefinition':
            seen.add(key); print('ANN',par,'|',b[:200].replace('\n',' '))
    if t=='RuleOutput': outs.add(el.get('name'))
    if t=='FilterCriteria': fil=U(el.get('condition'))
print('filter:',fil)
import re
print('names in filter present as rule outputs:',{n:(n in outs) for n in re.findall(r'DqRules_\w+',fil or '')})
