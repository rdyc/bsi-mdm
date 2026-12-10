import sys, imx, re, collections, urllib.parse
import xml.etree.ElementTree as ET
def cl(s): return urllib.parse.unquote_plus(re.sub(r' xmlns:\w+="[^"]*"','',s))
shown=0; cmds=set()
for ev,el in ET.iterparse(sys.argv[1],events=('end',)):
    t=imx.L(el.tag)
    if t=='Workflow':
        for ti in el.findall('taskInstances'):
            at=ti.find('anonymousTask')
            if at is not None and at.get(imx.XSI)=='basic:AssignmentTask' and shown<1 and el.get('name')=='wf_main':
                shown+=1; print(cl(ET.tostring(ti,encoding='unicode'))[:2200])
            if at is not None and at.get(imx.XSI)=='command:CommandTask':
                c=imx.U(at.get('command')); c=re.sub(r'(-(?:pd|pda|p|pwd)\s+)\S+',r'\1***',c)
                cmds.add((el.get('name'),ti.get('name'),c[:260]))
        el.clear()
    elif t=='Mapping':
        if el.get('name')=='m_prf_bsi_smart':
            g=imx.Graph(el); print('PRF',collections.Counter(x['type'] for x in g.tx.values()))
            print([ (v['name']) for v in g.inst.values()][:12])
            for tx in g.tx.values():
                if tx['type'] in('SourceTx','TargetTx'): print(tx['type'],tx['name'],tx['dso']['name'],tx['dso']['conn'],len(tx['dso']['cols']),tx['dso']['attrs'])
        el.clear()
    elif t=='Table': el.clear()
for c in sorted(cmds)[:200]: print(c)
