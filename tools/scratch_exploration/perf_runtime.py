import json, sys, collections, re
m = json.load(open(sys.argv[1], encoding='utf-8'))
# runtime attributes already captured per mapping
keys = collections.Counter()
for x in m['mappings']:
    for k in (x.get('runtime') or {}): keys[k] += 1
print('runtime keys captured on mappings:', dict(keys))
vals = collections.defaultdict(collections.Counter)
for x in m['mappings']:
    for k, v in (x.get('runtime') or {}).items(): vals[k][str(v)] += 1
for k, v in vals.items(): print(' ', k, dict(v.most_common(5)))
# parameters used, e.g. batch / date filters
print('example mapping keys:', sorted(m['mappings'][0].keys()))
