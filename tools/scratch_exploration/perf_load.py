import json, sys, collections
m = json.load(open(sys.argv[1], encoding='utf-8'))
c = collections.Counter(); ex = collections.defaultdict(list); layer = collections.defaultdict(collections.Counter)
for x in m['mappings']:
    for t in x['transformations']:
        if t['type'] != 'TargetTx': continue
        a = t['dsoAttrs']; lt = a.get('loadType')
        c[lt] += 1; ex[lt].append(x['name'])
        if t.get('conn') != 'FLAT_FILE': layer[lt][t.get('conn')] += 1
print('load type on all target instances:', dict(c))
print('by connection:', {k: dict(v) for k, v in layer.items()})
# truncate vs not, with Normal load
tr = collections.Counter()
for x in m['mappings']:
    for t in x['transformations']:
        if t['type'] == 'TargetTx':
            a = t['dsoAttrs']; tr[(a.get('loadType'), a.get('truncateTargetTable'), 'updateStrategy' if a.get('updateStrategy') else 'insert')] += 1
print('(loadType, truncate, strategy):', dict(tr))
print('commit-related attributes seen:', sorted({k for x in m['mappings'] for t in x['transformations'] if t['type']=='TargetTx' for k in t['dsoAttrs']}))
