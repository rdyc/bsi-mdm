import sys, json, imx, collections
import xml.etree.ElementTree as ET
SRC="c:/Users/RuddyCahyadi/Desktop/BSI/bsi-mdm/src/MDM_BSI_UAT.xml"
out=[]; unl=[]
def scan(g, is_mapplet):
    iname={k:v['name'] for k,v in g.inst.items()}
    for pid,p in g.ports.items():
        f=g.fields.get(p['field'],{}); tx=g.tx.get(g.inst[p['inst']]['tx'])
        if not tx: continue
        ty=tx['type']
        for fp in p['from']:
            q=g.ports.get(fp)
            if not q: continue
            qf=g.fields.get(q['field'],{})
            if ty in('UnionTx',) and f.get('input') and (qf.get('name')!=f.get('name')):
                out.append((g.name,is_mapplet,ty,iname[p['inst']],f.get('group'),f.get('name'),iname[q['inst']],qf.get('name')))
        # unconnected input ports on union groups (input but no from)
        if ty=='UnionTx' and f.get('input') and not p['from']:
            unl.append((g.name,is_mapplet,iname[p['inst']],f.get('group'),f.get('name')))
mapplet_ids=set()
for ev,el in ET.iterparse(SRC,events=('end',)):
    t=imx.L(el.tag)
    if t=='Mapping':
        g=imx.Graph(el)
        scan(g, any(x['type']=='MappletInputTx' for x in g.tx.values()))
        el.clear()
    elif t in('Table','Workflow'): el.clear()
out=[o for o in out]
print('union name-mismatched links:',len(out))
c=collections.Counter((o[0],o[2]) for o in out); print(c.most_common(12))
for o in out[:40]: print(o)
print('unconnected union inputs:',len(unl)); print(collections.Counter(u[0] for u in unl).most_common(8))
cc=collections.Counter(u[4] for u in unl); print(cc.most_common(15))
print([u for u in unl if u[4]=='DATE_OPEN_CIF'][:6])
