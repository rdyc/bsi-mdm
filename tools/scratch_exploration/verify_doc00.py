import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, '..'))
from sqlorder import outer_list
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
T = {t['id']: t for t in M['tables']}
ok = bad = 0; no = 0
for x in M['mappings']:
    for t in x['transformations']:
        if t['type'] == 'SourceTx' and (t['dsoAttrs'] or {}).get('sqlQuery'):
            q = t['dsoAttrs']['sqlQuery']; ports = t.get('ports', [])
            try: cols = outer_list(q)
            except Exception: no += 1; continue
            if cols is None: no += 1; continue
            if len(cols) == len(ports) and all(re.sub(r'.*\.', '', c[1] if isinstance(c, tuple) else str(c)).upper() == p.upper() for c, p in zip(cols, ports)): ok += 1
            else: bad += 1
print('SQL overrides: exact match', ok, '| differ (name or count)', bad, '| could not parse', no)
# connection agreement
byname = collections.defaultdict(set) if False else None
import collections
tn = collections.defaultdict(set)
for t in M['tables']: tn[t['name']].add(t['conn'])
dis = [(x['name'], t['table'], t['conn'], sorted(tn.get(t['table'], []))) for x in M['mappings'] for t in x['transformations'] if t['type'] in ('SourceTx', 'TargetTx') and t.get('table') in tn and t['conn'] not in tn[t['table']]]
print('source/target whose connection is not one of the table definition connections:', len(dis), dis[:3])
