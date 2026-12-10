import sys, imx, collections
import xml.etree.ElementTree as ET
path=sys.argv[1]; want=set(sys.argv[2].split(','))
m,mg=imx.build(path,progress=lambda *a:None)
tables={t['id']:t for t in m['tables']}
ref={}; feat={}
for r in m['refTables']:
    ref[r['dsoId']]=r; feat.update(r['features'])
imx.Tracer._all=mg
tr=imx.Tracer(mg,{**tables,**{k:{'name':v['name']} for k,v in ref.items()}},None)
for ev,el in ET.iterparse(path,events=('end',)):
    t=imx.L(el.tag)
    if t=='Mapping' and el.get('name') in want:
        g=imx.Graph(el)
        for fid,nm in feat.items(): g.fields.setdefault(fid,{'name':nm,'kind':'feature'})
        print('=====',g.name, 'tx:',collections.Counter(x['type'] for x in g.tx.values()))
        for tid,tx in g.tx.items():
            if tx['type']=='TargetTx':
                for iid,ins in g.inst.items():
                    if ins['tx']!=tid: continue
                    for pid,p in g.ports.items():
                        if p['inst']==iid and p['nested']:
                            f=g.fields.get(p['field'],{})
                            r=tr.trace(g,pid)
                            print(' ',tx['dso']['name'],'.',f.get('name'),'<-',sorted(r['src']),'|',r['logic'][:3])
    if t in('Mapping','Table','Workflow'): el.clear()
