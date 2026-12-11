import json, re, os, collections
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, '..', 'findings.py'), encoding='utf-8').read()
i = src.index('def cat_(t):'); j = src.index('def mp_of')
ns = {'re': re}; exec(src[i:j], ns); cat_ = ns['cat_']
def rule(srcType, srcPrec, dbType, dbPrec):
    dc, sc = cat_(dbType), cat_(srcType)
    if sc != dc: return 'category mismatch %s->%s' % (sc, dc)
    if dc == 'str':
        sp, dp = int(srcPrec or 0), int(dbPrec or 0)
        if dp and sp > dp: return 'FLAGGED truncation %d -> %d' % (sp, dp)
    return 'no finding'
for st, sp, dt, dp in [('string','255','nvarchar2','255'), ('string','255','nvarchar2','15'), ('nstring','255','nvarchar2','15'), ('string','15','nvarchar2','255')]:
    print('%s(%s) -> %s(%s): %s' % (st, sp, dt, dp, rule(st, sp, dt, dp)))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
t = collections.Counter(); ft = collections.Counter()
for mp in M['mappings']:
    for c in mp['targetCols']:
        t[(c['dbType'] or '').lower()] += 1; ft[(c['ftype'] or '').lower()] += 1
print('db types on target columns:', t.most_common(12)); print('port types:', ft.most_common(8))
tt = collections.Counter((x.get('type') or '').lower() for tb in M['tables'] for x in tb.get('columns', []))
print('table definition column types:', tt.most_common(12))
