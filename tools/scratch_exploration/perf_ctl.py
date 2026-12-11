import json, sys, re
m = json.load(open(sys.argv[1], encoding='utf-8')); M = {x['name']: x for x in m['mappings']}
for n in ('m_int_loan', 'm_int_deposito', 'm_int_tabungan', 'm_int_supercif'):
    if n not in M: continue
    x = M[n]
    for t in x['transformations']:
        if t['type'] == 'TargetTx' and 'TABLE_REFRESH' in (t.get('table') or t['name']).upper():
            a = t['dsoAttrs']; print(n, '->', t['name'], '| update strategy:', a.get('updateStrategy'), '| truncate:', a.get('truncateTargetTable'))
    # which row does it write? look at the expression that builds TABLE_NAME / ID
    for t in x['transformations']:
        for e in (t.get('exprs') or []):
            if re.search(r'(?i)table_name|src_system', e['port']): print('     ', t['name'], e['port'], '=', e['expr'][:110])
