import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'perf_rules.py'); s = open(p, encoding='utf-8').read()
def sub(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (s.count(old), old[:80]); s = s.replace(old, new)
# F-20: wording from the data
sub("""wf_customer has none left: its two mappings read and write only dummy tables and exist to run a stored procedure in the pre/post SQL.' % '; '.join('%s / %s' % p for p in free),""",
    """%s' % ('; '.join('%s / %s' % p for p in free), ' '.join('%s reads %d and writes %d data table(s)%s.' % (n, len(data[n][0]), len(data[n][1]), ' (it mostly exists to run a stored procedure in the pre/post SQL)' if len(data[n][0]) + len(data[n][1]) <= 3 else '') for n in names if len(data[n][0]) + len(data[n][1]) <= 3)),""")
# DUMMY_* are placeholders, all of them
sub("if tb in ('DUMMY_TARGET', 'DUMMY_SOURCE') or 'WORKFLOW_RUNNING_STATUS' in tb or 'TABLE_REFRESH_CONTROL' in tb: continue   # bookkeeping, not data",
    "if tb.startswith('DUMMY_') or 'WORKFLOW_RUNNING_STATUS' in tb or 'TABLE_REFRESH_CONTROL' in tb: continue   # bookkeeping, not data")
sub("the DUMMY_SOURCE / DUMMY_TARGET placeholders.", "the DUMMY_* placeholders.")
# F-34: only the mappings that really have lookups
sub("""            add('Low', 'Performance', 'Each profiling mapping repeats the same reference lookups',
                [x['name'] for x in prf],
                '%d profiling mappings (m_prf_*) each contain up to %d lookups into CMX_ORS and staging reference tables, the same ones in every mapping, and each mapping uses its own rule mapplet instances. '
                'The reference data is therefore read once per mapping. Whether the lookups are cached is not stored in the export (cacheEnabled is not set), so the effect cannot be quantified here.'
                % (len(prf), common),
                ', '.join('%s=%d' % kv for kv in sorted(per.items())[:6]) + ' ...',""",
    """            with_lk = {k: v for k, v in per.items() if v}
            add('Low', 'Performance', 'Profiling mappings repeat reference lookups' if len(with_lk) > 1 else 'A profiling mapping holds %d reference lookups' % common,
                sorted(with_lk),
                '%d of %d profiling mappings (m_prf_*) contain lookups into CMX_ORS and staging reference tables (up to %d in one mapping). %s '
                'Whether the lookups are cached is not stored in the export (cacheEnabled is not set), so the effect cannot be quantified here.'
                % (len(with_lk), len(prf), common,
                   'The same lookups are repeated in each of them, and each uses its own rule mapplet instances, so the reference data is read once per mapping.' if len(with_lk) > 1
                   else 'The other %d have none. If more profiling mappings are built from this one, the lookups will be repeated in each.' % (len(prf) - len(with_lk))),
                ', '.join('%s=%d' % kv for kv in sorted(with_lk.items())[:6]) + (' ...' if len(with_lk) > 6 else ''),""")
open(p, 'w', encoding='utf-8').write(s); print('ok')
