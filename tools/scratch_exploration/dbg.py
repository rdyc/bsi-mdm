import sys, imx
import xml.etree.ElementTree as ET
path=sys.argv[1]
for ev,el in ET.iterparse(path,events=('end',)):
    if imx.L(el.tag)=='Mapping' and el.get('name')=='m_APPEL':
        g=imx.Graph(el)
        iname={k:v['name'] for k,v in g.inst.items()}
        print({v['name']:v['tx'] for v in g.inst.values()}.keys())
        # all ports on Expression2 & its from-chain for field CIF
        for pid,p in g.ports.items():
            f=g.fields.get(p['field'],{})
            if f.get('name')=='CIF':
                print(pid,iname[p['inst']],'nested' if p['nested'] else '', 'from',p['from'],'to',p['to'], f.get('kind'))
        print('links',[(iname[a],iname[b]) for a,b in g.out_links][:40])
        break
    if imx.L(el.tag) in('Mapping','Table','Workflow'): el.clear()
