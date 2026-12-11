"""Rules engine: model.json -> findings.json.  Every rule was first validated by hand against the raw XML."""
import json, re, sys, glob, os, csv, collections
from sqlorder import outer_list

MODEL, OUT, DICROOT = sys.argv[1], sys.argv[2], sys.argv[3]
m = json.load(open(MODEL, encoding='utf-8'))
id2n = m['mapIds']
F = []


def add(sev, cat, title, objs, detail, evidence, rec, conf='Confirmed in export', rows=None):
    F.append({'sev': sev, 'cat': cat, 'title': title, 'objects': sorted(set(objs)), 'detail': detail,
              'evidence': evidence, 'rec': rec, 'conf': conf, 'rows': rows or []})


def cat_(t):
    t = (t or '').lower()
    if any(x in t for x in ('char', 'string', 'text', 'clob')): return 'str'
    if any(x in t for x in ('int', 'dec', 'num', 'float', 'double', 'bigint', 'number')): return 'num'
    if any(x in t for x in ('date', 'time')): return 'date'
    return t or '?'


def mp_of(name):
    return next((x for x in m['mappings'] if x['name'] == name), None)


PRF = lambda n: n.startswith('m_prf_')
tables_by_id = {t['id']: t for t in m['tables']}

# ---------------------------------------------------------------- SECURITY
sec = [(w['name'], v['name'], v['secretLen']) for w in m['workflows'] for v in w['vars'] if v.get('secret')]
if sec:
    add('Critical', 'Security', 'Plaintext password stored in workflow variable',
        [s[0] for s in sec],
        'Workflow variable(s) %s hold a clear-text password as the initial value, in %d workflows. The same account (user shown in v_user) '
        'is used for every infacmd call. The value is present in the exported XML and therefore in any file share / repository the export is stored in. '
        '(Value is masked in these documents.)' % (sorted({s[1] for s in sec}), len(sec)),
        'Workflows: %s' % ', '.join(sorted({s[0] for s in sec})),
        'Rotate the password now. Pass it at run time instead (infacmd -pd with an environment variable from a protected profile / $INFA_DEFAULT_DOMAIN_PASSWORD, '
        'or a vault-backed parameter) and do not use the Administrator account for batch execution; create a service account with only the privileges required.')
adm = {v['initial'] for w in m['workflows'] for v in w['vars'] if v['name'] == 'v_user'}
if 'Administrator' in adm:
    add('High', 'Security', 'Batch orchestration runs as the domain Administrator account', ['wf_main'],
        'v_user = Administrator in the orchestration workflows; all infacmd startWorkflow / ps execute calls use it.',
        'Workflow variable v_user', 'Use a dedicated least-privilege service account.')

# env mismatch: read the environment words from the data, never from the file name
def _env(v):
    u = (v or '').upper()
    for k in ('PROD', 'UAT', 'DEV', 'SIT', 'QA', 'TEST'):
        if re.search(r'(^|[^A-Z])%s($|[^A-Z])' % k, u): return k
    return None
_envs = collections.defaultdict(lambda: collections.defaultdict(set))
for w in m['workflows']:
    for v in w['vars']:
        if v['name'] in ('v_service_name', 'v_domain_name', 'v_mrs_name') and _env(v['initial']):
            _envs[_env(v['initial'])][v['name']].add(w['name'])
_ann = m['meta'].get('projectAnn') or []
_ann_env = {_env(a_) for a_ in _ann if _env(a_)}
conn_name_mismatch = [c for c in m['connections'] if c['id'].split(':')[-1].lower() != (c['name'] or '').lower()]
_wf_env = {}
for e_, d_ in _envs.items():
    for ws_ in d_.values():
        for w_ in ws_: _wf_env.setdefault(w_, set()).add(e_)
_kinds = {e_ for s_ in _wf_env.values() for e_ in s_}
if len(_kinds | _ann_env) > 1 or conn_name_mismatch:
    ev = []
    for e_ in sorted(_envs):
        ws_ = sorted({w_ for l_ in _envs[e_].values() for w_ in l_})
        ev.append('%s: %d workflow(s) (%s%s)' % (e_, len(ws_), ', '.join(ws_[:4]), ' ...' if len(ws_) > 4 else ''))
    if _ann: ev.append('project annotation: %s' % ', '.join(_ann))
    for c in conn_name_mismatch: ev.append('connection id "%s" has display name "%s"' % (c['id'], c['name']))
    minor = sorted(e_ for e_ in _envs if e_ != max(_envs, key=lambda k: len({w_ for l_ in _envs[k].values() for w_ in l_})))
    add('Medium', 'Configuration', 'Environment markers are inconsistent (workflows point at more than one environment)',
        sorted({w_ for l_ in _envs.get(minor[0], {}).values() for w_ in l_}) if minor else ['wf_main'],
        'The workflow variables v_service_name / v_domain_name / v_mrs_name name %s. The project annotation says %s. %s'
        'A workflow that points at a different environment than the rest runs against the wrong domain or repository when it is started there.'
        % (' and '.join(sorted(_envs)) or 'no environment', ', '.join(_ann) or 'nothing',
           ('Connection ids and display names also differ: %s. ' % '; '.join('%s / %s' % (c['id'].split(':')[-1], c['name']) for c in conn_name_mismatch)) if conn_name_mismatch else ''),
        '; '.join(ev), 'Move service, domain and repository names into one environment parameter file, and check which workflows are meant for which environment before the next promotion.')

# ---------------------------------------------------------------- MAPPING: SQL positional
rows = []; n_sqlov = 0
for mp in m['mappings']:
    for t in mp['transformations']:
        if t['type'] == 'SourceTx' and t['dsoAttrs'].get('sqlQuery'):
            n_sqlov += 1
            sl = outer_list(t['dsoAttrs']['sqlQuery']); ports = [p.lower() for p in t['ports']]
            if sl is None or sl == ports: continue
            if len(sl) != len(ports):
                rows.append({'mapping': mp['name'], 'source': t['name'], 'kind': 'COUNT', 'detail': 'SQL returns %d columns, source has %d ports' % (len(sl), len(ports))})
                continue
            diffs = [(i, a, b) for i, (a, b) in enumerate(zip(sl, ports)) if a != b]
            swapped = [(i, a, b) for i, a, b in diffs if a in ports and b in sl and ports.index(a) != i]
            rows.append({'mapping': mp['name'], 'source': t['name'], 'kind': 'SWAP' if swapped else 'NAME',
                         'detail': ('; '.join('pos %d: SQL "%s" feeds port "%s"' % (i + 1, a, b) for i, a, b in diffs[:6]))})
sw = [r for r in rows if r['kind'] in ('SWAP', 'COUNT')]
if sw:
    add('High', 'Data Mapping', 'SQL override column order differs from source port order (values bound to the wrong port)',
        [r['mapping'] for r in sw],
        'A relational source with a custom SQL query binds result columns to ports by position. In these sources the select list returns columns in a different order '
        'than the ports, so the value of one column is loaded into another column.',
        ' | '.join('%s/%s: %s' % (r['mapping'], r['source'], r['detail']) for r in sw),
        'Reorder the select list (or the ports) so both are identical, then re-test. Add a regression check comparing STG.UPDATE_TIME vs STG.PROCESSED_DATE after load.',
        conf='Confirmed in export (binding behaviour to be confirmed by a test run)', rows=sw)
nm = [r for r in rows if r['kind'] == 'NAME']
if nm:
    add('Low', 'Data Mapping', 'SQL override aliases differ from source port names (positional match is OK, names misleading)',
        [r['mapping'] for r in nm], 'Position and count match, only the names differ. Works today, but any later re-order will silently mis-map data, and lineage tools show wrong names.',
        ' | '.join('%s/%s' % (r['mapping'], r['source']) for r in nm), 'Align aliases with the port names; keep the same order.', rows=nm)

# ---------------------------------------------------------------- MAPPING: row caps
pat = re.compile(r'(?i)\bSELECT\s+TOP\s+(\d+)|FETCH\s+FIRST\s+(\d+)\s+ROWS|\bLIMIT\s+(\d+)|ROWNUM\s*<=?\s*(\d+)')
caps = []
for mp in m['mappings']:
    for t in mp['transformations']:
        if t['type'] != 'SourceTx': continue
        q = t['dsoAttrs'].get('sqlQuery') or ''
        for mm in pat.finditer(q):
            v = int(next(g for g in mm.groups() if g))
            if v >= 1000:
                caps.append({'mapping': mp['name'], 'source': t['name'], 'cap': v, 'orderBy': bool(re.search(r'(?i)order\s+by', q)),
                             'watermark': bool(re.search(r'(?i)\$P_UPDATED_AT|\$P_BATCH', q))})
if caps:
    add('High', 'Data Mapping', 'Hard-coded row caps in source SQL (TOP / FETCH FIRST / LIMIT)',
        [c['mapping'] for c in caps],
        '%d sources limit the extract to 10,000 - 1,000,000 rows. %d of them also filter on an incremental watermark ($P_UPDATED_AT / $P_BATCH). '
        'If more rows changed than the cap since the last run, the surplus is never extracted, and if the watermark is then advanced they are skipped permanently. '
        '%d have no ORDER BY, so *which* rows survive the cap is not deterministic.' % (len(caps), sum(c['watermark'] for c in caps), sum(1 for c in caps if not c['orderBy'])),
        '; '.join('%s=%d' % (c['source'], c['cap']) for c in caps[:14]) + (' ...' if len(caps) > 14 else ''),
        'Confirm these caps are test leftovers. Remove them, or make the cap a mapping parameter and add ORDER BY <watermark column> so the watermark can only advance to the last row actually loaded.',
        conf='Confirmed in export (impact depends on how TABLE_REFRESH_CONTROL is advanced)', rows=caps)

# ---------------------------------------------------------------- MAPPING: unresolved / dead ports
dead = []
for mp in m['mappings']:
    for d in mp['deadInputs']:
        if d['hasDownstream']: dead.append({'mapping': mp['name'], **d})
if dead:
    add('Medium', 'Data Mapping', 'Unconnected input ports feed downstream logic (always NULL)',
        [d['mapping'] for d in dead],
        'Input ports with no upstream link but with a downstream link. Those values are NULL for the whole branch.',
        '%d ports in %s; e.g. %s' % (len(dead), sorted({d['mapping'] for d in dead}),
                                    ', '.join('%s.%s' % (d['tx'], d['port']) for d in dead[:8])),
        'Connect the ports, or remove them from the Union / target so intent is explicit. If NULL is intended, set an explicit NULL expression.', rows=dead)

# target columns linked but with no resolvable source: pure self-assignment "X = X" with nothing upstream
SELF = re.compile(r'^\w+\.(\w+) = (\w+)$')
unres = []
for mp in m['mappings']:
    for c in mp['targetCols']:
        if c['linked'] and not c['sources'] and c['logic'] and all((lambda mm: mm and mm.group(1) == mm.group(2))(SELF.match(l)) for l in c['logic']):
            unres.append({'mapping': mp['name'], 'target': c['target'], 'column': c['col'], 'logic': c['logic'][-1][:120]})
prf = [u for u in unres if PRF(u['mapping'])]
oth = [u for u in unres if not PRF(u['mapping']) and u['column'] != 'DATE_OPEN_CIF']
if prf:
    _cols = sorted({u['column'] for u in prf}); _np = sum(1 for x in m['mappings'] if PRF(x['name']))
    add('Medium', 'Data Mapping', 'Profiling column%s %s ha%s no source in %d of %d m_prf_* mappings' % ('s' if len(_cols) > 1 else '', ', '.join(_cols), 've' if len(_cols) > 1 else 's', len({u['mapping'] for u in prf}), _np),
        [u['mapping'] for u in prf],
        'In %d of the %d m_prf_* mappings the Expression output of this column is "X = X" but no rule/mapplet output is wired to that input, so the PRF_* column is always NULL. '
        'The column name matches the spouse identity-number rule (nmr identitas pasangan).' % (len({u['mapping'] for u in prf}), _np),
        '%d mappings: %s' % (len({u['mapping'] for u in prf}), ', '.join(sorted({u['mapping'] for u in prf})[:5]) + (' ...' if len({u['mapping'] for u in prf}) > 5 else '')),
        'Wire the matching rule mapplet output to the Expression, or drop the column from PRF_* and from the profile.', rows=prf)
if oth:
    add('Medium', 'Data Mapping', 'CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE has no source',
        sorted({u['mapping'] for u in oth}),
        'The target column is mapped, but the Expression port feeding it has no upstream link, so it is NULL for every row. The same port is unconnected in the APPEL and JFAST branches (see F-14) - '
        'the other branches have no such port at all, so the column is empty for every source.',
        '; '.join('%s.%s' % (u['target'], u['column']) for u in oth), 'Add the column to the STG tables and read it in m_cust_all, or remove it from CUSTOMER_ALL and from the STG pasangan landing mappings.', rows=oth)

# DATE_OPEN_CIF
mc = mp_of('m_cust_all')
if mc and any(c['col'] == 'DATE_OPEN_CIF' and not c['sources'] for c in mc['targetCols']):
    add('Medium', 'Data Mapping', 'CUSTOMER_ALL.DATE_OPEN_CIF is never populated; the date is routed into TANGGAL_CIF instead',
        ['m_cust_all'],
        'In the LOAN, DEPOSITO, SUPERCIF and TABUNGAN branches the Union port that receives Expression.DATE_OPEN_CIF is TANGGAL_CIF, '
        'and the Union port DATE_OPEN_CIF of those groups has no input. Target DATE_OPEN_CIF therefore has no source in any of the 20 branches. '
        'No downstream mapping reads it, so there is no impact today.',
        'Union ports TANGGAL_CIF (4 groups) fed by Expression_{LOAN,DEPOSITO,SUPERCIF,TABUNGAN}.DATE_OPEN_CIF',
        'Confirm the business intent. If TANGGAL_CIF is the master date, drop DATE_OPEN_CIF from CUSTOMER_ALL; otherwise rewire.', conf='Needs verification (intent)')

# ---------------------------------------------------------------- MAPPING: unmapped targets
rowid = []; avail = []
for mp in m['mappings']:
    src_ports = {}
    for t in mp['transformations']:
        if t['type'] == 'SourceTx': src_ports[t['name']] = {p.upper() for p in t.get('ports', [])}
    allsrc = set().union(*src_ports.values()) if src_ports else set()
    for tm in mp.get('targetMeta', []):
        for c in tm['unmappedDbColumns']:
            if c['name'] == 'ROWID_OBJECT' and c['nullable'] is False:
                rowid.append({'mapping': mp['name'], 'target': tm['table']})
            elif c['name'].upper() in allsrc:
                avail.append({'mapping': mp['name'], 'target': tm['table'], 'column': c['name']})
if rowid:
    add('Medium', 'Data Mapping', 'NOT NULL ROWID_OBJECT is not mapped in %d targets (%d mapping/target pairs)' % (len({r['target'] for r in rowid}), len(rowid)), [r['mapping'] for r in rowid],
        'Target columns defined NOT NULL are not mapped. Works only if the database supplies a default/sequence/trigger.',
        '%d targets in %d mappings, e.g. %s' % (len({r['target'] for r in rowid}), len({r['mapping'] for r in rowid}), ', '.join(sorted({r['target'] for r in rowid})[:5])),
        'Confirm a default/trigger exists on every listed table (STG and landing). Otherwise map it explicitly.', conf='Needs verification (DB side)', rows=rowid)
gel = [d for mp in m['mappings'] if mp['name'] == 'm_cust_all' for d in mp['deadInputs'] if d['port'].startswith('GELAR')]
gl_ldg = [{'mapping': mp['name'], 'target': tm['table'], 'column': c['name']} for mp in m['mappings'] if mp['name'].startswith('m_ldg_customer_') for tm in mp.get('targetMeta', []) for c in tm['unmappedDbColumns'] if c['name'].startswith('GELAR')]
if gel or gl_ldg:
    stg_lack = sorted({t['table'] for mp in m['mappings'] if mp['name'].startswith('m_cust_all_to_ldg_') for t in mp['transformations'] if t['type'] == 'TargetTx' and 'CUSTOMER' in t['table']})
    _tdef = {t['name']: t for t in m['tables']}
    _has_g = lambda tn: tn in _tdef and any(c['name'].upper() == 'GELAR_DEPAN' for c in _tdef[tn]['columns'])
    _mc = mp_of('m_cust_all')
    _srcs = [t['table'] for t in _mc['transformations'] if t['type'] == 'SourceTx'] if _mc else []
    _src_with = [t for t in _srcs if _has_g(t)]
    add('High', 'Data Mapping', 'Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables',
        ['m_cust_all'] + sorted({a['mapping'] for a in gl_ldg}),
        'GELAR_DEPAN / GELAR_BELAKANG exist in %d of the %d staging tables that m_cust_all reads and in the C_LDG_CUSTOMER_* landing tables (the MDM side), but NOT in CUSTOMER_ALL or in the %d C_LDG_CUSTOMER_*_STG tables in between. '
        'In m_cust_all %d Expression input ports named GELAR_* have no source (they are not read from STG and are not written to CUSTOMER_ALL). '
        'The %d m_ldg_customer_* mappings correctly leave the landing GELAR columns unmapped because their source table has no such column. Effect: titles extracted by the title mapplets are dropped, and the MDM landing columns are always NULL.' % (len(_src_with), len(_srcs), len(stg_lack), len(gel), len({a['mapping'] for a in gl_ldg})),
        'm_cust_all: %d unconnected GELAR ports; CUSTOMER_ALL and C_LDG_CUSTOMER_*_STG have no GELAR columns; landing tables have them' % len(gel),
        'Add GELAR_DEPAN/GELAR_BELAKANG to CUSTOMER_ALL and to the C_LDG_CUSTOMER_*_STG tables, read them in m_cust_all, pass them in m_cust_all_to_ldg_* and map them in m_ldg_customer_*; or remove the columns from the landing tables if titles are out of scope.',
        conf='Confirmed in export (business intent to be confirmed)', rows=gel + gl_ldg)

# ---------------------------------------------------------------- MAPPING: type / precision
imp = []; trunc = []
for mp in m['mappings']:
    if PRF(mp['name']): continue
    for c in mp['targetCols']:
        if not c['dbType']: continue
        dc = cat_(c['dbType']); lg = ' '.join(c['logic'])
        expl = bool(re.search(r'(?i)\b(TO_CHAR|TO_DATE|TO_INTEGER|TO_DECIMAL|TO_BIGINT|TO_FLOAT|CAST)\b', lg))
        for s, (t, p, sc) in c['srcDet'].items():
            if s.startswith('LKP:'): continue
            sc_ = cat_(t)
            if sc_ != dc and not expl:
                imp.append({'mapping': mp['name'], 'target': c['target'], 'column': c['col'], 'source': s, 'srcType': t, 'dbType': c['dbType'], 'kind': '%s->%s' % (sc_, dc)})
            if dc == 'str' and sc_ == 'str':
                try:
                    sp, dp = int(p or 0), int(c['dbPrec'] or 0)
                except Exception:
                    continue
                if dp and sp > dp:
                    trunc.append({'mapping': mp['name'], 'target': c['target'], 'column': c['col'], 'source': s, 'srcPrec': sp, 'dbPrec': dp})
sd = [i for i in imp if i['kind'] == 'str->date']
if sd:
    add('Medium', 'Data Mapping', 'String assigned to DATE column without an explicit TO_DATE (implicit conversion)', [i['mapping'] for i in sd],
        'A string port is written to a date column with no TO_DATE in the mapping. The conversion then depends on the date format configured for the run (the workflow tasks here use MM/DD/YYYY HH24:MI:SS), so source text in another format (for example YYYYMMDD) would fail or be misread.',
        '%d links, e.g. %s' % (len(sd), ', '.join('%s.%s' % (i['target'], i['column']) for i in sd[:6])),
        'Wrap with TO_DATE(<col>, \'<explicit format>\') and route unparsable values to a reject/DQ branch.', rows=sd)
nd = [i for i in imp if i['kind'] == 'num->str']
if nd:
    ro = sum(1 for i in nd if i['column'] == 'ROWID_OBJECT')
    add('Low', 'Data Mapping', 'Numeric/double port written to character column without explicit conversion', [i['mapping'] for i in nd],
        'Mostly ROWID_OBJECT (%d of %d): ROWID_OBJECT is char(14) in the Hub, but passes through a double port. A double is exact only up to ~15 digits, so long ROWID values could be altered or formatted in scientific notation.' % (ro, len(nd)),
        '%d links in %d mappings' % (len(nd), len({i['mapping'] for i in nd})), 'Declare the port as string(14) (or TO_CHAR) end-to-end.', rows=nd)
dd = [i for i in imp if i['kind'] == 'date->str']
if dd:
    add('Low', 'Data Mapping', 'Date written to character column without explicit TO_CHAR (format = session default)', [i['mapping'] for i in dd],
        'Output text format depends on the session date format (default MM/DD/YYYY HH24:MI:SS here), not on any explicit rule.',
        '%d links' % len(dd), 'Use TO_CHAR(date, \'YYYY-MM-DD\') or the format the Hub expects.', rows=dd)
if trunc:
    by = collections.Counter((t['srcPrec'], t['dbPrec']) for t in trunc)
    add('Medium', 'Data Mapping', 'Source precision larger than target column precision (possible truncation)', [t['mapping'] for t in trunc],
        'The source port is longer than the target column (most often %s). Safe only if the data is guaranteed to fit; otherwise Oracle raises ORA-12899. '
        'Note: %d of %d mappings have maximumDataErrors=1 (%d use the default); in Developer this is the number of non-fatal errors tolerated before the mapping fails, so a single oversized value may fail the whole load rather than reject one row - please confirm in your DIS version.'
        % (', '.join('%d to %d' % ab for ab, _ in by.most_common(3)),
           sum(1 for x in m['mappings'] if (x['runtime'] or {}).get('maximumDataErrors') == '1'), len(m['mappings']),
           sum(1 for x in m['mappings'] if (x['runtime'] or {}).get('maximumDataErrors') is None)),
        '%d links; most frequent (src->target): %s' % (len(trunc), ', '.join('%d->%d (%d)' % (a, b, n) for (a, b), n in by.most_common(6))),
        'For columns that carry codes/dates add a length check (LENGTH(col)<=N) routed to a reject table, or widen the target. Full list in the workbook (sheet Findings_Rows).', conf='Needs verification (data-dependent)', rows=trunc)

# ---------------------------------------------------------------- MAPPING: load strategy
app = []
for mp in m['mappings']:
    for t in mp['transformations']:
        if t['type'] == 'TargetTx':
            a = t['dsoAttrs']
            if a.get('truncateTargetTable') != 'true' and not a.get('updateStrategy') and t['conn'] not in ('FLAT_FILE',):
                app.append({'mapping': mp['name'], 'target': t['table']})
ref_app = [a for a in app if a['mapping'].startswith('m_ref_')]
if ref_app:
    sib = sum(1 for mp in m['mappings'] if mp['name'].startswith('m_ref_')) - len(ref_app)
    add('High', 'Data Mapping', 'Reference-data copy mappings append without truncating (duplicates on every re-run)', [a['mapping'] for a in ref_app],
        'These three m_ref_* mappings insert into *_DQ tables with Normal load and no truncate, while the %d sibling m_ref_* mappings truncate before load. '
        'Each re-run of wf_ref_mdm_dq duplicates the reference rows, which then multiply lookup matches in the DQ logic.' % sib,
        ', '.join('%s -> %s' % (a['mapping'], a['target']) for a in ref_app),
        'Enable "Truncate target table" (as the siblings do) or add a pre-SQL delete.')
upd = []
for mp in m['mappings']:
    for t in mp['transformations']:
        if t['type'] == 'TargetTx' and t['dsoAttrs'].get('updateStrategy'):
            tm = next(x for x in mp['targetMeta'] if x['table'] == t['table'])
            if not tm['pkCols'] and t['table'] != 'TABLE_REFRESH_CONTROL':
                upd.append({'mapping': mp['name'], 'target': t['table']})
if upd:
    add('Medium', 'Data Mapping', 'Update-else-insert targets have no primary key defined in the table definition', [u['mapping'] for u in upd],
        'Update-else-insert writes to HIST_* tables that have no primary/unique key in the imported definition. With no key defined, the update-else-insert has no key columns to match on; whether it inserts duplicates or updates every row depends on how the key was set in the Developer target properties, which the export does not show. Overall %d of %d imported table definitions have no PK.' % (sum(1 for t in m['tables'] if not t['primaryKey']), len(m['tables'])),
        '%d targets e.g. %s' % (len(upd), ', '.join(sorted({u['target'] for u in upd})[:6])),
        'Mark the business key (CIF + the identifying date/flag columns) as primary key in the HIST_* definitions and add the matching unique index in the DB.', conf='Needs verification (DB side)', rows=upd)

# ---------------------------------------------------------------- MAPPING: hard-coded test data
pat2 = re.compile(r"(?i)\bcif\s*(=|in)\s*\(?\s*'?\d{6,}")
hc = []
for mp in m['mappings'] + m['mapplets']:
    for t in mp['transformations']:
        blob = json.dumps(t.get('dsoAttrs') or {}) + (t.get('filter') or '')
        if pat2.search(blob): hc.append({'mapping': mp['name'], 'tx': t['name']})
if hc:
    add('Low', 'Data Mapping', 'Hard-coded CIF test filters in mapplet mpl_rt_rw', sorted({h['mapping'] for h in hc}),
        'Source SQL / filter restrict to specific CIFs (e.g. 1000000326, 90728478, 74468742). The mapplet is not used by any mapping, so there is no production impact now, but it would break any mapping that later uses it.',
        ', '.join('%s/%s' % (h['mapping'], h['tx']) for h in hc), 'Delete or clean the mapplet.', rows=hc)

# ---------------------------------------------------------------- MAPPING: params
pdef = [mp['name'] for mp in m['mappings'] if mp['params']]

# ---------------------------------------------------------------- LINEAGE: unused objects
ran = {id2n.get(t['mapping_id']) for w in m['workflows'] for t in w['tasks'] if t['mapping_id']}
notrun = sorted(x['name'] for x in m['mappings'] if x['name'] not in ran)
ldg_nr = [n for n in notrun if n.startswith('m_ldg_')]
if ldg_nr:
    stg_tg = {}
    for x in m['mappings']:
        if x['name'].startswith('m_cust_all_to_ldg_'):
            for t in x['transformations']:
                if t['type'] == 'TargetTx': stg_tg[t['table']] = x['name']
    fed = [n for n in ldg_nr if any(('C_LDG_' + re.match(r'm_ldg_(\w+?)_', n).group(1).upper()) in k for k in stg_tg)]
    add('Low', 'Hygiene', '%d landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them' % len(ldg_nr), ldg_nr,
        'The unscheduled mappings are the contact / beneficial / pasangan / pengurus / perusahaan mappings of the deposit, financing, supercif and savings sources. '
        'The matching m_cust_all_to_ldg_* mappings for those sources only write the CUSTOMER and SUPERCIF stage tables, so these mappings have nothing to read. '
        'They are consistent dead code, not lost data. Two naming oddities: "m_ldg_pasangan_tabunga" (typo) and a tabungan/TABGIRO naming mix.',
        ', '.join(ldg_nr[:10]) + ' ...', 'Delete them, or document that deposit/financing/savings sources are customer + supercif only.',
        conf='Confirmed in export')
dead_m = [n for n in notrun if not n.startswith('m_ldg_')]
if dead_m:
    add('Low', 'Hygiene', 'Mappings that no workflow runs (copies / stubs)', dead_m,
        'CopyOf_m_int_appel_ikurma is an exact copy of m_int_appel_ikurma; M_int_appel_ikurma_2 has no sources/targets; ResourceGetMapping is the REST placeholder.',
        ', '.join(dead_m), 'Delete copies and empty stubs; keep one version per mapping.')
inst = collections.Counter()
for x in m['mappings'] + m['mapplets']:
    for t in x['transformations']:
        if t['type'] == 'MappletTx': inst[t['mapplet']] += 1
um = sorted(p['name'] for p in m['mapplets'] if inst[p['name']] == 0)
if um:
    add('Low', 'Hygiene', 'Mapplets that are never instantiated', um, 'Unused reusable logic - and mpl_rt_rw contains hard-coded test CIFs.', ', '.join(um), 'Remove, or document as reserved.')

# ---------------------------------------------------------------- PERFORMANCE (structure only; see perf_rules.py)
import perf_rules
perf_rules.run(m, add)
import wf_rules
wf_rules.run(m, add)

# ---------------------------------------------------------------- WORKFLOWS
profs ={p['name'] for p in m['profiles']}
for w in m['workflows']:
    for t in w['tasks']:
        if t['type'] == 'CommandTask' and t['command'] and ' ps ' in t['command']:
            mm = re.search(r'-opn\s+"?([^"\s]+)', t['command'])
            if mm and mm.group(1).split('/')[-1] not in profs:
                add('High', 'Orchestration', 'Command task executes a profile that does not exist', [w['name']],
                    'Task %s runs infacmd ps for "%s" - the export has no such profile; the existing profile is PRF_WISE. The WISE profiling step will always fail.' % (t['name'], mm.group(1)),
                    '%s / %s: %s' % (w['name'], t['name'], mm.group(1)), 'Change -opn to MDM_BSI/Profilings/PRF_WISE.')
fid = {a['name']: a for a in m['apps']}
wfid = {w['id']: w['name'] for w in m['workflows']}
inapp = {wfid.get(f['workflow']) for a in m['apps'] for f in a['features']}
nia = sorted(set(wfid.values()) - inapp)
called = {re.search(r'-wf\s+(\S+)', t['command']).group(1) for w in m['workflows'] for t in w['tasks'] if t['command'] and '-wf ' in t['command']}
if nia:
    add('Medium', 'Orchestration', 'Workflows that are not part of any application (cannot be deployed/started by infacmd wfs)', nia,
        'startWorkflow only works for workflows in a deployed Application. %s are in none. %s' % (', '.join(nia),
         ('%s %s started by another workflow with infacmd (%s); check that it is deployed elsewhere. ' % (', '.join(sorted(set(nia) & called)), 'is' if len(set(nia) & called) == 1 else 'are', 'which only works for a deployed application') if (set(nia) & called) else '')
         + ('%s %s called by no other workflow.' % (', '.join(sorted(set(nia) - called)), 'is' if len(set(nia) - called) == 1 else 'are') if (set(nia) - called) else '')),
        ', '.join(nia), 'Add them to an application or remove them (wf_int_surrounding/wf_hist_surrounding duplicate what wf_source_* + wf_core_banking do).')
# infacmd calls that name a workflow or an application that this export does not define
_wf_names = {w['name'] for w in m['workflows']}; _app_names = {a['name'] for a in m['apps']}
_apps_vals = collections.defaultdict(set)
for w in m['workflows']:
    for v in w['vars']:
        if v['name'] == 'v_apps_name' and v['initial']: _apps_vals[v['initial']].add(w['name'])
_bad_apps = {k: sorted(v) for k, v in _apps_vals.items() if k not in _app_names}
_bad_wf = collections.defaultdict(list)
for w in m['workflows']:
    for t in w['tasks']:
        mm_ = re.search(r'startWorkflow.*?-wf\s+(\S+)', t.get('command') or '')
        if mm_ and not mm_.group(1).startswith('$') and mm_.group(1) not in _wf_names: _bad_wf[mm_.group(1)].append('%s/%s' % (w['name'], t['name']))
if _bad_apps or _bad_wf:
    _calls = sum(1 for w in m['workflows'] for t in w['tasks'] if '${var:v_apps_name}' in (t.get('command') or '') and any(w['name'] in v for k, v in _bad_apps.items()))
    add('Medium', 'Orchestration', 'infacmd calls name an application or a workflow that is not in this export',
        sorted({x for v in _bad_apps.values() for x in v} | {x.split('/')[0] for v in _bad_wf.values() for x in v}),
        '%s%s The export holds these applications: %s. These names may exist in the target domain under another export or project, and the export cannot show that. '
        'If they do not exist there, the command fails when it runs.'
        % (('The variable v_apps_name is set to %s, which is not an application in this export; %d command task(s) in those workflows pass it to infacmd -a. ' %
            ('; '.join('"%s" in %s' % (k, ', '.join(v)) for k, v in sorted(_bad_apps.items())), _calls)) if _bad_apps else '',
           ('%s %s started by name but no workflow of that name is defined here (%s).' %
            (', '.join(sorted(_bad_wf)), 'is' if len(_bad_wf) == 1 else 'are', '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in sorted(_bad_wf.items())))) if _bad_wf else '',
           ', '.join(sorted(_app_names)) or 'none'),
        '%s; %s' % ('; '.join('v_apps_name=%s' % k for k in sorted(_bad_apps)) or 'no unknown application names', '; '.join('-wf %s' % k for k in sorted(_bad_wf)) or 'no unknown workflow names'),
        'Check in the target domain that every application name used in v_apps_name is deployed, and that wf_clone_dwh_dev (or its replacement) exists. If the applications were renamed, update v_apps_name (one place per workflow) and the command text.',
        'Needs verification')
cp = [w['name'] for w in m['workflows'] if w['name'].startswith('wf_main_cp_')]
if cp:
    add('Low', 'Hygiene', 'Seven wf_main_cp_* workflows are partial copies of wf_main', cp,
        'Each repeats the same command tasks (infacmd, status files, profiling) with their own copy of the credentials variable - every logic change must be made 8 times.',
        ', '.join(cp), 'Replace with parameterised entry points (a start-step parameter) in one workflow, or document them as restart helpers.')
status_paths = sorted({re.search(r'(/[\w/.-]+)', t['command']).group(1).rsplit('/', 1)[0] for w in m['workflows'] for t in w['tasks'] if t['type'] == 'CommandTask' and t['command'] and 'status_wf' in t['command']})
add('Low', 'Orchestration', 'Status is exchanged through log files in hard-coded OS paths', ['wf_main'], 'Failure markers are written with echo to %s and read with head from /app/wf_log. A path change, permission problem or stale file silently changes the branch taken.' % ', '.join(status_paths),
    'Command tasks ct_failed_*, ct_get_info', 'Write status to the existing WORKFLOW_RUNNING_STATUS table only (m_write_status already does), and drop the file protocol.')

# ---------------------------------------------------------------- PROFILES
pbad = []
for p in m['profiles']:
    names = [t['name'] for t in p['tasks']]; rec = [r['name'] for r in p['records']]
    exp = p['name'].replace('PRF_', '')
    if any(n != p['name'] for n in names): pbad.append((p['name'], names, rec))
if pbad:
    _np = len(m['profiles'])
    _first = collections.Counter(t for _, ns_, _r in pbad for t in ns_).most_common(1)[0]
    _other = collections.Counter(t for _, ns_, _r in pbad for t in ns_ if t != _first[0])
    # a profile whose profiled object belongs to a different profile name (e.g. PRF_NOS_CILEM -> HIST_APPEL)
    _wrong_rec = [(a_, c_) for a_, b_, c_ in pbad if c_ and a_.replace('PRF_', '').upper() not in ','.join(c_).upper()]
    add('Medium', 'Data Quality', 'Profiles carry the task name of another profile (task name / profiled object not updated)', [p[0] for p in pbad],
        'In %d of %d profiles the ProfileTask name differs from the profile name; %d of them carry the name %s.%s%s'
        % (len(pbad), _np, _first[1], _first[0],
           (' Others: %s.' % ', '.join('%s (%d)' % kv for kv in _other.most_common())) if _other else '',
           (' The profiled object does not match the profile name for: %s - so those quality results describe another source.' % '; '.join('%s profiles %s' % (a_, ','.join(c_)) for a_, c_ in _wrong_rec)) if _wrong_rec else ''),
        '; '.join('%s: task=%s record=%s' % (a, ','.join(b), ','.join(c)) for a, b, c in pbad[:5]) + (' ...' if len(pbad) > 5 else ''),
        'Rename the tasks to match their profile and re-point any profile whose record does not match its name, so results are not attributed to the wrong profile.')

# profile rule bindings (ProfileDefinition/DerivedFieldSet): added after reviewing XML elements the first pass did not read
id2mp = {x['id']: x['name'] for x in m['mapplets']}
rule_all = {x['name'] for x in m['mapplets'] if x['name'].startswith('r_')}
rb_sets = {}
mism = collections.Counter()
for p in m['profiles']:
    bound = set()
    for r in p.get('rules', []):
        tgt = id2mp.get(r['ruleMapplet'])
        bound.add(tgt)
        if tgt and tgt != r['name']: mism[(r['name'], tgt)] += 1
    rb_sets[p['name']] = bound
if mism:
    (bn, tn), cnt = mism.most_common(1)[0]
    mpx = {x['name']: x for x in m['mapplets']}
    def _ports(n):
        inp = [t for t in mpx[n]['transformations'] if t['type'] == 'MappletInputTx'][0]['ports']
        return {q['name']: q.get('precision') for q in inp}
    pa, pb = _ports(bn), _ports(tn)
    prec_diff = '; '.join('%s: %s in %s vs %s in %s' % (k, pa[k], bn, pb.get(k), tn) for k in pa if pa[k] != pb.get(k)) or 'none'
    add('Medium', 'Data Quality', 'Profile rule binding points at a different rule mapplet than its name says',
        [p['name'] for p in m['profiles']],
        'In %d of %d profiles the rule binding named %s is bound to mapplet %s (the other profiles use the matching name). The mapplet that does carry the name %s is bound by no profile '
        '(it is also listed under the unused-mapplets finding). The rule expressions in the two mapplets are the same apart from whitespace, but their input and output port precisions differ '
        '(%s). Every profile binds the same set of %d rule mapplets, so the results are probably the same today, but a change to the mapplet named %s will not reach %d of the profiles.'
        % (cnt, len(m['profiles']), bn, tn, bn, prec_diff, len(next(iter(rb_sets.values()))), bn, cnt),
        '; '.join('%s -> %s (x%d)' % (a, b, c) for (a, b), c in mism.items()),
        'Re-point the binding to the mapplet with the matching name and delete the duplicate (or rename it), so there is one definition of the rule.')
nb = sorted(rule_all - set().union(*rb_sets.values())) if rb_sets else []
nrules = {p['name']: (len(p.get('rules', [])), sum(len(r['outputs']) for r in p.get('rules', []))) for p in m['profiles']}
claimed = [p['name'] for p in m['profiles'] if 'Rules Applied' in (p['desc'] or '')]
if claimed:
    one = nrules[claimed[0]]
    add('Low', 'Data Quality', 'Profile descriptions state a rule count that the export does not show',
        claimed,
        '%d profile descriptions say "608 Rules Applied" (93 audit + 200 regulator for individuals, 100 audit + 215 regulator for non-individuals). '
        'Each of these profiles contains %d rule bindings producing %d rule outputs. The audit/regulator split is not stored in the export, so the 608 figure cannot be reproduced from the file.'
        % (len(claimed), one[0], one[1]),
        'PRF_WISE: %d bindings, %d outputs; description: 608' % nrules.get('PRF_WISE', (0, 0)),
        'Confirm what the 608 counts (for example one rule per audit or regulator requirement mapped to a column) and either correct the description or add the missing rules.',
        'Needs verification')

# optimizer pushdown setting on mappings (read from Mapping/characteristics/Characteristic/configs/OptimizerConfig)
pd = [x['name'] for x in m['mappings'] if x.get('pushdown')]
_lvs = collections.Counter(str((t.get('cfg') or {}).get('optimizationLevel')) for w in m['workflows'] for t in w['tasks'] if t['type'] == 'MappingTask')
_nt = sum(_lvs.values()); _lv = ', '.join(sorted(_lvs)) if len(_lvs) == 1 else 'set differently (%s)' % ', '.join('%s x%d' % kv for kv in _lvs.most_common())
if pd:
    add('Low', 'Configuration', 'Pushdown optimisation is set on %d of %d mappings and not on the rest' % (len(pd), len(m['mappings'])), pd,
        'The mapping-level optimiser setting pushdownType = source is stored on these mappings only. It includes m_cust_all, the 20-way union that builds CUSTOMER_ALL. '
        'Whether it takes effect depends on the optimisation level of the workflow task that runs the mapping, which is %s on all %d mapping tasks in the export, and on the product version. The export does not show which.' % (_lv, _nt),
        ', '.join(pd), 'Confirm whether pushdown is intended for these mappings. If not, clear it; if it is, document why only these %d use it.' % len(pd), 'Needs verification')

# control characters inside expressions (found in a later export: a stray SUB character in cleansing regular expressions)
CTRL_RE = re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f]')
ctrl_hits = []
for x in m['mapplets']:                         # mapplets only: the mappings that use them repeat the same text
    for t in x['transformations']:
        for e in (t.get('exprs') or []):
            ex = e.get('expr') or ''
            for mo in CTRL_RE.finditer(ex):
                ctrl_hits.append({'mapplet': x['name'], 'transformation': t['name'], 'port': e.get('port'), 'char': 'x%02x' % ord(mo.group(0)),
                                  'context': ex[max(0, mo.start() - 25):mo.end() + 12].replace(mo.group(0), '<0x%02X>' % ord(mo.group(0)))})
if ctrl_hits:
    add('Medium', 'Data Mapping', 'Control character inside expressions (stray character in a cleansing regular expression)',
        [h['mapplet'] for h in ctrl_hits],
        '%d expressions in %d mapplets contain a non-printing control character (%s). It sits inside a character class such as [\\t\\r\\n\\<0x1A>!@#$%%^&*?"<>], '
        'which looks like a stray keystroke in the editor. The mappings that use these mapplets carry the same text. It is most likely not intended, so the cleansing regex may not do what it reads like.'
        % (len(ctrl_hits), len({h['mapplet'] for h in ctrl_hits}), ', '.join(sorted({h['char'] for h in ctrl_hits}))),
        '; '.join('%s/%s.%s: ...%s...' % (h['mapplet'], h['transformation'], h['port'], h['context']) for h in ctrl_hits[:4]) + (' ...' if len(ctrl_hits) > 4 else ''),
        'Open each listed mapplet in Developer, delete the stray character from the expression, and re-test the address and name cleansing on sample rows. '
        'Whether the character matters at run time depends on how the regex engine treats it: Needs verification.',
        'Needs verification', rows=ctrl_hits)

# ---------------------------------------------------------------- TABLE DEFINITIONS
dup = collections.defaultdict(list)
for t in m['tables']: dup[(t['name'], t['conn'])].append(t['id'])
dups = {k: v for k, v in dup.items() if len(v) > 1}
if dups:
    add('Low', 'Hygiene', 'Table definitions imported twice (same name, same connection)', [k[0] for k in dups],
        '%d tables exist twice as separate objects. Mappings may point at either copy; edits to one are not reflected in the other.' % len(dups),
        ', '.join(sorted({k[0] for k in dups})[:10]) + ' ...', 'Consolidate into a single definition and re-point mappings.')
usedtd = {t.get('tableDef') for x in m['mappings'] + m['mapplets'] for t in x['transformations'] if t.get('tableDef')}
unused = [t for t in m['tables'] if t['id'] not in usedtd]
add('Info', 'Hygiene', '%d of %d imported table definitions are not used by any mapping' % (len(unused), len(m['tables'])), [t['name'] for t in unused[:50]],
    'Mostly CMX_ORS C_BO_* lookup tables and duplicate definitions.', 'See sheet Tables (column Used).', 'Optional clean-up.')

# ---------------------------------------------------------------- REFERENCE DATA / DICTIONARIES
rt_used = collections.Counter()
for x in m['mappings'] + m['mapplets']:
    for t in x['transformations']:
        for s in t.get('strategies', []) or []:
            for r in s.get('refTables', []): rt_used[r] += 1
        if t['type'] == 'LookupTx' and t.get('lookupTable'): rt_used[t['lookupTable']] += 1
unused_rt = [r['name'] for r in m['refTables'] if rt_used.get(r['name'], 0) == 0]
if unused_rt:
    add('Low', 'Data Quality', 'Reference tables defined but referenced by no standardiser or lookup', unused_rt,
        'Reference_Kelurahan(_1) are not used although two kelurahan mapplets (mpl_kel_not_null, mpl_kelurahan_isnull) exist - they presumably match against another table. Reference_Cleansing_Custom_String, reff_jenis_pekerjaan, reff_negara and indv_nama_ibu_kandung_lama are also unused.',
        ', '.join(unused_rt), 'Confirm they are retired, otherwise wire them in. Remove from the project to reduce import size.')
dic_info = []
for f in sorted(glob.glob(os.path.join(DICROOT, '*', '*.dic'))):
    rows_ = list(csv.reader(open(f, encoding='utf-8', errors='replace')))
    std = collections.defaultdict(set); first = collections.Counter();
    for r in rows_:
        if not r: continue
        k = r[0].strip().upper(); first[k] += 1
        for v in r[1:]:
            v = v.strip().upper()
            if v and not v.startswith(';'): std[v].add(k)
    amb = {v: sorted(s) for v, s in std.items() if len(s) > 1}
    dups_ = [k for k, c in first.items() if c > 1]
    dic_info.append({'file': os.path.basename(f), 'dir': os.path.basename(os.path.dirname(f)), 'rows': len(rows_), 'bytes': os.path.getsize(f), 'ambiguous': amb, 'dupStd': dups_})
gb = next((d for d in dic_info if d['file'] == 'Reference_Gelar_Belakang.dic'), None)
if gb and gb['ambiguous']:
    add('Medium', 'Data Quality', 'Reference_Gelar_Belakang.dic: a variant is listed under two different standard titles',
        ['Reference_Gelar_Belakang.dic'],
        'A standardiser replaces a variant by the standard value of the entry that contains it. When one variant appears under two entries the result depends on row order. '
        'Example: variant "SPO." is listed under both "S.PD." and "A.MD.KG." - one of them (a typo of SPD) will win, so the wrong academic title can be written to the customer name.',
        '; '.join('%s: %s' % (k, ' / '.join(v)) for k, v in gb['ambiguous'].items()),
        'Remove the shared variant from the entry that does not own it, then re-run the standardiser regression.', conf='Confirmed in dictionary file',
        rows=[{'file': gb['file'], 'variant': k, 'standards': ' / '.join(v)} for k, v in gb['ambiguous'].items()])
emp = [d['file'] for d in dic_info if d['bytes'] == 0]
if emp:
    add('Low', 'Data Quality', 'Empty dictionary file', emp, 'indv_nama_ibu_kandung_lama.dic is 0 bytes and the reference table of the same name is unused.', ', '.join(emp), 'Delete or populate.')

# ---------------------------------------------------------------- LOOKUPS
lk = collections.Counter()
for x in m['mappings'] + m['mapplets']:
    for t in x['transformations']:
        if t['type'] == 'LookupTx' and t.get('lookupConn') == 'CMX_ORS' and t['lookup'].get('persistentCache') == 'true': lk[x['name']] += 1
if lk:
    add('Low', 'Data Mapping', 'Persistent lookup cache on CMX_ORS reference tables', list(lk),
        '%d lookups cache C_BO_* hub tables persistently. After the m_ref_* refresh the cache must be rebuilt or the old reference values continue to be used.' % sum(lk.values()),
        ', '.join('%s x%d' % kv for kv in list(lk.items())[:6]), 'Disable persistence, or make "recache from source" part of wf_ref_mdm_dq.', conf='Needs verification (cache refresh)')

order = {'Critical': 0, 'High': 1, 'Medium': 2, 'Low': 3, 'Info': 4}
F.sort(key=lambda f: (order[f['sev']], f['cat'], f['title']))
for i, f in enumerate(F, 1): f['id'] = 'F-%02d' % i
json.dump({'findings': F, 'dic': dic_info, 'stats': {'sqlOverrides': n_sqlov, 'sqlOverridesDiffer': len(rows)}}, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(collections.Counter(f['sev'] for f in F))
for f in F: print(f['id'], f['sev'], f['cat'], '|', f['title'][:95], '| n=%d' % len(f['objects']), 'rows=%d' % len(f['rows']))
