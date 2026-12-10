import imx
import xml.etree.ElementTree as ET
SRC="c:/Users/RuddyCahyadi/Desktop/BSI/bsi-mdm/src/MDM_BSI_UAT.xml"
for ev,el in ET.iterparse(SRC,events=('end',)):
    t=imx.L(el.tag)
    if t=='Mapping' and el.get('name')=='m_cust_all':
        g=imx.Graph(el); iname={k:v['name'] for k,v in g.inst.items()}
        for pid,p in g.ports.items():
            f=g.fields.get(p['field'],{})
            if f.get('name')=='DATE_OPEN_CIF' and iname[p['inst']] in('Expression_LOAN','Expression'):
                for to in p['to']:
                    q=g.ports.get(to); qf=g.fields.get(q['field'],{}) if q else {}
                    print(iname[p['inst']],'->',iname.get(q['inst']) if q else None, qf.get('name'),qf.get('group'),qf.get('kind'))
        un=[tx for tx in g.tx.values() if tx['type']=='UnionTx'][0]
        names=[(f['group'],f['name']) for f in g.fields.values() if f['tx']==un['id'] and 'DATE' in (f['name'] or '')]
        print(names)
        # how many union input groups and whether each has DATE_OPEN_CIF
        grp={}
        for f in g.fields.values():
            if f['tx']==un['id']: grp.setdefault(f['group'],set()).add(f['name'])
        print({k:('DATE_OPEN_CIF' in v, 'NAMA_PASANGAN_NO_TITLE' in v, len(v)) for k,v in grp.items()})
        break
    if t in('Mapping','Table','Workflow'): el.clear()
