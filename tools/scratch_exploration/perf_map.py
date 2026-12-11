import json, re, sys, collections
m = json.load(open(sys.argv[1], encoding='utf-8'))
M = {x['name']: x for x in m['mappings']}
def stats(x):
    c = collections.Counter(t['type'] for t in x['transformations'])
    # a mapplet instance counts its inner transformations too
    return c
print('%-26s %4s %4s %4s %4s %4s %4s %4s %5s' % ('mapping', 'tx', 'src', 'tgt', 'lkp', 'join', 'unio', 'mplt', 'cols'))
rows = []
for n, x in M.items():
    c = stats(x)
    rows.append((sum(c.values()), n, c, len(x['targetCols'])))
for tot, n, c, cols in sorted(rows, reverse=True)[:14]:
    print('%-26s %4d %4d %4d %4d %4d %4d %4d %5d' % (n, tot, c['SourceTx'], c['TargetTx'], c['LookupTx'], c['JoinerTx'], c['UnionTx'], c['MappletTx'], cols))
