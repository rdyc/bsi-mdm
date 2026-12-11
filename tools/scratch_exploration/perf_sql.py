import json, sys, re, collections
m = json.load(open(sys.argv[1], encoding='utf-8'))
rows = []
for x in m['mappings']:
    for t in x['transformations']:
        if t['type'] != 'SourceTx': continue
        q = (t['dsoAttrs'].get('sqlQuery') or '')
        if not q: continue
        ql = re.sub(r'\s+', ' ', q)
        rows.append({'map': x['name'], 'src': t['name'], 'conn': t.get('conn'),
                     'wm': bool(re.search(r'(?i)\$P_UPDATED_AT|\$P_BATCH|update_time|last_update|updated_at|\$\$', ql)),
                     'where': bool(re.search(r'(?i)\bwhere\b', ql)),
                     'star': bool(re.search(r'(?i)select\s+(distinct\s+)?\*|\w\.\*', ql)),
                     'fn_on_col': len(re.findall(r'(?i)\b(?:TO_CHAR|TO_DATE|CONVERT|CAST|TRUNC|UPPER|LOWER|SUBSTR|LTRIM|RTRIM|TRIM)\s*\(\s*\w+\.?\w*\s*[,)]', re.split(r'(?i)\bwhere\b', ql, 1)[1] if re.search(r'(?i)\bwhere\b', ql) else '')),
                     'join': len(re.findall(r'(?i)\bjoin\b', ql)), 'subq': len(re.findall(r'(?i)\(\s*select\b', ql)),
                     'distinct': bool(re.search(r'(?i)select\s+distinct', ql)), 'orderby': bool(re.search(r'(?i)order\s+by', ql)),
                     'union': len(re.findall(r'(?i)\bunion\b', ql)), 'len': len(ql)})
print('source SQL overrides:', len(rows))
print('no WHERE at all (full extract every run):', sum(1 for r in rows if not r['where']))
print('no watermark / incremental predicate    :', sum(1 for r in rows if not r['wm']))
print('SELECT * / alias.*                       :', sum(1 for r in rows if r['star']))
print('function wrapped around a filter column  :', sum(1 for r in rows if r['fn_on_col']))
print('DISTINCT                                 :', sum(1 for r in rows if r['distinct']))
print('ORDER BY in source query                 :', sum(1 for r in rows if r['orderby']))
print('with subqueries / unions                 :', sum(1 for r in rows if r['subq'] or r['union']))
print('\nfull extracts (no watermark), by connection:')
c = collections.Counter(r['conn'] for r in rows if not r['wm']); print(dict(c))
print('\nfull extracts:')
for r in rows:
    if not r['wm']: print('  %-34s %-34s %-12s where=%s join=%d len=%d' % (r['map'], r['src'][:34], r['conn'], r['where'], r['join'], r['len']))
