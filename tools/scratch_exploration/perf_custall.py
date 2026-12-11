import json, sys, re, collections
m = json.load(open(sys.argv[1], encoding='utf-8')); M = {x['name']: x for x in m['mappings']}
x = M['m_cust_all']
c = collections.Counter(t['type'] for t in x['transformations'])
print('m_cust_all:', dict(c), '| target columns', len(x['targetCols']))
for t in x['transformations']:
    if t['type'] == 'TargetTx':
        a = t['dsoAttrs']; print('target', t['name'], {k: v for k, v in a.items() if k in ('truncateTargetTable', 'updateStrategy', 'preSql', 'postSql', 'preSQL', 'postSQL', 'commitInterval', 'bulk', 'loadType', 'targetLoadType')})
        print('   all dso attrs:', sorted(a.keys()))
    if t['type'] == 'SourceTx' and 'STG_APPEL' in t['name'].upper():
        a = t['dsoAttrs']; print('source', t['name'], '| keys', sorted(a.keys()), '| sql?', bool(a.get('sqlQuery')), '| filter:', a.get('filterCondition'))
