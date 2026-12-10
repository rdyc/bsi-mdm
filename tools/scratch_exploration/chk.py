import sys, imx
import xml.etree.ElementTree as ET
SRC="c:/Users/RuddyCahyadi/Desktop/BSI/bsi-mdm/src/MDM_BSI_UAT.xml"
want={'m_cust_all':['NAMA_PASANGAN_NO_TITLE','DATE_OPEN_CIF'],'m_prf_bsi_smart':['R_INDV_NMR_IDENTITAS_PSNGN']}
for ev,el in ET.iterparse(SRC,events=('end',)):
    t=imx.L(el.tag)
    if t=='Mapping' and el.get('name') in want:
        g=imx.Graph(el); iname={k:v['name'] for k,v in g.inst.items()}
        for col in want[el.get('name')]:
            print('==',g.name,col)
            for pid,p in g.ports.items():
                f=g.fields.get(p['field'],{})
                if f.get('name')==col:
                    print('  ',iname[p['inst']],g.tx[g.inst[p['inst']]['tx']]['type'],'grp',f.get('group'),'in' if f.get('input') else '', 'out' if f.get('output') else '','from',len(p['from']),'to',len(p['to']),'nested' if p['nested'] else '')
    if t in('Mapping','Table','Workflow'): el.clear()
