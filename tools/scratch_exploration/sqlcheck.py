import json, re, collections
m=json.load(open('tmp/model.json',encoding='utf-8'))
def cols_from_sql(q):
    q=re.sub(r'--[^\n]*','',q); q=re.sub(r'/\*.*?\*/','',q,flags=re.S)
    mm=re.search(r'(?is)^\s*select\s+(distinct\s+)?(.*?)\s+from\s',q)
    if not mm: return None
    body=mm.group(2); parts=[];d=0;cur=''
    for ch in body:
        if ch=='(':d+=1
        if ch==')':d-=1
        if ch==',' and d==0: parts.append(cur);cur=''
        else: cur+=ch
    parts.append(cur); out=[]
    for p in parts:
        p=p.strip()
        a=re.search(r'(?is)\s+as\s+"?([\w$#]+)"?\s*$',p) or re.search(r'([\w$#]+)"?\s*$',p)
        out.append(a.group(1).upper() if a else p.upper())
    return out
if __name__=='__main__':
    bad=[];n=0
    for mp in m['mappings']:
        for t in mp['transformations']:
            if t['type']=='SourceTx' and t['dsoAttrs'].get('sqlQuery'):
                n+=1; sc=cols_from_sql(t['dsoAttrs']['sqlQuery'])
                if sc is None: bad.append((mp['name'],t['name'],'unparsed',t['dsoAttrs']['sqlQuery'][:100])); continue
                nit=[d[1] for d in t['drift'] if d[0]=='not_in_table']
                miss=[x for x in nit if x.upper() not in sc]
                if miss: bad.append((mp['name'],t['name'],'port_not_in_sql',miss[:6]))
    print(n,len(bad)); [print(b) for b in bad[:15]]
