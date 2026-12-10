import sys, imx, re, collections, urllib.parse
import xml.etree.ElementTree as ET
XSI=imx.XSI
U=imx.U
seen=collections.Counter(); jat=collections.Counter()
for ev,el in ET.iterparse(sys.argv[1],events=('end',)):
    t=imx.L(el.tag)
    if t=='Mapping':
        for tx in el.iter('AbstractTransformation'):
            ty=tx.get(XSI)
            if ty=='joiner:JoinerTx':
                for ji in tx.iter('JoinerDataInterface'):
                    jat[tuple(sorted(imx.L(k) for k in ji.attrib))]+=1
                for k in tx.attrib:
                    pass
            if ty=='updatestrategy:UpdateStrategyTx' and seen[ty]<2:
                seen[ty]+=1; print('UPD',el.get('name'),U(tx.get('updateStrategy')),tx.get('rejectForwarding'))
            if ty=='aggregator:AggregatorTx' and seen[ty]<1:
                seen[ty]+=1; print('AGG',re.sub(r' xmlns:\w+="[^"]*"','',ET.tostring(tx.find('groupByFields'),encoding='unicode'))[:500])
        for d in el.iter('anonymousDso'):
            if d.get('sqlQuery') and seen['sql']<4:
                seen['sql']+=1; print('SQL',el.get('name'),d.get('queryMode'),U(d.get('sqlQuery'))[:300].replace('\n',' '))
            if d.get('filterCondition') and seen['flt']<4:
                seen['flt']+=1; print('FLT',el.get('name'),U(d.get('filterCondition'))[:200])
            if d.get('postSQL') and seen['post']<3:
                seen['post']+=1; print('POST',el.get('name'),U(d.get('postSQL'))[:200])
            if d.get('preSQL') and seen['pre']<3:
                seen['pre']+=1; print('PRE',el.get('name'),U(d.get('preSQL'))[:200])
        for p in el.findall('parameters'):
            if seen['par']<30:
                seen['par']+=1
                dv=p.find('defaultValue')
                print('PAR',el.get('name'),p.get('name'),p.get('precision'),dv.get('valueLiteral') if dv is not None else None)
        el.clear()
    elif t in('Table','Workflow'): el.clear()
print(jat)
