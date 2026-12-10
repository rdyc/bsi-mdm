import json, re
def strip_sql(q):
    q=re.sub(r'/\*.*?\*/','',q,flags=re.S); q=re.sub(r'--[^\n]*','',q); return q
def split_top(body):
    parts=[];d=0;cur='';inq=False
    for ch in body:
        if ch=="'" : inq=not inq
        if not inq:
            if ch=='(':d+=1
            elif ch==')':d-=1
            elif ch==',' and d==0: parts.append(cur);cur='';continue
        cur+=ch
    parts.append(cur); return [p.strip() for p in parts]
def select_lists(q):
    """yield (pos, [items]) for every SELECT..FROM at any depth, in order of appearance"""
    q=strip_sql(q); res=[]
    for mm in re.finditer(r'(?i)\bselect\b',q):
        i=mm.end(); d=0; j=i; inq=False
        while j<len(q):
            ch=q[j]
            if ch=="'": inq=not inq
            if not inq:
                if ch=='(':d+=1
                elif ch==')':
                    if d==0: break
                    d-=1
                elif d==0 and re.match(r'(?i)\s+from\b',q[j:j+6]) : break
            j+=1
        body=q[i:j]
        body=re.sub(r'(?i)^\s*(distinct\s+|all\s+)?(top\s+\d+\s+)?','',body)
        items=split_top(body)
        res.append((mm.start(),items))
    return res
def alias(item):
    a=re.search(r'(?is)\s+as\s+"?([\w$#]+)"?\s*$',item)
    if a: return a.group(1).lower()
    a=re.search(r'(?is)^.*\)\s+"?([\w$#]+)"?\s*$',item)   # expr alias without AS
    if a and not re.search(r'(?i)\bend$',item): return a.group(1).lower()
    a=re.search(r'([\w$#]+)"?\s*$',item)
    return a.group(1).lower() if a else item.lower()
def outer_list(q):
    for pos,items in select_lists(q):
        if len(items)==1 and items[0].strip() in('*',) : continue
        if len(items)==1 and re.search(r'(?i)\.\*$',items[0]): continue
        return [alias(i) for i in items]
    return None
if __name__=='__main__':
    m=json.load(open('tmp/model.json',encoding='utf-8'))
    n=ok=0; bad=[]
    for mp in m['mappings']:
        for t in mp['transformations']:
            if t['type']=='SourceTx' and t['dsoAttrs'].get('sqlQuery'):
                n+=1
                sl=outer_list(t['dsoAttrs']['sqlQuery']); ports=[p.lower() for p in t['ports']]
                if sl is None: bad.append((mp['name'],t['name'],'unparsed')); continue
                if sl==ports: ok+=1; continue
                if len(sl)!=len(ports): bad.append((mp['name'],t['name'],'count',len(sl),len(ports),[x for x in sl if x not in ports][:5],[x for x in ports if x not in sl][:5])); continue
                diff=[(i,a,b) for i,(a,b) in enumerate(zip(sl,ports)) if a!=b]
                bad.append((mp['name'],t['name'],'order/name',len(diff),diff[:6]))
    print(n,ok,len(bad))
    for b in bad: print(b)
