import json, sys, collections
m = json.load(open(sys.argv[1], encoding='utf-8'))
mp = {x['name']: x for x in m['mapplets']}
print('lookup attributes seen:', sorted({k for x in m['mappings'] + m['mapplets'] for t in x['transformations'] if t['type'] == 'LookupTx' for k in t['lookup']}))
c = collections.Counter(); where = collections.defaultdict(set)
for x in m['mappings'] + m['mapplets']:
    for t in x['transformations']:
        if t['type'] != 'LookupTx': continue
        l = t['lookup']
        key = (t.get('lookupConn'), 'persistent' if l.get('persistentCache') == 'true' else 'not-persistent', l.get('multipleMatchHandling'), l.get('lookupCondition') is not None)
        c[key] += 1; where[key].add(x['name'])
for k, v in c.most_common(): print(v, k, sorted(where[k])[:4])
# how many lookup tx per cleansing mapping, including those inside mapplets
tot = collections.Counter()
for x in m['mappings']:
    n = 0
    for t in x['transformations']:
        if t['type'] == 'LookupTx': n += 1
        if t['type'] == 'MappletTx' and t['mapplet'] in mp: n += sum(1 for y in mp[t['mapplet']]['transformations'] if y['type'] == 'LookupTx')
    if n: tot[x['name']] = n
print('mappings by total lookups (incl. inside mapplets):', tot.most_common(6))
