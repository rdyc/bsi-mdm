import sys, imx, re, collections
import xml.etree.ElementTree as ET
fa=collections.Counter(); ex=[]; lk=0
for ev,el in ET.iterparse(sys.argv[1],events=('end',)):
    t=imx.L(el.tag)
    if t=='Mapping':
        for e in el.iter('ExpressionField'):
            for k,v in e.attrib.items():
                if imx.L(k) not in('id','type','name','precision','lower','upper','expression','input','output'): fa[(imx.L(k),v[:25])]+=1
        for tx in el.iter('AbstractTransformation'):
            if tx.get(imx.XSI)=='lookup:LookupTx' and lk<2:
                lk+=1; print('LK',tx.get('name'),tx.get('dso'),tx.find('anonymousDso') is not None, dict((imx.L(k),v[:40]) for k,v in tx.attrib.items() if imx.L(k) in('lookupCondition','persistentCache','multipleMatchHandling','cacheEnabled')))
            if tx.get(imx.XSI) in('parsertx:ParserTx','labelertx:LabelerTx') and len(ex)<2:
                ex.append(1); print(re.sub(r' xmlns:\w+="[^"]*"','',ET.tostring(tx,encoding='unicode'))[:1800])
        el.clear()
    elif t in('Table','Workflow'): el.clear()
print(fa.most_common(20))
