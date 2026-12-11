"""Performance-structure rules. Imported by findings.py.

These rules read the shape of the project (what waits for what, how much work is bookkeeping, how targets are loaded).
They do NOT know run times: the export has no timings, row counts or database statistics. Every finding therefore says
what the structure allows, and is marked Needs verification where the effect depends on measured data.
"""
import re, collections


def _children(w):
    out = []
    for t in w['tasks']:
        c = t.get('command') or ''
        mm = re.search(r'startWorkflow.*?-wf\s+(\S+)', c)
        if mm: out.append((t['name'], mm.group(1), bool(re.search(r'(^|\s)-w(\s|$)', c))))
    return out


def _reach(w):
    out = collections.defaultdict(list)
    for f in w['flows']: out[f['from']].append(f['to'])
    memo = {}
    def go(n):
        if n in memo: return memo[n]
        seen = set(); st = [n]
        while st:
            x = st.pop()
            for y in out[x]:
                if y not in seen: seen.add(y); st.append(y)
        memo[n] = seen
        return seen
    return go


def run(m, add):
    id2n = m['mapIds']
    W = {w['name']: w for w in m['workflows']}
    M = {x['name']: x for x in m['mappings']}

    # ------------------------------------------------------------ 1. the main workflow is a serial chain
    root = W.get('wf_main')
    if root:
        ch = _children(root)
        sw = {n: wf for n, wf, _ in ch}
        reach = _reach(root)
        R = {n: reach(n) & set(sw) for n in sw}
        stages = [n for n in sw if not sw[n].startswith('wf_source_')]
        overlap = [(sw[a], sw[b]) for i, a in enumerate(stages) for b in stages[i + 1:] if b not in R[a] and a not in R[b]]
        src = [n for n in sw if sw[n].startswith('wf_source_')]
        waits = sum(1 for _, _, w_ in ch if w_)
        if len(stages) >= 4:
            order = []
            seen = set(); front = [next(t['name'] for t in root['tasks'] if t['type'] == 'StartTask')]
            out = collections.defaultdict(list)
            for f in root['flows']: out[f['from']].append(f['to'])
            T = {t['name']: t for t in root['tasks']}
            while front:
                nxt = []
                for n in front:
                    if n in seen: continue
                    seen.add(n)
                    if n in sw and not sw[n].startswith('wf_source_'): order.append(sw[n])
                    nxt += [x for x in out[n] if 'FAILED' not in (T[x].get('command') or '')]
                front = nxt
            add('High', 'Performance', 'The main workflow runs its stages one after another',
                ['wf_main'],
                'wf_main starts %d child workflows with infacmd startWorkflow -w, which waits for each child to finish (%d of %d calls wait). '
                'Of the %d child workflows that are not sources, only %d pair(s) may run at the same time; every other stage waits for the stage before it. '
                '%d source workflows may all run together. The run time of the serial stages therefore adds up instead of overlapping.'
                % (len(ch), waits, len(ch), len(stages), len(overlap), len(src)),
                'Order: %s -> [%d source workflows in parallel]. Pairs allowed to overlap: %s'
                % (' -> '.join(order[:4]), len(src), ', '.join('%s + %s' % p for p in overlap) or 'none'),
                'Start with the stages that share no data and move them behind one parallel gateway. In the data of this export, wf_ref_mdm_dq, wf_customer and wf_core_banking '
                'share no table with each other apart from orchestration status tables (see the finding on independent early stages). '
                'The time saved depends on how long each stage takes; measure the stage times first.',
                'Needs verification')

    # ------------------------------------------------------------ 2. early stages with no data overlap
    def rw(wf):
        r = set(); wr = set()
        for t in W[wf]['tasks']:
            if t['type'] != 'MappingTask': continue
            x = M.get(id2n.get(t['mapping_id']))
            if not x: continue
            for tx in x['transformations']:
                tb = (tx.get('table') or tx['name']).upper()
                if tb.startswith('DUMMY_') or 'WORKFLOW_RUNNING_STATUS' in tb or 'TABLE_REFRESH_CONTROL' in tb: continue   # bookkeeping, not data
                if tx['type'] == 'SourceTx': r.add(tb)
                if tx['type'] == 'TargetTx': wr.add(tb)
                if tx['type'] == 'LookupTx': r.add((tx.get('lookupTable') or tx['name']).upper())
        return r, wr
    def _maps(wf):
        return [M.get(id2n.get(t['mapping_id'])) for t in W[wf]['tasks'] if t['type'] == 'MappingTask' and M.get(id2n.get(t['mapping_id']))]
    def n_maps(wf): return len(_maps(wf))
    def sp_maps(wf):
        n = 0
        for x in _maps(wf):
            if any(tx['type'] == 'TargetTx' and (tx.get('table') or '').upper().startswith('DUMMY_') and re.search(r'(?i)(^|[^A-Za-z_])CALL[ ]', (tx.get('dsoAttrs') or {}).get('preSQL') or '') for tx in x['transformations']): n += 1
        return n
    names = [n for n in ('wf_ref_mdm_dq', 'wf_customer', 'wf_core_banking') if n in W]
    if root and len(names) >= 2 and all(n in {wf for _, wf, _ in _children(root)} for n in names):
        data = {n: rw(n) for n in names}
        free = []
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                ra, wa = data[a]; rb, wb = data[b]
                if not ((wa & rb) | (wb & ra) | (wa & wb)): free.append((a, b))
        if free:
            add('Medium', 'Performance', 'Early stages have no shared data but still run in sequence',
                ['wf_main'] + sorted({x for p in free for x in p}),
                'These workflow pairs read and write different tables (ignoring the status, control and dummy tables), but wf_main runs them one after the other: %s. '
                'Tables counted exclude TABLE_REFRESH_CONTROL, WORKFLOW_RUNNING_STATUS and the DUMMY_* placeholders. %s' % ('; '.join('%s / %s' % p for p in free), ' '.join('%s reads %d and writes %d data table(s)%s.' % (n, len(data[n][0]), len(data[n][1]), (' (%d of its %d mappings only run a stored procedure from the pre/post SQL of a dummy target)' % (sp_maps(n), n_maps(n)) if sp_maps(n) else '')) for n in names if len(data[n][0]) + len(data[n][1]) <= 3)),
                '; '.join('%s: reads %d, writes %d data tables' % (n, len(data[n][0]), len(data[n][1])) for n in names),
                'Run them behind one parallel gateway if the stored procedures they call (SP_MAIN_JOB_CORE_BANKING, SP_MAIN_JOB_HIST_CORE_BANKING) do not depend on each other. '
                'The procedure bodies are not in the export, so a hidden dependency cannot be excluded: check with the database owner.',
                'Needs verification')

    # ------------------------------------------------------------ 3. independent pipelines chained in series
    chain_hits = []
    for wn, w in W.items():
        maps = [t for t in w['tasks'] if t['type'] == 'MappingTask']
        out = collections.defaultdict(list)
        for f in w['flows']: out[f['from']].append(f['to'])
        T = {t['name']: t for t in w['tasks']}
        # follow a straight chain of mapping tasks (each has exactly one successor mapping)
        starts = [t['name'] for t in maps if sum(1 for f in w['flows'] if f['to'] == t['name']) == 1]
        for s in starts:
            seq = [s]; cur = s
            while True:
                nx = [x for x in out[cur] if T[x]['type'] == 'MappingTask']
                allnx = out[cur]
                if len(allnx) == 1 and len(nx) == 1 and nx[0] not in seq: seq.append(nx[0]); cur = nx[0]
                else: break
            if len(seq) >= 6: chain_hits.append((wn, [id2n.get(T[x]['mapping_id']) for x in seq]))
    seen_w = set()
    for wn, seq in chain_hits:
        if wn in seen_w: continue
        seen_w.add(wn)
        pairs = []
        for i in range(0, len(seq) - 1, 2):
            a, b = seq[i], seq[i + 1]
            pairs.append((a, b))
        # pipelines: group by the REPL_/HIST_ table names they touch
        def tabs(n):
            x = M.get(n); r = set(); wr = set()
            if not x: return r, wr
            for tx in x['transformations']:
                tb = (tx.get('table') or tx['name']).upper()
                if 'TABLE_REFRESH_CONTROL' in tb or 'WORKFLOW_RUNNING_STATUS' in tb: continue
                if tx['type'] == 'SourceTx': r.add(tb)
                if tx['type'] == 'TargetTx': wr.add(tb)
            return r, wr
        groups = []
        for a, b in pairs:
            ra, wa = tabs(a); rb, wb = tabs(b)
            if wa & rb: groups.append((a, b, ra | wa | rb | wb))
        indep = all(not (g1[2] & g2[2]) for i, g1 in enumerate(groups) for g2 in groups[i + 1:]) if len(groups) >= 3 else False
        if indep:
            add('Medium', 'Performance', 'Independent load pipelines are chained in series in %s' % wn, [wn],
                '%s runs %d mappings in a single line. The first %d of them form %d source-to-history pipelines (%s) that touch different tables, apart from the shared watermark table TABLE_REFRESH_CONTROL, '
                'where each pipeline writes its own row. Nothing in the data forces them to wait for each other.'
                % (wn, len(seq), 2 * len(groups), len(groups), '; '.join('%s -> %s' % (a, b) for a, b, _ in groups)),
                ' -> '.join(seq),
                'Put the pipelines behind a parallel gateway. TABLE_REFRESH_CONTROL has no primary key in its table definition, so test concurrent updates of different rows on the database before relying on this.',
                'Needs verification')

    # ------------------------------------------------------------ 4. bookkeeping launches
    bk_names = ('m_get_wf_status', 'm_write_status', 'm_get_last_update_date', 'm_get_last_update_date_ms', 'm_cek_status_dwh_repl')
    bk = collections.Counter(); tot_by_wf = {}
    for w in m['workflows']:
        for t in w['tasks']:
            if t['type'] == 'MappingTask':
                n = id2n.get(t['mapping_id'])
                if n in bk_names: bk[n] += 1
    if root:
        mp = [id2n.get(t['mapping_id']) for t in root['tasks'] if t['type'] == 'MappingTask']
        b = sum(1 for n in mp if n in bk_names)
    else:
        mp = []; b = 0
    total_bk = sum(bk.values())
    if total_bk >= 20:
        add('Low', 'Performance', 'Workflow status is read and written by launching a full mapping each time',
            ['wf_main'] if root else [],
            'Status is exchanged by starting a Data Integration Service mapping (%s). That is %d launches across all workflows%s. '
            'Each launch includes job start-up, a database connection and a log entry to read or write one row, and they sit on the critical path between stages. '
            'The export has no timings, so the cost per launch is unknown.'
            % (', '.join('%s x%d' % kv for kv in bk.most_common()), total_bk, (', and %d of the %d mapping tasks in wf_main' % (b, len(mp))) if root else ''),
            ', '.join('%s x%d' % kv for kv in bk.most_common()),
            'Time one launch of m_get_wf_status. If it is more than a second or two, ask whether a command task that reads the status table (or the exit code of startWorkflow -w, which the workflow already tests in v_exit_code) can replace it. '
            'The mapping may be used because it reads the per-mapping result, which the exit code alone may not give.',
            'Needs verification')

    # ------------------------------------------------------------ 5. load type
    lt = collections.Counter(); bulk = 0
    for x in m['mappings']:
        for t in x['transformations']:
            if t['type'] == 'TargetTx' and t.get('conn') != 'FLAT_FILE':
                lt[(t['dsoAttrs'] or {}).get('loadType')] += 1
    n_db = sum(lt.values())
    if n_db and lt.get('Normal', 0) == n_db:
        landing = sum(1 for x in m['mappings'] for t in x['transformations'] if t['type'] == 'TargetTx' and t.get('conn') == 'CMX_ORS')
        add('Low', 'Performance', 'Every database target uses the Normal load type',
            [x['name'] for x in m['mappings'] if x['name'].startswith('m_cust_all') or x['name'].startswith('m_ldg_')][:40],
            'All %d database targets (including %d landing tables on CMX_ORS and the %d-way CUSTOMER_ALL load) have loadType = Normal; none uses Bulk. '
            'Whether Bulk is faster or even allowed depends on the database, the indexes, constraints and triggers on the target tables, which the export does not show.'
            % (n_db, landing, sum(1 for t in M['m_cust_all']['transformations'] if t['type'] == 'SourceTx') if 'm_cust_all' in M else 0),
            'loadType counts: %s' % dict(lt),
            'Test Bulk on one truncate-and-load target (for example CUSTOMER_ALL) with the same data and compare run times. Keep Normal where the target has triggers or needs per-row error handling.',
            'Needs verification')

    # ------------------------------------------------------------ 6. repeated lookups in profiling
    mpl = {x['name']: x for x in m['mapplets']}
    prf = [x for x in m['mappings'] if x['name'].startswith('m_prf_')]
    if prf:
        def n_lk(x):
            n = 0
            for t in x['transformations']:
                if t['type'] == 'LookupTx': n += 1
                if t['type'] == 'MappletTx' and t['mapplet'] in mpl: n += sum(1 for y in mpl[t['mapplet']]['transformations'] if y['type'] == 'LookupTx')
            return n
        per = {x['name']: n_lk(x) for x in prf}
        common = max(per.values()) if per else 0
        if common >= 10:
            with_lk = {k: v for k, v in per.items() if v}
            add('Low', 'Performance', 'Profiling mappings repeat reference lookups' if len(with_lk) > 1 else 'A profiling mapping holds %d reference lookups' % common,
                sorted(with_lk),
                '%d of %d profiling mappings (m_prf_*) %s lookups into CMX_ORS and staging reference tables (up to %d in one mapping). %s '
                'Whether the lookups are cached is not stored in the export (cacheEnabled is not set), so the effect cannot be quantified here.'
                % (len(with_lk), len(prf), 'has' if len(with_lk) == 1 else 'have', common,
                   'The same lookups are repeated in each of them, and each uses its own rule mapplet instances, so the reference data is read once per mapping.' if len(with_lk) > 1
                   else 'The other %d have none. If more profiling mappings are built from this one, the lookups will be repeated in each.' % (len(prf) - len(with_lk))),
                ', '.join('%s=%d' % kv for kv in sorted(with_lk.items())[:6]) + (' ...' if len(with_lk) > 6 else ''),
                'Check the lookup cache setting in Developer for one rule mapplet. Persistent caches (set on most of these lookups) help only when the cache file is kept between runs.',
                'Needs verification')
