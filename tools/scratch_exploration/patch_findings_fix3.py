import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'findings.py')
s = open(p, encoding='utf-8').read()
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)

# F-11: say how many of the profiling mappings, keep wording true for 1 of N
nprf = "sum(1 for x in m['mappings'] if PRF(x['name']))"
sub("""    add('Medium', 'Data Mapping', 'Profiling column R_INDV_NMR_IDENTITAS_PSNGN has no source in all %d m_prf_* mappings' % len(prf),
        [u['mapping'] for u in prf],
        'In every m_prf_* mapping the Expression output of this column is "X = X" but no rule/mapplet output is wired to that input, so the PRF_* column is always NULL. '
        'The column name matches the spouse identity-number rule (nmr identitas pasangan).',
        '%d mappings: %s' % (len(prf), ', '.join(sorted({u['mapping'] for u in prf})[:5]) + ' ...'),""",
"""    _cols = sorted({u['column'] for u in prf}); _np = sum(1 for x in m['mappings'] if PRF(x['name']))
    add('Medium', 'Data Mapping', 'Profiling column%s %s ha%s no source in %d of %d m_prf_* mappings' % ('s' if len(_cols) > 1 else '', ', '.join(_cols), 've' if len(_cols) > 1 else 's', len({u['mapping'] for u in prf}), _np),
        [u['mapping'] for u in prf],
        'In %d of the %d m_prf_* mappings the Expression output of this column is "X = X" but no rule/mapplet output is wired to that input, so the PRF_* column is always NULL. '
        'The column name matches the spouse identity-number rule (nmr identitas pasangan).' % (len({u['mapping'] for u in prf}), _np),
        '%d mappings: %s' % (len({u['mapping'] for u in prf}), ', '.join(sorted({u['mapping'] for u in prf})[:5]) + (' ...' if len({u['mapping'] for u in prf}) > 5 else '')),""")

# F-10: title counts distinct targets, not (mapping,target) pairs
sub("""'NOT NULL ROWID_OBJECT is not mapped in %d targets' % len(rowid), [r['mapping'] for r in rowid],""",
    """'NOT NULL ROWID_OBJECT is not mapped in %d targets (%d mapping/target pairs)' % (len({r['target'] for r in rowid}), len(rowid)), [r['mapping'] for r in rowid],""")
sub("""'%d targets, e.g. %s' % (len(rowid), ', '.join(sorted({r['target'] for r in rowid})[:5])),""",
    """'%d targets in %d mappings, e.g. %s' % (len({r['target'] for r in rowid}), len({r['mapping'] for r in rowid}), ', '.join(sorted({r['target'] for r in rowid})[:5])),""")

# F-12: counts from the model
sub("""'Note: 146 of 231 mappings have maximumDataErrors=1 (85 use the default); in Developer""",
    """'Note: %d of %d mappings have maximumDataErrors=1 (%d use the default); in Developer""")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
