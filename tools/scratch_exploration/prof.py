import sys, imx, re, collections, urllib.parse
import xml.etree.ElementTree as ET
XSI=imx.XSI
for ev,el in ET.iterparse(sys.argv[1],events=('end',)):
    t=imx.L(el.tag)
    if t=='ProfileDefinition' and el.get('name')=='PRF_BSI_SMART':
        c=collections.Counter()
        for e in el.iter(): c[(imx.L(e.tag),e.get(XSI))]+=1
        for k,v in c.most_common(40): print(v,k)
        pt=el.find('profileTasks')
        for ch in list(pt)[:6]:
            print(imx.L(ch.tag), {imx.L(k):v[:80] for k,v in ch.attrib.items()})
        for r in el.findall('profileableRecords')[:2]:
            print(re.sub(r' xmlns:\w+="[^"]*"','',urllib.parse.unquote_plus(ET.tostring(r,encoding='unicode')))[:1500])
        break
    if t in('Mapping','Table','Workflow'): el.clear()
