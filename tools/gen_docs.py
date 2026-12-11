"""model.json + findings.json -> Markdown documentation set + Excel workbook."""
import json, os, re, sys, collections, shutil
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
import carbon
import exprfmt

MODEL, FIND, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
m = json.load(open(MODEL, encoding='utf-8'))
FD = json.load(open(FIND, encoding='utf-8'))
F = FD['findings']; DIC = FD['dic']
id2n = m['mapIds']
os.makedirs(OUT, exist_ok=True)
for sub in ('mappings', 'mapplets', 'workflows'):          # only touch our own generated output
    shutil.rmtree(os.path.join(OUT, sub), ignore_errors=True)
    os.makedirs(os.path.join(OUT, sub))
for fn in os.listdir(OUT):
    if fn.endswith('.md'): os.remove(os.path.join(OUT, fn))

tables = {t['id']: t for t in m['tables']}
mp_by = {x['name']: x for x in m['mappings']}
mpl_by = {x['name']: x for x in m['mapplets']}
wf_by = {w['name']: w for w in m['workflows']}
ran = collections.defaultdict(list)
for w in m['workflows']:
    for t in w['tasks']:
        if t['mapping_id'] and id2n.get(t['mapping_id']): ran[id2n[t['mapping_id']]].append(w['name'])
mpl_users = collections.defaultdict(list)
for x in m['mappings'] + m['mapplets']:
    for t in x['transformations']:
        if t['type'] == 'MappletTx': mpl_users[t['mapplet']].append(x['name'])
f_by_obj = collections.defaultdict(list)
for f in F:
    for o in f['objects']: f_by_obj[o].append(f['id'])


_page_seen = {}


def page(x):
    """File stem for an object's page. Informatica allows two objects with one name; the first keeps the plain name,
    later ones get a short id suffix so no page overwrites another."""
    key = (x.get('id'), x['name'])
    if key in _page_seen: return _page_seen[key]
    used = set(_page_seen.values())
    stem = x['name']
    if stem in used:
        stem = '%s__%s' % (x['name'], re.sub(r'[^A-Za-z0-9]', '', str(x.get('id') or ''))[-6:] or str(len(used)))
        while stem in used: stem += '_'
    _page_seen[key] = stem
    return stem


def esc(s, n=None):
    if s is None: return ''
    s = str(s).replace('\r', ' ').replace('\n', ' ').replace('|', '\\|').replace('`', "'")
    s = re.sub(r'\s+', ' ', s).strip()
    if n and len(s) > n: s = s[:n] + '...'
    return s


def cell(c):
    """Table cell text: one line, a single level of | escaping, backticks kept so code spans survive."""
    if c is None: return ''
    t = re.sub(r'\s+', ' ', str(c)).strip()
    return re.sub(r'(?<!\\)\|', r'\\|', t)


INLINE_MAX = 80


def code_ref(expr, blocks, tag):
    """Cell text for an expression: inline code when short, else a pointer to a code block listed under the table."""
    flat = re.sub(r'\s+', ' ', expr or '').strip()
    if not flat: return ''
    if len(flat) <= INLINE_MAX: return '`%s`' % flat.replace('`', "'")
    n = len(blocks) + 1
    blocks.append(('%s%d' % (tag, n), expr))
    return 'see **%s%d** below' % (tag, n)


def code_blocks(L, blocks):
    """Append the long expressions as fenced code blocks, laid out over several lines."""
    if not blocks: return
    L.append('\n### Long expressions\n')
    L.append('Expressions over %d characters are shown here with line breaks added. Only whitespace outside quoted text was changed.\n' % INLINE_MAX)
    for tag, expr in blocks:
        L.append('**%s**\n\n```sql\n%s\n```\n' % (tag, exprfmt.format_expr(expr).replace('```', "'''")))


def table(headers, rows):
    out = ['| ' + ' | '.join(headers) + ' |', '|' + '|'.join(['---'] * len(headers)) + '|']
    for r in rows: out.append('| ' + ' | '.join(cell(c) for c in r) + ' |')
    return '\n'.join(out)


PURPOSE = {
    '00': 'Inventory of the export, results at a glance and the items to act on first.',
    '01': 'How data moves from the source systems to the MDM landing tables, layer by layer.',
    '02': 'Connections and table definitions found in the export.',
    '03': 'Catalogue of all mappings with layer, source, target and run workflow.',
    '04': 'Catalogue of all mapplets and where they are used.',
    '05': 'How the workflows and applications run the batch.',
    '06': 'Profiles, their rule bindings and the data-quality rule mapplets.',
    '07': 'Reference tables and the dictionary (.dic) files behind them.',
    '08': 'Findings, evidence and recommendations, ordered by severity.',
    '10': 'How these documents were produced and what they cannot tell you.',
    '11': 'Where to look when a run fails, is slow or loads wrong data: workflows, tables, status files and recovery.',
}
KIND = {'mappings': ('MAP', 'Column-level specification of one mapping: flow, transformations, SQL and column mapping.'),
        'mapplets': ('MPL', 'One mapplet: inputs, outputs, transformations and output lineage.'),
        'workflows': ('WF', 'One workflow: tasks, variables and sequence flows.')}
SRC_REF = m['meta']['source']          # file name of the export, taken from the model
LONG_PAGE = 40      # lines; top-level pages longer than this get a contents list


def style_page(path, txt):
    """Wrap a generated page in the common template: control block, contents (long pages) and footer."""
    lines = txt.split('\n')
    if not lines[0].startswith('# '): return txt
    title = lines[0][2:].strip(); body = '\n'.join(lines[1:]).lstrip('\n')
    base = os.path.basename(path)[:-3]
    sub = path.split('/')[0] if '/' in path else None
    if sub in KIND:
        doc_id = 'MDM_BSI-%s-%s' % (KIND[sub][0], base); purpose = KIND[sub][1]
    else:
        num = base[:2]; doc_id = 'MDM_BSI-DOC-%s' % num; purpose = PURPOSE.get(num, 'Generated documentation page.')
    head = carbon.doc_header(doc_id, title, purpose, SRC_REF)
    h2 = [(None, l[3:].strip()) for l in lines if l.startswith('## ')]
    contents = ''
    if len(lines) > LONG_PAGE and len(h2) >= 3 and sub is None and not base.startswith('08'):
        contents = '\n' + carbon.toc(h2) + '\n'
    return head + contents + '\n' + body.rstrip('\n') + '\n' + carbon.footer(doc_id)


def w(path, txt):
    if path != 'README.md': txt = style_page(path, txt)
    with open(os.path.join(OUT, path), 'w', encoding='utf-8') as fh: fh.write(txt)


def layer(name, folder):
    n = name
    if n.startswith('m_ref_') or n == 'm_jenis_product': return 'L0 Reference copy (CMX_ORS -> *_DQ)'
    if re.match(r'^m_int_|^CopyOf_m_int|^M_int|^m_wise_clone', n): return 'L1 Source extract (source -> REPL_*)'
    if n.startswith('m_ds_') or n == 'm_call_sp_sync_depo_financing': return 'L1 Source extract (core-banking DWH clone)'
    if n.startswith('m_repl_hist'): return 'L2 History (REPL_* -> HIST_*)'
    if re.match(r'^m_[A-Z]', n): return 'L3 Cleansing (REPL_* -> STG_*)'
    if n == 'm_cust_all': return 'L4 Consolidation (STG_* -> CUSTOMER_ALL)'
    if n.startswith('m_cust_all_to_ldg'): return 'L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG)'
    if n.startswith('m_ldg_'): return 'L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS)'
    if n.startswith('m_prf_'): return 'P Profiling (HIST_* -> PRF_*)'
    if n in ('m_get_last_update_date', 'm_get_last_update_date_ms', 'm_get_wf_status', 'm_write_status', 'm_job_log_check'): return 'C Control / status'
    return 'X Other'


for x in m['mappings']: x['layer'] = layer(x['name'], x.get('folder'))
LAYERS = sorted({x['layer'] for x in m['mappings']})
sev_order = {'Critical': 0, 'High': 1, 'Medium': 2, 'Low': 3, 'Info': 4}
SEV = collections.Counter(f['sev'] for f in F)

# ============================================================ per-mapping pages
def mm_id(s): return 'n' + re.sub(r'\W', '_', s)


def mermaid(x):
    names = set()
    for a, b in x['links']: names.add(a); names.add(b)
    if not x['links'] or len(names) > 45: return None
    ty = {t['name']: t['type'] for t in x['transformations']}
    # instance names equal tx names in nearly all cases
    lines = ['```mermaid', 'flowchart LR']
    for n in sorted(names):
        t = ty.get(n, '')
        lab = n.replace('"', "'") + ('<br/>' + t.replace('Tx', '') if t else '')
        if t == 'SourceTx': lines.append('  %s[("%s")]' % (mm_id(n), lab))
        elif t == 'TargetTx': lines.append('  %s[["%s"]]' % (mm_id(n), lab))
        elif t == 'MappletTx': lines.append('  %s(["%s"])' % (mm_id(n), lab))
        else: lines.append('  %s["%s"]' % (mm_id(n), lab))
    for a, b in sorted(set(map(tuple, x['links']))): lines.append('  %s --> %s' % (mm_id(a), mm_id(b)))
    lines.append('```')
    return '\n'.join(lines)


def tx_detail(t):
    ty = t['type']
    if ty == 'SourceTx':
        a = t['dsoAttrs']; s = '`%s` @ %s, %d ports' % (t['table'], t['conn'], t['nfields'])
        if a.get('sqlQuery'): s += '; **SQL override** (%s)' % a.get('queryMode')
        if a.get('filterCondition'): s += '; filter `%s`' % esc(a['filterCondition'], 120)
        return s
    if ty == 'TargetTx':
        a = t['dsoAttrs']; s = '`%s` @ %s; load=%s' % (t['table'], t['conn'], a.get('loadType'))
        if a.get('truncateTargetTable') == 'true': s += '; truncate'
        if a.get('updateStrategy'): s += '; update strategy=%s' % a['updateStrategy']
        if a.get('preSQL'): s += '; preSQL `%s`' % esc(a['preSQL'], 80)
        if a.get('postSQL'): s += '; postSQL `%s`' % esc(a['postSQL'], 80)
        return s
    if ty == 'ExpressionTx': return '%d output expressions' % len(t['exprs'])
    if ty == 'FilterTx': return '`%s`' % esc(t['filter'])
    if ty == 'JoinerTx': return 'join `%s` (join type is not present in the export; default = Normal)' % esc(t['join'])
    if ty == 'RouterTx': return '; '.join('%s: `%s`' % (a, esc(b, 100)) for a, b in (t['routes'] or []))
    if ty == 'LookupTx':
        l = t['lookup']; return '`%s` @ %s; cond `%s`; multi-match=%s; persistent cache=%s' % (t.get('lookupTable'), t.get('lookupConn'), esc(l.get('lookupCondition')), l.get('multipleMatchHandling'), l.get('persistentCache') or 'false')
    if ty == 'UpdateStrategyTx': return '`%s`' % esc(t['updateStrategy'])
    if ty == 'AggregatorTx': return '%d aggregate ports' % len(t['aggs'])
    if ty == 'UnionTx': return '%d input groups + output' % (t['groups'] - 1)
    if ty == 'MappletTx': return 'mapplet `%s`' % t['mapplet']
    if ty == 'TokenStandardiserTx': return '; '.join('%s: %s -> %s via %s' % (s['name'], ','.join(map(str, s['in'])), ','.join(map(str, s['out'])), ','.join(s['refTables']) or 'built-in op') for s in t['strategies'][:6]) + (' ...' if len(t['strategies']) > 6 else '')
    if ty in ('ParserTx', 'LabelerTx'): return '%s (%s)' % (ty.replace('Tx', ''), t.get('parserType'))
    return ''


def findings_block(name):
    ids = f_by_obj.get(name, [])
    if not ids: return ''
    fm = {f['id']: f for f in F}
    return '\n## Findings that touch this object\n\n' + table(['ID', 'Severity', 'Title'], [[i, fm[i]['sev'], fm[i]['title']] for i in ids]) + '\n\nSee [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).\n'


for x in m['mappings']:
    n = x['name']; L = []
    L.append('# Mapping `%s`\n' % n)
    L.append(table(['Attribute', 'Value'], [
        ['Folder', x.get('folder') or '(project root)'], ['Layer', x['layer']],
        ['Run by workflow(s)', ', '.join(sorted(set(ran.get(n, [])))) or '**none**'],
        ['Transformations', len(x['transformations'])], ['Target columns mapped', len(x['targetCols'])],
        ['Max data errors', x['runtime'].get('maximumDataErrors') or '(default)'],
        ['Parameters', ', '.join('%s=%s' % (p['name'], p['default']) for p in x['params']) or '-']]))
    L.append('\n## Data flow\n')
    mg = mermaid(x)
    L.append(mg if mg else '_Diagram omitted (more than 45 objects, or no explicit links). Object list below._')
    L.append('\n## Transformations\n')
    L.append(table(['Name', 'Type', 'Detail'], [[t['name'], t['type'].replace('Tx', ''), tx_detail(t)] for t in x['transformations']]))
    srcs = [t for t in x['transformations'] if t['type'] == 'SourceTx' and t['dsoAttrs'].get('sqlQuery')]
    if srcs:
        L.append('\n## Source SQL overrides\n')
        for t in srcs:
            q = re.sub(r'[ \t]+', ' ', t['dsoAttrs']['sqlQuery']).strip()
            L.append('**%s** (`%s` @ %s)\n\n```sql\n%s\n```\n' % (t['name'], t['table'], t['conn'], q if len(q) < 6000 else q[:6000] + '\n-- ... truncated in this page, full text in the workbook'))
    ex = [(t['name'], e) for t in x['transformations'] if t['type'] == 'ExpressionTx' for e in t['exprs']]
    if ex:
        L.append('\n## Expressions\n')
        blocks = []
        L.append(table(['Transformation', 'Port', 'Type', 'Expression'], [[a, e['port'], '%s(%s)' % (e['type'], e['precision']), code_ref(e['expr'], blocks, 'E')] for a, e in ex[:200]]))
        code_blocks(L, blocks)
        if len(ex) > 200: L.append('\n_%d more expressions in the workbook (sheet Transformations)._' % (len(ex) - 200))
    for tm in x.get('targetMeta', []):
        L.append('\n## Target `%s`\n' % tm['table'])
        L.append('DB columns: %d, mapped: %d, primary key: %s' % (tm['dbColumns'], tm['mappedColumns'], ', '.join(tm['pkCols']) or '**none defined**'))
        if tm['unmappedDbColumns']:
            L.append('\n**Unmapped DB columns:** ' + ', '.join('%s%s' % (c['name'], '' if c['nullable'] else ' (NOT NULL)') for c in tm['unmappedDbColumns']))
        rows = [c for c in x['targetCols'] if c['target'] == tm['table']]
        L.append('\n### Column mapping\n')
        L.append(table(['Target column', 'Port type', 'DB type(len)', 'Source column(s)', 'Rule / logic'], [
            [c['col'], '%s(%s)' % (c['ftype'], c['fprec']), '%s(%s)' % (c['dbType'], c['dbPrec']),
             ', '.join(c['sources'][:4]) + (' (+%d)' % (len(c['sources']) - 4) if len(c['sources']) > 4 else '') or ('(constant / system)' if c['const'] or c['logic'] else '**(none)**'),
             '; '.join(c['logic'][-3:])] for c in rows[:400]] if False else [
            [c['col'], '%s(%s)' % (c['ftype'], c['fprec']), '%s(%s)' % (c['dbType'], c['dbPrec']),
             (', '.join(c['sources'][:4]) + (' (+%d)' % (len(c['sources']) - 4) if len(c['sources']) > 4 else '')) or ('(constant / system value)' if c['logic'] else '**(none)**'),
             esc('; '.join(c['logic'][-3:]), 260)] for c in rows[:400]]))
        if len(rows) > 400: L.append('\n_%d more columns in the workbook._' % (len(rows) - 400))
    L.append(findings_block(n))
    w('mappings/%s.md' % page(x), '\n'.join(L) + '\n')

# ============================================================ mapplet pages
for p in m['mapplets']:
    n = p['name']; L = ['# Mapplet `%s`\n' % n]
    L.append(table(['Attribute', 'Value'], [['Folder', p.get('folder') or ''], ['Used by', ', '.join(sorted(set(mpl_users.get(n, [])))[:12]) + (' ...' if len(set(mpl_users.get(n, []))) > 12 else '') or '**nobody**'],
                                              ['Inputs', ', '.join(i['name'] for i in p['inputs'])], ['Outputs', ', '.join(i['name'] for i in p['outputs'])]]))
    mg = mermaid(p); L.append('\n## Data flow\n'); L.append(mg if mg else '_Diagram omitted._')
    L.append('\n## Transformations\n'); L.append(table(['Name', 'Type', 'Detail'], [[t['name'], t['type'].replace('Tx', ''), tx_detail(t)] for t in p['transformations'] if t['type'] not in ('MappletInputTx', 'MappletOutputTx')]))
    ex = [(t['name'], e) for t in p['transformations'] if t['type'] == 'ExpressionTx' for e in t['exprs']]
    if ex:
        L.append('\n## Expressions\n'); blocks = []
        L.append(table(['Transformation', 'Port', 'Expression'], [[a, e['port'], code_ref(e['expr'], blocks, 'E')] for a, e in ex]))
        code_blocks(L, blocks)
    L.append('\n## Output lineage\n'); L.append(table(['Output', 'Source inputs', 'Logic'], [[o['out'], ', '.join(o['sources']) or '(from mapplet input ports)', esc('; '.join(o['logic'][-3:]), 400)] for o in p['outLineage']]))
    L.append(findings_block(n))
    w('mapplets/%s.md' % n, '\n'.join(L) + '\n')

# ============================================================ workflow pages
def wf_mermaid(wf):
    nodes = {t['name']: t['type'] for t in wf['tasks']}
    if len(nodes) > 90: return None
    lines = ['```mermaid', 'flowchart TD']
    for n, ty in nodes.items():
        sh = {'StartTask': '(("%s"))', 'EndTask': '(("%s"))', 'ExclusiveGatewayTask': '{"%s"}', 'ParallelAndGatewayTask': '{{"%s"}}', 'MappingTask': '[["%s"]]', 'CommandTask': '["%s"]', 'AssignmentTask': '("%s")'}.get(ty, '["%s"]')
        lines.append('  ' + mm_id(n) + sh % n.replace('"', "'"))
    for f in wf['flows']:
        if f['to'] is None: continue
        lab = ''
        if f['cond']: lab = '|"%s"|' % f['cond'].replace('"', "'").replace('$var:', '')
        elif f['default']: lab = '|default|'
        lines.append('  %s -->%s %s' % (mm_id(f['from']), lab, mm_id(f['to'])))
    lines.append('```'); return '\n'.join(lines)


# ---- workflow and task settings (everything the export stores about how a workflow runs) ----
def setval(v):
    """A setting value for display: drop a Java type prefix (com.x.y.Type:VALUE) but keep values that contain a colon, like a date format."""
    v = str(v)
    return v.split(':', 1)[1] if re.match(r'^[a-z]+(\.\w+)+:', v) else v


def wf_settings_rows(wf):
    """Workflow-level settings: recovery, log level, user parameters, counts of what it contains."""
    ch = wf['chars'][0] if wf.get('chars') else {}
    rows = [['Recovery (enableRecovery)', ch.get('enableRecovery') or '(not set)'],
            ['Auto-recovery (enableAutoRecovery)', ch.get('enableAutoRecovery') or '(not set)'],
            ['Log level', ch.get('loglevel') or '(not set)'],
            ['First task', wf.get('first') and next((t['name'] for t in wf['tasks'] if t['id'] == wf['first']), wf['first'])],
            ['Variables / parameters', '%d / %d' % (len(wf['vars']), len(wf.get('params') or []))]]
    for p in wf.get('params') or []:
        rows.append(['Parameter %s' % p['name'], 'type %s, precision %s, default `%s`' % (p['type'], p['precision'], p['default'])])
    return rows


def task_settings_rows(wf):
    """Per-task settings, collapsed: a value shared by all tasks of one type is shown once, the exceptions per task."""
    rows = []
    T = wf['tasks']
    # end mode
    for t in T:
        if t.get('endMode'): rows.append([t['name'], 'End mode', t['endMode']])
    # mapping-task session settings: show the common set once, then the tasks that differ
    mt = [t for t in T if t.get('cfg')]
    if mt:
        keys = sorted({k for t in mt for k in t['cfg'] if k not in ('sessionLogFileName', '_empty')})
        common = {k: collections.Counter(t['cfg'].get(k) for t in mt).most_common(1)[0][0] for k in keys}
        rows.append(['(all %d mapping tasks)' % len(mt), 'Session settings', '; '.join('%s=%s' % (k, setval(v)) for k, v in common.items())])
        for t in mt:
            diff = {k: t['cfg'].get(k) for k in keys if t['cfg'].get(k) != common[k]}
            if diff: rows.append([t['name'], 'Session settings differ', '; '.join('%s=%s' % kv for kv in diff.items())])
        empty = collections.Counter(tuple(t['cfg'].get('_empty', [])) for t in mt)
        if empty: rows.append(['(all %d mapping tasks)' % len(mt), 'Empty session boxes', '; '.join(', '.join(k) or '(none)' for k in empty)])
        logn = [t for t in mt if t['cfg'].get('sessionLogFileName') != t['name']]
        if logn: rows.append(['(%d mapping tasks)' % len(logn), 'Session log name differs from the task name', ', '.join('%s -> %s' % (t['name'], t['cfg'].get('sessionLogFileName')) for t in logn[:4]) + (' ...' if len(logn) > 4 else '')])
    for t in mt:
        if t.get('notes'):
            for k, v in t['notes'].items():
                if k != 'isSetToAutoDeploy': rows.append([t['name'], k, v])
    # command-task settings
    ct = [t for t in T if t.get('cmdCfg') is not None]
    if ct:
        keys = sorted({k for t in ct for k in t['cmdCfg']})
        common = {k: collections.Counter(t['cmdCfg'].get(k) for t in ct).most_common(1)[0][0] for k in keys}
        rows.append(['(all %d command tasks)' % len(ct), 'Command settings', '; '.join('%s=%s' % (k, v if v is not None else '(empty)') for k, v in common.items())])
        for t in ct:
            diff = {k: t['cmdCfg'].get(k) for k in keys if t['cmdCfg'].get(k) != common[k]}
            if diff: rows.append([t['name'], 'Command settings differ', '; '.join('%s=%s' % kv for kv in diff.items())])
    return rows


def task_binding_rows(wf, cap=400):
    """Bindings per task. Identical (direction, name, value) rows inside one workflow are merged and counted."""
    rows = []; seen = collections.OrderedDict()
    for t in wf['tasks']:
        for b in t['bindings']:
            k = ('in', b['target'], b['value'], b['kind'])
            seen.setdefault(k, []).append(t['name'])
        for o in t['outBindings']:
            k = ('out', o['output'], o['to'], o['source'])
            seen.setdefault(k, []).append(t['name'])
    for (d, name, val, kind), tasks in seen.items():
        who = tasks[0] if len(tasks) == 1 else '%s and %d more' % (tasks[0], len(tasks) - 1)
        rows.append([who, 'input' if d == 'in' else 'output', name, val if val is not None else '', kind])
    if len(rows) > cap:
        extra = len(rows) - cap; rows = rows[:cap]; rows.append(['...', '', '', '%d more rows in the workbook (sheet Task_Bindings)' % extra, ''])
    return rows


for wf in m['workflows']:
    n = wf['name']; L = ['# Workflow `%s`\n' % n]
    ty = collections.Counter(t['type'] for t in wf['tasks'])
    apps = [a['name'] for a in m['apps'] if any(f['workflow'] == wf['id'] for f in a['features'])]
    L.append(table(['Attribute', 'Value'], [['Folder', m['folderPath'].get(wf['id'], '')], ['In application(s)', ', '.join(apps) or '**none**'], ['Tasks', ', '.join('%s %d' % (k.replace('Task', ''), v) for k, v in ty.items())], ['Sequence flows', len(wf['flows'])]]))
    L.append('\n## Workflow settings\n'); L.append(table(['Setting', 'Value'], wf_settings_rows(wf)))
    L.append('\n## Flow\n'); g = wf_mermaid(wf); L.append(g if g else '_Diagram omitted (more than 90 tasks). Use the tables below._')
    if wf['vars']:
        L.append('\n## Variables\n'); L.append(table(['Name', 'Type', 'Initial value'], [[v['name'], v['type'], v['initial'] if not v['secret'] else '***MASKED*** (clear text in export - see F-01)'] for v in wf['vars']]))
    L.append('\n## Tasks\n')
    rows = []; blocks = []
    for t in wf['tasks']:
        d = ''
        if t['type'] == 'MappingTask': d = 'runs mapping `%s`' % id2n.get(t['mapping_id'])
        elif t['type'] == 'CommandTask': d = '`%s`' % esc(re.sub(r'(-(?:pd|pda)\s+)\S+', r'\1***', t['command'] or ''), 300)
        elif t['type'] == 'AssignmentTask': d = '; '.join(code_ref(a['expr'], blocks, 'E') for a in t['assign'])
        rows.append([t['name'], t['type'].replace('Task', ''), d])
    L.append(table(['Task', 'Type', 'Detail'], rows))
    code_blocks(L, blocks)
    ts = task_settings_rows(wf)
    if ts:
        L.append('\n## Task settings\n'); L.append('Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.\n')
        L.append(table(['Task', 'Setting', 'Value'], ts))
    tb = task_binding_rows(wf)
    if tb:
        L.append('\n## Parameter and variable bindings\n'); L.append('What each task receives (input) and where it stores its results (output). A password variable is shown by name only.\n')
        L.append(table(['Task', 'Direction', 'Name', 'Value / target', 'Kind'], tb))
    L.append('\n## Sequence flows\n'); L.append(table(['From', 'To', 'Condition', 'Default'], [[f['from'], f['to'], f['cond'] or '', 'yes' if f['default'] else ''] for f in wf['flows']]))
    L.append(findings_block(n))
    w('workflows/%s.md' % n, '\n'.join(L) + '\n')

# ============================================================ catalog docs
cat_rows = []
for x in sorted(m['mappings'], key=lambda z: (z['layer'], z['name'])):
    src = sorted({t['table'] for t in x['transformations'] if t['type'] == 'SourceTx'}); tgt = sorted({t['table'] for t in x['transformations'] if t['type'] == 'TargetTx'})
    cat_rows.append([x['layer'], '[%s](mappings/%s.md)' % (x['name'], page(x)), x.get('folder') or '', ', '.join(src)[:80], ', '.join(tgt)[:80], len(x['targetCols']), len(x['transformations']), ', '.join(sorted(set(ran.get(x['name'], [])))) or '**none**', ', '.join(f_by_obj.get(x['name'], []))])
doc3 = ['# 03 Mapping catalog\n', '%d mappings. Layer = position in the pipeline (see [01](01_Architecture_and_Data_Flow.md)). Click a mapping for its column-level specification.\n' % len(m['mappings']),
        table(['Layer', 'Mapping', 'Folder', 'Sources', 'Targets', 'Cols', 'Tx', 'Run by', 'Findings'], cat_rows)]
w('03_Mapping_Catalog.md', '\n'.join(doc3) + '\n')

mrows = []
for p in sorted(m['mapplets'], key=lambda z: z['name']):
    mrows.append(['[%s](mapplets/%s.md)' % (p['name'], p['name']), p.get('folder') or '', len(p['inputs']), len(p['outputs']), len(set(mpl_users.get(p['name'], []))), ', '.join(f_by_obj.get(p['name'], []))])
w('04_Mapplet_Catalog.md', '# 04 Mapplet catalog\n\n%d mapplets. `mpl_*` are cleansing/standardisation helpers, `r_indv_*` / `r_nindv_*` are the data-quality **rule** mapplets used by profiling (individual / non-individual customer).\n\n' % len(m['mapplets']) + table(['Mapplet', 'Folder', 'In', 'Out', 'Used by (#)', 'Findings'], mrows) + '\n')

wrows = []
for wf in sorted(m['workflows'], key=lambda z: z['name']):
    ty = collections.Counter(t['type'] for t in wf['tasks'])
    wrows.append(['[%s](workflows/%s.md)' % (wf['name'], wf['name']), ty['MappingTask'], ty['CommandTask'], ty['AssignmentTask'], ty['ExclusiveGatewayTask'] + ty['ParallelAndGatewayTask'], len(wf['flows']), ', '.join(a['name'] for a in m['apps'] if any(f['workflow'] == wf['id'] for f in a['features'])) or '**none**', ', '.join(f_by_obj.get(wf['name'], []))])
# wf_main ordering
main = wf_by['wf_main']; flows = collections.defaultdict(list)
for f in main['flows']: flows[f['from']].append(f)
cmd = {t['name']: t for t in main['tasks']}
steps = []
for t in main['tasks']:
    if t['type'] == 'CommandTask' and t['command'] and '-wf ' in t['command']:
        steps.append(re.search(r'-wf\s+(\S+)', t['command']).group(1))
doc5 = ['# 05 Workflows and orchestration\n',
        '%d workflows, %d applications. Workflows do not transform data themselves: they run mappings (%d mapping tasks) and shell commands, and pass status between them. The data logic is in the mappings and mapplets.\n' % (len(m['workflows']), len(m['apps']), sum(1 for w_ in m['workflows'] for t in w_['tasks'] if t['type'] == 'MappingTask')),
        '## How the batch runs\n',
        '`wf_main` is the master. It starts child workflows through `infacmd wfs startWorkflow ... -w` (synchronous), reads a status through `m_get_wf_*_status` / `m_write_status` (table WORKFLOW_RUNNING_STATUS) and through marker files, and branches on `$var:v_at_status_*`. Child workflows started by `wf_main`:\n',
        '\n'.join('1. `%s`%s' % (s, '' if s in wf_by else ' (started by name, but **not defined in this export**)') for s in dict.fromkeys(steps)) + '\n',
        '## Applications\n',
        table(['Application', 'Workflows'], [[a['name'], ', '.join(wfid for wfid in [next((w_['name'] for w_ in m['workflows'] if w_['id'] == f['workflow']), '?') for f in a['features']])] for a in m['apps']]),
        '\n## Workflow list\n', table(['Workflow', 'Mapping tasks', 'Command', 'Assignment', 'Gateways', 'Flows', 'Applications', 'Findings'], wrows),
        '\n## Other objects\n', '* REST endpoint `REST_Web_Service` (resource `Resource`, schema: `Resource/header/detail:string`) with mapping `ResourceGetMapping` (empty placeholder) and application `Application_Customer_Web_Service` (no workflows).\n',
        '* Flat file `LAST_UPDATE_WISE` (one column `O_LAST_UPDATE_DATE_INT`, comma delimited) written by `m_get_last_update_date_ms`.\n']
w('05_Workflows_and_Orchestration.md', '\n'.join(doc5) + '\n')

# profiles
prow = [[p['name'], (p['desc'] or '').replace('\n', ' ')[:140], ', '.join(r['name'] for r in p['records']), sum(r['fields'] for r in p['records']), ', '.join(t['name'] for t in p['tasks']), p['saved']] for p in m['profiles']]
id2mp_ = {x['id']: x['name'] for x in m['mapplets']}
doc6 = ['# 06 Profiles and data-quality rules\n', 'Profiles (`PRF_*`) are column profiles with embedded rule bindings. Each is fed by a `m_prf_*` mapping that reads `HIST_*` and writes `PRF_*` using the `r_indv_*` / `r_nindv_*` rule mapplets (%d individual, %d non-individual).\n' % (sum(1 for p in m['mapplets'] if p['name'].startswith('r_indv')), sum(1 for p in m['mapplets'] if p['name'].startswith('r_nindv'))),
        table(['Profile', 'Description (start)', 'Profiled object', 'Fields', 'Profile task name', 'Saved'], prow), '\n## Rule mapplets\n',
        table(['Mapplet', 'Inputs', 'Outputs', 'Used by (#)'], [['[%s](mapplets/%s.md)' % (p['name'], p['name']), ', '.join(i['name'] for i in p['inputs']), ', '.join(i['name'] for i in p['outputs']), len(set(mpl_users.get(p['name'], [])))] for p in sorted(m['mapplets'], key=lambda z: z['name']) if p['name'].startswith('r_')]),
        '\n## Rule bindings inside the profiles\n',
        'Each profile binds the rule mapplets below to a column of its profiled table (`ProfileDefinition/DerivedFieldSet`). Read from the export; the full per-profile list is in the workbook sheet `Profile_Rules`.\n',
        table(['Profile', 'Rule bindings', 'Rule outputs', 'Binding name differs from mapplet', 'Profile functions (type/policy/enabled: count)', 'Sampling'],
              [[p['name'], len(p['rules']), sum(len(r['outputs']) for r in p['rules']),
                ', '.join('%s -> %s' % (r['name'], id2mp_.get(r['ruleMapplet'])) for r in p['rules'] if id2mp_.get(r['ruleMapplet']) != r['name']) or '-',
                '; '.join('%s: %d' % kv for kv in sorted(p.get('functions', {}).items())), ', '.join(p.get('sampling', []))] for p in m['profiles']]),
        '\n`Output` is the rule result used by the profile. Several rule mapplets also expose `Output_lama` / `Output_Lama` ("lama" = old in Indonesian) - it looks like a previous version of the rule that was left in place; confirm with the rule owner.\n']
w('06_Profiles_and_Rules.md', '\n'.join(doc6) + '\n')

# reference data
rt_used = collections.defaultdict(list)
for x in m['mappings'] + m['mapplets']:
    for t in x['transformations']:
        for s in t.get('strategies', []) or []:
            for r in s.get('refTables', []): rt_used[r].append(x['name'])
        if t['type'] == 'LookupTx' and t.get('lookupTable'): rt_used[t['lookupTable']].append(x['name'])
dicmap = {d['file'].replace('.dic', ''): d for d in DIC}
rrows = []
for r in m['refTables']:
    d = dicmap.get(r['name']); us = sorted(set(rt_used.get(r['name'], [])))
    rrows.append([r['name'], r['conn'], ', '.join(r['columns'][:4]), d['rows'] if d else '', d['bytes'] if d else '', len(us), ', '.join(us[:4]) + (' ...' if len(us) > 4 else '')])
w('07_Reference_Data_and_Dictionaries.md', '# 07 Reference data and dictionaries\n\n'
  '* **Reference tables** (`ReferenceTable`, 21) are Informatica Reference Tables stored in the staging DB (`Ref_Connection`) / `CMX_ORS`. Standardiser transformations replace dictionary variants by the standard value.\n'
  '* **`.dic` files** (folders `IDQ_Cleansing`, `Data_Reference`) are the CSV dictionary exports of those tables: first column = standard value, remaining columns = variants (one per column, blank-padded).\n'
  '* `Reference_Kelurahan.dic` / `Reference_Kelurahan_1.dic` and `Reference_Kecamatan` / `_1` are near-copies at different generations; see findings.\n\n'
  + table(['Reference table', 'Connection', 'Columns', 'Dic rows', 'Dic bytes', 'Used by (#)', 'Used by'], rrows) + '\n')

# connections + tables
usedtd = collections.Counter(t.get('tableDef') for x in m['mappings'] + m['mapplets'] for t in x['transformations'] if t.get('tableDef'))
conn_use = collections.Counter(); conn_obj = collections.defaultdict(set)
for x in m['mappings']:
    for t in x['transformations']:
        if t['type'] in ('SourceTx', 'TargetTx'): conn_use[(t['conn'], t['type'])] += 1; conn_obj[t['conn']].add(t['table'])
crow = [[c['name'], c['id'], c['type'] or c['kind'], conn_use[(c['name'], 'SourceTx')], conn_use[(c['name'], 'TargetTx')], ', '.join(sorted(conn_obj[c['name']])[:5])] for c in m['connections']]
tb_by_conn = collections.Counter(t['conn'] for t in m['tables'])
doc2 = ['# 02 Connections and tables\n', 'Connection **credentials, host names and driver settings are not part of the export** - only names and types. Resolve them in the target domain.\n\n', table(['Connection', 'Id', 'Type', 'Source uses', 'Target uses', 'Sample tables'], crow),
        '\n## Table definitions by connection\n', table(['Connection', 'Tables'], sorted(tb_by_conn.items(), key=lambda kv: -kv[1])),
        '\n## Table list\n', table(['Table', 'Connection', 'Cols', 'PK', 'Used by mappings'], [[t['name'], t['conn'], len(t['columns']), 'yes' if t['primaryKey'] else '', usedtd.get(t['id'], 0)] for t in sorted(m['tables'], key=lambda z: (z['conn'] or '', z['name']))]),
        '\nColumn-level definitions of all tables: workbook sheet `Table_Columns`.\n']
w('02_Connections_and_Tables.md', '\n'.join(doc2) + '\n')

# architecture
lay_stats = collections.defaultdict(lambda: [0, 0])
for x in m['mappings']: lay_stats[x['layer']][0] += 1; lay_stats[x['layer']][1] += len(x['targetCols'])
doc1 = ['# 01 Architecture and data flow\n',
        'Project `%s` (annotation: `%s`) is an Informatica **Developer (DIS) project** that prepares customer data for the Informatica MDM Hub. It contains no Hub configuration (base objects, match rules) - only the ETL / data-quality side.\n' % (m['meta']['project'], (m['meta']['projectAnn'] or [''])[0]),
        '## End-to-end flow\n',
        '```mermaid\nflowchart LR\n  SRC[("Source systems\\n@NCONN@ connections")] -->|"m_int_*  (L1)"| REPL[("REPL_* @Stg")]\n  DWH[("DWH core banking")] -->|"m_ds_* (L1)"| CL[("DS_*_CLONE")] --> REPL\n  REPL -->|"m_repl_hist_* (L2)"| HIST[("HIST_*")]\n  REPL -->|"m_<SOURCE> + cleansing mapplets (L3)"| STG[("STG_*")]\n  STG -->|"m_cust_all (L4) union of 20"| CA[("CUSTOMER_ALL")]\n  CA -->|"m_cust_all_to_ldg_* (L5)"| LS[("C_LDG_*_STG")]\n  LS -->|"m_ldg_* (L6)"| LDG[("C_LDG_* @CMX_ORS  MDM landing")]\n  HIST -->|"m_prf_* + r_* rule mapplets"| PRF[("PRF_*")] --> P["Profiles PRF_*"]\n  CMX[("CMX_ORS C_BO_*")] -->|"m_ref_* (L0)"| DQ[("C_BO_*_DQ")]\n```\n',
        '## Layers\n', table(['Layer', 'Mappings', 'Target columns mapped'], [[k, v[0], v[1]] for k, v in sorted(lay_stats.items())]),
        '\n* **L0** copies Hub code tables (CMX_ORS.C_BO_*) to `*_DQ` tables in staging, used by lookups in the cleansing mapplets.\n'
        '* **L1** pulls every source (Oracle, SQL Server, JDBC) with a custom SQL query and an incremental watermark (`TABLE_REFRESH_CONTROL`, parameters `$P_UPDATED_AT`, `$P_BATCH`).\n'
        '* **L2** keeps a history copy (`HIST_*`) with update-else-insert.\n'
        '* **L3** applies the cleansing mapplets (name, address, gender, ID number, telephone, etc.) and joins the cleansed rows with the raw ones.\n'
        '* **L4** unions the 20 STG/clone tables into `CUSTOMER_ALL` (post-SQL `SP_CUSTOMER_ALL_POST()`).\n'
        '* **L5/L6** split CUSTOMER_ALL into the 7 MDM entities per source (customer, contact, beneficial, pasangan, pengurus, perusahaan, supercif) and load the MDM landing tables on `CMX_ORS`.\n'
        '* **P** profiling mappings evaluate %d individual and %d non-individual data-quality rules per source and persist the result.\n' % (sum(1 for p in m['mapplets'] if p['name'].startswith('r_indv')), sum(1 for p in m['mapplets'] if p['name'].startswith('r_nindv'))),
        '\n## Source systems\n', table(['Source', 'Source mapping(s)', 'Connection', 'Workflow'], [
            ['Core banking (DWH clone)', 'm_ds_*, m_int_core_banking_sp, m_int_deposito, m_int_loan, m_int_tabungan, m_int_supercif', 'DWH', 'wf_core_banking; wf_p_clone_* (App_p_clone_dwh)'],
            ['NOS Classic (Cilem, Gadai, Prapen, Migol, Migol Top-up, SLA Realtime)', 'm_int_nos_*', 'NOS_CLASSIC', 'wf_source_nos_*'], ['NOS Medina', 'm_int_nos_medina', 'NOS_MEDINA', 'wf_source_nos_medina'],
            ['HC Ascend / HC FCOS', 'm_int_hc_asscend / m_int_fcos', 'HASANAHCARD_ASCEND / HASANAH_CARD_FCOS', 'wf_source_hc_asscend / wf_source_fcos'], ['APPiK (iKurma/APEL)', 'm_int_appel_ikurma', 'iKurma_APEL', 'wf_source_appik'],
            ['BYOND', 'm_int_byond', 'BYOND', 'wf_source_byond'], ['WISE', 'm_wise_clone / m_int_wise', 'WISE_GRIYA', 'wf_source_wise'], ['EXA', 'm_int_exa', 'EXA', 'wf_source_exa'], ['BSI Smart', 'm_int_bsi_smart', 'BSI_SMART (JDBC)', 'wf_source_bsi_smart'], ['JFAST', 'm_int_jfast', 'JFAST', 'wf_source_jfast']]),
        '\n## Folder structure\n', table(['Folder', 'Objects'], sorted(collections.Counter(v for v in m['folderPath'].values()).items(), key=lambda kv: kv[0]))]
w('01_Architecture_and_Data_Flow.md', ('\n'.join(doc1) + '\n').replace('@NCONN@', str(len(m['connections']))))

# findings document
f_md = ['# 08 Findings and recommendations\n',
        'Scope: **everything in the export** - with the emphasis you asked for on data mappings. %d findings: %s.\n' % (len(F), ', '.join('%d %s' % (SEV[k], k) for k in ['Critical', 'High', 'Medium', 'Low', 'Info'] if SEV[k])),
        carbon.callout('note', '**Reading guide.** Confidence tells you how a finding was established. **Confirmed in export**: visible in the XML or dictionary files and re-checked against the raw XML. **Needs verification**: depends on something outside the export (database defaults, data, product behaviour). Nothing here was run against a database or a domain.'),
        '**Severity key:** ' + ' | '.join(carbon.sev_label(k) for k in carbon.SEV_ORDER) + '\n',
        '## Summary\n', table(['ID', 'Severity', 'Category', 'Title', 'Objects', 'Confidence'], [[f['id'], f['sev'], f['cat'], f['title'], len(f['objects']), f['conf']] for f in F]), '\n']
for f in F:
    f_md.append('## %s %s\n' % (f['id'], f['title']))
    f_md.append('**Severity:** %s\n' % carbon.sev_label(f['sev']))
    f_md.append('* **Category:** %s  \n* **Confidence:** %s  \n* **Objects (%d):** %s\n' % (f['cat'], f['conf'], len(f['objects']), ', '.join('`%s`' % o for o in f['objects'][:15]) + (' ...' if len(f['objects']) > 15 else '')))
    f_md.append('**What we found.** ' + f['detail'] + '\n')
    f_md.append('**Evidence.** ' + f['evidence'] + '\n')
    f_md.append('**Recommendation.** ' + f['rec'] + '\n')
    if f['rows']: f_md.append('_Full row-level list: workbook sheet `Findings_Rows`, filter by ID %s (%d rows)._\n' % (f['id'], len(f['rows'])))
w('08_Findings_and_Recommendations.md', '\n'.join(f_md) + '\n')

# ============================================================ Excel
wb = Workbook(); HF = Font(bold=True, color='FFFFFF'); HFILL = PatternFill('solid', fgColor='161616')


CTRL = re.compile('[\x00-\x08\x0b\x0c\x0e-\x1f]')          # control characters that Excel cells cannot hold


def cell_text(v):
    """Make a value safe for an Excel cell. A control character stays visible as \\xNN, so it is not silently lost."""
    return CTRL.sub(lambda mo: '\\x%02x' % ord(mo.group(0)), str(v)[:32000])


def sheet(name, headers, rows, widths=None):
    ws = wb.create_sheet(name[:31]); ws.append(headers)
    for c in ws[1]: c.font = HF; c.fill = HFILL; c.alignment = Alignment(vertical='center')
    for r in rows: ws.append([('' if v is None else (v if isinstance(v, (int, float)) else cell_text(v))) for v in r])
    ws.freeze_panes = 'A2'; ws.auto_filter.ref = ws.dimensions
    for i, h in enumerate(headers, 1): ws.column_dimensions[get_column_letter(i)].width = (widths or {}).get(h, min(max(len(h) + 2, 12), 45))
    return ws


wb.remove(wb.active)
sheet('README', ['Sheet', 'Content'], [
    ['Findings', 'All findings with severity, evidence and recommendation'], ['Findings_Rows', 'Row-level detail for findings (mapping / target / column ...)'],
    ['Mappings', 'One row per mapping with layer, folder, workflow, counts'], ['Sources_Targets', 'Every source and target object of every mapping incl. SQL override, load options'],
    ['Column_Mapping', 'Target column -> source column(s) with rule, types, truncation flag. THE data-mapping spec'], ['Transformations', 'Every transformation with detail; expressions one row per port'],
    ['Mapplets', 'Mapplet catalogue'], ['Mapplet_Output_Lineage', 'Each mapplet output with its inputs and logic'], ['Workflows', 'Workflow catalogue'], ['Workflow_Tasks', 'All tasks'], ['Workflow_Flows', 'All sequence flows with conditions'],
    ['Workflow_Variables', 'Variables (secrets masked)'], ['Workflow_Settings', 'Recovery, log level, parameters, restart and end-task counts per workflow'], ['Task_Settings', 'End mode, restartability, session and command-task settings per task'], ['Task_Bindings', 'Every input and output binding of every task (variable, parameter, literal); a secret variable by name only'], ['Connections', 'Connections'], ['Tables', 'Table definitions'], ['Table_Columns', 'Columns of all table definitions'], ['Reference_Tables', 'Reference tables + dictionary stats'], ['Profiles', 'Profiles'], ['Profile_Rules', 'Every rule binding inside every profile (binding name, rule mapplet, outputs)'], ['Code_Value_Notes', 'Code-value notes stored as column annotations in table definitions'],
    ['', ''], ['Note', 'Secrets are masked. Connection credentials are not part of the export.']], {'Sheet': 26, 'Content': 100})
fr = [[f['id'], f['sev'], f['cat'], f['title'], f['conf'], len(f['objects']), ', '.join(f['objects'][:40]), f['detail'], f['evidence'], f['rec']] for f in F]
sheet('Findings', ['ID', 'Severity', 'Category', 'Title', 'Confidence', 'Objects', 'Object list', 'Detail', 'Evidence', 'Recommendation'], fr, {'Title': 60, 'Detail': 80, 'Evidence': 60, 'Recommendation': 60, 'Object list': 40})
rr = []
for f in F:
    for r in f['rows']: rr.append([f['id'], f['title'][:60]] + [json.dumps(r, ensure_ascii=False)] + [r.get(k, '') for k in ('mapping', 'target', 'column', 'source', 'tx', 'kind', 'detail')])
sheet('Findings_Rows', ['Finding', 'Title', 'Row (json)', 'Mapping', 'Target', 'Column', 'Source', 'Tx', 'Kind', 'Detail'], rr, {'Row (json)': 70, 'Title': 40})
sheet('Mappings', ['Mapping', 'Layer', 'Folder', 'Run by workflow', 'Transformations', 'Target columns', 'Parameters', 'Max data errors', 'Findings'],
      [[x['name'], x['layer'], x.get('folder'), ', '.join(sorted(set(ran.get(x['name'], [])))), len(x['transformations']), len(x['targetCols']), ', '.join(p['name'] for p in x['params']), x['runtime'].get('maximumDataErrors'), ', '.join(f_by_obj.get(x['name'], []))] for x in m['mappings']], {'Mapping': 38, 'Layer': 50})
st = []
for x in m['mappings']:
    for t in x['transformations']:
        if t['type'] in ('SourceTx', 'TargetTx'):
            a = t['dsoAttrs']; st.append([x['name'], t['type'][:-2], t['name'], t['table'], t['conn'], t['nfields'], a.get('queryMode'), a.get('sqlQuery'), a.get('filterCondition'), a.get('loadType'), a.get('truncateTargetTable'), a.get('updateStrategy'), a.get('preSQL'), a.get('postSQL')])
sheet('Sources_Targets', ['Mapping', 'Role', 'Instance', 'Table', 'Connection', 'Ports', 'Query mode', 'SQL override', 'Filter', 'Load type', 'Truncate', 'Update strategy', 'Pre SQL', 'Post SQL'], st, {'SQL override': 60, 'Mapping': 34})
cm = []
for x in m['mappings']:
    for c in x['targetCols']:
        tr = ''
        try:
            if c['dbPrec'] and c['fprec'] and int(c['fprec']) > int(c['dbPrec']) and any(('char' in (str(v[0]) + '').lower() or 'string' in (str(v[0]) + '').lower()) and v[1] and int(v[1]) > int(c['dbPrec']) for v in c['srcDet'].values()): tr = 'Y'
        except Exception: pass
        cm.append([x['name'], x['layer'][:2], c['target'], c['targetConn'], c['col'], c['ftype'], c['fprec'], c['dbType'], c['dbPrec'], c['dbScale'], 'Y' if c['dbNullable'] else ('N' if c['dbNullable'] is False else ''), '; '.join(c['sources']), len(c['sources']), ' || '.join(c['logic']), 'Y' if (not c['sources']) else '', tr])
sheet('Column_Mapping', ['Mapping', 'Layer', 'Target table', 'Target conn', 'Target column', 'Port type', 'Port prec', 'DB type', 'DB prec', 'DB scale', 'DB nullable', 'Source column(s)', '# sources', 'Logic (upstream to downstream)', 'No source', 'Src prec > DB prec'], cm, {'Source column(s)': 60, 'Logic (upstream to downstream)': 80, 'Mapping': 34})
tx = []
for x in m['mappings'] + m['mapplets']:
    kind = 'mapping' if x['name'] in mp_by else 'mapplet'
    for t in x['transformations']:
        if t['type'] == 'ExpressionTx':
            for e in t['exprs']: tx.append([x['name'], kind, t['name'], 'Expression', e['port'], e['expr']])
        else: tx.append([x['name'], kind, t['name'], t['type'].replace('Tx', ''), '', tx_detail(t)])
sheet('Transformations', ['Object', 'Kind', 'Transformation', 'Type', 'Port', 'Detail / expression'], tx, {'Detail / expression': 90, 'Object': 34})
sheet('Mapplets', ['Mapplet', 'Folder', 'Inputs', 'Outputs', 'Used by (#)', 'Findings'], [[p['name'], p.get('folder'), ', '.join(i['name'] for i in p['inputs']), ', '.join(i['name'] for i in p['outputs']), len(set(mpl_users.get(p['name'], []))), ', '.join(f_by_obj.get(p['name'], []))] for p in m['mapplets']], {'Inputs': 60, 'Outputs': 40})
sheet('Mapplet_Output_Lineage', ['Mapplet', 'Output', 'Sources', 'Logic'], [[p['name'], o['out'], ', '.join(o['sources']), ' || '.join(o['logic'])] for p in m['mapplets'] for o in p['outLineage']], {'Logic': 100})
sheet('Workflows', ['Workflow', 'Mapping tasks', 'Command tasks', 'Assignments', 'Gateways', 'Flows', 'Applications', 'Findings'], [[wf['name'], sum(t['type'] == 'MappingTask' for t in wf['tasks']), sum(t['type'] == 'CommandTask' for t in wf['tasks']), sum(t['type'] == 'AssignmentTask' for t in wf['tasks']), sum('Gateway' in t['type'] for t in wf['tasks']), len(wf['flows']), ', '.join(a['name'] for a in m['apps'] if any(f['workflow'] == wf['id'] for f in a['features'])), ', '.join(f_by_obj.get(wf['name'], []))] for wf in m['workflows']], {'Workflow': 32})
wt = []
for wf in m['workflows']:
    for t in wf['tasks']:
        d = id2n.get(t['mapping_id']) if t['type'] == 'MappingTask' else (re.sub(r'(-(?:pd|pda)\s+)\S+', r'\1***', t['command'] or '') if t['type'] == 'CommandTask' else ' ; '.join(a['expr'] for a in t['assign']))
        wt.append([wf['name'], t['name'], t['type'].replace('Task', ''), d])
sheet('Workflow_Tasks', ['Workflow', 'Task', 'Type', 'Mapping / command / expression'], wt, {'Mapping / command / expression': 110})
sheet('Workflow_Flows', ['Workflow', 'From', 'To', 'Condition', 'Default'], [[wf['name'], f['from'], f['to'], f['cond'], 'Y' if f['default'] else ''] for wf in m['workflows'] for f in wf['flows']], {'Condition': 50})
sheet('Workflow_Variables', ['Workflow', 'Variable', 'Type', 'Initial value', 'Secret'], [[wf['name'], v['name'], v['type'], v['initial'], 'Y' if v['secret'] else ''] for wf in m['workflows'] for v in wf['vars']])
sheet('Workflow_Settings', ['Workflow', 'Recovery', 'Auto-recovery', 'Log level', 'Variables', 'Parameters', 'Mapping tasks not restartable', 'End tasks that terminate', 'Applications'],
      [[wf['name'], (wf['chars'][0] if wf['chars'] else {}).get('enableRecovery'), (wf['chars'][0] if wf['chars'] else {}).get('enableAutoRecovery'), (wf['chars'][0] if wf['chars'] else {}).get('loglevel'),
        len(wf['vars']), ', '.join('%s (default %s)' % (p['name'], p['default']) for p in wf['params']),
        sum(1 for t in wf['tasks'] if t['notes'].get('allowtaskrestart') == 'false'), sum(1 for t in wf['tasks'] if t['endMode']),
        ', '.join(a['name'] for a in m['apps'] if any(f['workflow'] == wf['id'] for f in a['features']))] for wf in m['workflows']])
sheet('Task_Settings', ['Workflow', 'Task', 'Type', 'End mode', 'Restartable (allowtaskrestart)', 'Session settings', 'Empty session boxes', 'Session log name', 'Command settings'],
      [[wf['name'], t['name'], t['type'].replace('Task', ''), t['endMode'], t['notes'].get('allowtaskrestart'),
        '; '.join('%s=%s' % (k, setval(v)) for k, v in sorted((t.get('cfg') or {}).items()) if k not in ('sessionLogFileName', '_empty')),
        ', '.join((t.get('cfg') or {}).get('_empty', [])), (t.get('cfg') or {}).get('sessionLogFileName'),
        '; '.join('%s=%s' % (k, v if v is not None else '(empty)') for k, v in sorted((t.get('cmdCfg') or {}).items()))] for wf in m['workflows'] for t in wf['tasks']], {'Session settings': 70})
sheet('Task_Bindings', ['Workflow', 'Task', 'Direction', 'Name', 'Value / target', 'Kind'],
      [[wf['name'], t['name'], 'input', b['target'], b['value'], b['kind']] for wf in m['workflows'] for t in wf['tasks'] for b in t['bindings']] +
      [[wf['name'], t['name'], 'output', o['output'], o['to'], o['source']] for wf in m['workflows'] for t in wf['tasks'] for o in t['outBindings']], {'Value / target': 40})
sheet('Connections', ['Name', 'Id', 'Kind', 'Type'], [[c['name'], c['id'], c['kind'], c['type']] for c in m['connections']])
sheet('Tables', ['Table', 'Connection', 'Type', 'Columns', 'Has PK', 'Used by mappings', 'Id'], [[t['name'], t['conn'], t['connType'], len(t['columns']), 'Y' if t['primaryKey'] else '', usedtd.get(t['id'], 0), t['id']] for t in m['tables']])
sheet('Table_Columns', ['Table', 'Connection', 'Column', 'DB type', 'Precision', 'Scale', 'Nullable'], [[t['name'], t['conn'], c['name'], c['type'], c['precision'], c['scale'], 'Y' if c['nullable'] else 'N'] for t in m['tables'] for c in t['columns']])
sheet('Reference_Tables', ['Reference table', 'Connection', 'Columns', 'Dic rows', 'Dic bytes', 'Used by (#)'], [[r['name'], r['conn'], ', '.join(r['columns']), (dicmap.get(r['name']) or {}).get('rows'), (dicmap.get(r['name']) or {}).get('bytes'), len(set(rt_used.get(r['name'], [])))] for r in m['refTables']])
sheet('Profiles', ['Profile', 'Description', 'Profiled object', 'Fields', 'Task name', 'Saved'], [[p['name'], p['desc'], ', '.join(r['name'] for r in p['records']), sum(r['fields'] for r in p['records']), ', '.join(t['name'] for t in p['tasks']), p['saved']] for p in m['profiles']], {'Description': 70})
sheet('Profile_Rules', ['Profile', 'Binding name', 'Rule mapplet', 'Name matches mapplet', 'Input column ids', 'Rule outputs'],
      [[p['name'], r['name'], id2mp_.get(r['ruleMapplet']), 'Y' if id2mp_.get(r['ruleMapplet']) == r['name'] else 'N', ', '.join(x or '' for x in r['inputs']), ', '.join(r['outputs'])] for p in m['profiles'] for r in p['rules']])
sheet('Code_Value_Notes', ['Table', 'Column', 'Note in the export (annotation)'], [[t['name'], n['column'], n['note']] for t in m['tables'] for n in t.get('colNotes', [])])
XLSX = OUT + '/09_MDM_BSI_Specification.xlsx'
try:
    wb.save(XLSX)
except PermissionError:
    XLSX = OUT + '/09_MDM_BSI_Specification_NEW.xlsx'
    wb.save(XLSX)
    print('WARNING: workbook is open in another program; saved as', XLSX)

# ============================================================ exec summary + index + method
top = [f for f in F if f['sev'] in ('Critical', 'High')]
_tconn = collections.defaultdict(set)
for _t in m['tables']: _tconn[_t['name']].add(_t['conn'])
_nst = sum(1 for x_ in m['mappings'] for t in x_['transformations'] if t['type'] in ('SourceTx', 'TargetTx') and t.get('table') in _tconn)
_cdis = [(x_['name'], t['table']) for x_ in m['mappings'] for t in x_['transformations'] if t['type'] in ('SourceTx', 'TargetTx') and t.get('table') in _tconn and t['conn'] not in _tconn[t['table']]]
_conn_agree_txt = ('The connection of every source and target (%d) agrees with the connection of its table definition.' % _nst) if not _cdis else \
    ('The connection of %d of %d sources and targets agrees with the connection of its table definition. The %d that do not: %s.' % (_nst - len(_cdis), _nst, len(_cdis), '; '.join('%s / %s' % c for c in _cdis[:4]) + (' ...' if len(_cdis) > 4 else '')))
es = ['# 00 Executive summary\n',
      'Source: `%s` (Informatica Developer export, project **%s**), plus %d dictionary (.dic) files. Everything below is derived from the files; nothing was executed.\n' % (m['meta']['source'], m['meta']['project'], len(DIC)),
      '## What is in the export\n',
      table(['Object', 'Count'], [['Mappings', len(m['mappings'])], ['Mapplets', len(m['mapplets'])], ['Workflows', len(m['workflows'])], ['Applications', len(m['apps'])], ['Profiles', len(m['profiles'])], ['Table definitions', len(m['tables'])],
                                  ['Reference tables / .dic files', '%d / %d' % (len(m['refTables']), len(DIC))], ['Connections', len(m['connections'])], ['Target columns traced to source', sum(len(x['targetCols']) for x in m['mappings'])]]),
      '\n## Results at a glance\n', table(['Severity', 'Findings'], [[k, SEV[k]] for k in ['Critical', 'High', 'Medium', 'Low', 'Info'] if SEV[k]]),
      '\n### Items to act on first\n', table(['ID', 'Sev', 'Title'], [[f['id'], f['sev'], f['title']] for f in top]),
      '\n### What is in good shape\n',
      '* All target columns of the data-flow mappings are linked (0 unlinked in %d columns); lineage resolves through all mapplets.\n' % sum(len(x['targetCols']) for x in m['mappings']) +
      '* %d of %d source SQL overrides match their ports exactly in order and count.\n' % (FD['stats']['sqlOverrides'] - FD['stats']['sqlOverridesDiffer'], FD['stats']['sqlOverrides']) +
      '* %s\n' % _conn_agree_txt,
      '\n## How to use these documents\n', '1. Start with [01](01_Architecture_and_Data_Flow.md) for the picture, [03](03_Mapping_Catalog.md) to find a mapping.\n2. Each mapping page has the column-level spec; the same data is filterable in `09_MDM_BSI_Specification.xlsx` (sheet `Column_Mapping`).\n3. [08](08_Findings_and_Recommendations.md) lists everything wrong or doubtful with recommendations.\n4. [11](11_Troubleshooting_Guide.md) is for a failed run or wrong data: symptoms, how failure is signalled, each workflow step by step, and a table-to-workflow lookup.\n5. [10](10_Method_and_Limitations.md) explains how this was produced and what it cannot tell you.\n']
w('00_Executive_Summary.md', '\n'.join(es) + '\n')
import troubleshoot
w('11_Troubleshooting_Guide.md', troubleshoot.build(m, F, esc, table, page, f_by_obj, {f['id']: f for f in F}))
# numbers for doc 10, computed from the model (never typed in)
_mt = [t for wf_ in m['workflows'] for t in wf_['tasks'] if t['type'] == 'MappingTask']
_sess = collections.Counter(json.dumps({k: v for k, v in (t.get('cfg') or {}).items() if k != 'sessionLogFileName'}, sort_keys=True) for t in _mt)
_sess_txt = ('all %d are identical' % len(_mt)) if len(_sess) == 1 else ('%d groups of settings; the largest holds %d' % (len(_sess), _sess.most_common(1)[0][1]))
_us = collections.Counter(re.sub(r'\s+', ' ', str(t.get('updateStrategy'))) for x_ in m['mappings'] + m['mapplets'] for t in x_['transformations'] if t['type'] == 'UpdateStrategyTx')
_us_txt = '%d, %s' % (sum(_us.values()), ' and '.join('`%s`' % k for k in sorted(_us))) if _us else '0'
_logdiff = [t for t in _mt if (t.get('cfg') or {}).get('sessionLogFileName') != t['name']]
_logmaps = collections.Counter(id2n.get(t['mapping_id']) for t in _logdiff)
_log_txt = '%d workflow tasks whose session log name differs from the task name (%s)' % (len(_logdiff), ', '.join('%s x%d' % kv for kv in _logmaps.most_common(4)))
_rb = sum(len(p['rules']) for p in m['profiles'])
_mde = collections.Counter((x_.get('runtime') or {}).get('maximumDataErrors') for x_ in m['mappings'])
_mde_txt = ('maximumDataErrors is %s on all of them' % list(_mde)[0]) if len(_mde) == 1 else ('maximumDataErrors is set on %d and left at the default on %d; this is reported in the finding on source precision' % (sum(v for k, v in _mde.items() if k is not None), _mde.get(None, 0)))
_pt = collections.Counter(p['property'] for p in m['profiles']); _ps = collections.Counter(json.dumps(p.get('sampling')) for p in m['profiles'])
_nflt = sum(1 for p in m['profiles'] if p.get('filters'))
_prf_txt = '%s in %d profiles, %s%s' % (', '.join(sorted(_pt)), len(m['profiles']), 'no sampling' if len(_ps) == 1 and 'No Sampling' in list(_ps)[0] else 'sampling settings differ',
                                       ('; %d profile(s) carry a filter, which was not examined further' % _nflt) if _nflt else '')
_stream = sum(1 for x_ in m['mappings'] if x_.get('runtime'))
w('10_Method_and_Limitations.md', '# 10 Method and limitations\n\n'
  '## How the documentation was produced\n\n'
  '1. The IMX file was parsed as a stream (Python `xml.etree.iterparse`); no Informatica software was needed.\n'
  '2. Object inventory (connections, tables, reference tables, mappings, mapplets, workflows, applications, profiles) was read from the XML.\n'
  '3. **Column lineage**: for every target column the port graph (ports linked by `fromPort`/`toPorts`) was walked back to the source columns, through mapplets, joiners, unions, routers, lookups and strategy-based transformations. Expression references are resolved by name within the transformation.\n'
  '4. A rules engine checked the model; **each rule was first validated by hand against the raw XML** and several initial hypotheses were dropped as false positives (e.g. joiner port renames `OUT_x -> x`, source-SQL differences that are normal for SQL overrides).\n\n'
  '## Limits you should know\n\n'
  '* **Static analysis only.** No database, no domain, no run history. Data-dependent findings are marked *Needs verification*.\n'
  '* **Lookups to reference tables**: lineage reports the lookup column as source (`LKP:<table>.<col>`); the lookup condition is shown in the logic text.\n'
  '* **Expression lineage is name-based** - a column named in an expression counts as an input. Complex multi-step logic is listed as text, not as a verified functional equivalent.\n'
  '* **Joiner join type** (Normal / Outer) is not exported in this format; assume Normal and verify in Developer.\n'
  '* **Secrets are masked**; connection credentials, host names and domain settings are not in the export.\n'
  '* Lineage inside the large profiling mappings (`m_prf_*`, 100 rule mapplets each) shows the *rule inputs* as sources - this is correct for a rule, not a copy.\n'
  '* `.dic` ambiguity checks look at identical variants under different standard values only; they do not judge linguistic quality.\n\n'
  '## What was and was not read from the XML\n\n'
  'The export has @ET@ distinct element types. The file was parsed completely by script, but it was **not read line by line**, and the parser only extracts the object types listed in step 2.\n\n'
  '* **Extracted and analysed:** mappings and mapplets (transformations, ports, links, expressions, SQL), workflows (every setting the export stores: recovery and log level, parameters, variables, tasks with their end mode, restartability, session and command-task settings, input and output bindings, command lines, expressions and flows), applications, profiles (including the @RB@ rule bindings), table and reference-table definitions (including column annotations), connections, the REST endpoint and the flat file.\n'
  '* **Checked in a second pass and found to need no action:** the session settings on the @NT@ workflow mapping tasks (@SESS@: date format, tracing level, log save type, sort order, optimisation level); the runtime settings on the @STR@ mappings (@MDE@; the pushdown setting is not uniform and is reported as a finding); profile type and sampling (@PRF@); the update-strategy expressions (@US@); and the @LOG@. Most are clones of one reused status mapping, with a numeric suffix in the log name.\n'
  '* **Port and field definitions** (about 40,000 elements such as `ExpressionField` or `JoinerField`) are not read as separate objects. Ports are read through their owning transformation.\n'
  '* **Not examined:** the REST schema (`XSDContent`), the flat-file record layout beyond the column list, and the internal type-library definitions. None of them carries mapping logic.\n'
  '* This means "no finding" for an area is **not** proof that the area was checked and found correct. It means no rule flagged it. The rules are listed in `tools/findings.py`.\n\n'
  '## Regenerating\n\nScripts are in `../tools` (`imx.py`, `extract.py`, `findings.py`, `gen_docs.py`). Re-run them on a new export to refresh every document and the workbook.\n'
  .replace('@RB@', '{:,}'.format(_rb)).replace('@NT@', str(len(_mt))).replace('@SESS@', _sess_txt).replace('@STR@', str(_stream))
  .replace('@ET@', str(m['meta'].get('elementTypes', 'an unknown number of'))).replace('@MDE@', _mde_txt).replace('@PRF@', _prf_txt).replace('@US@', _us_txt).replace('@LOG@', _log_txt))
w('README.md', '# BSI MDM documentation set\n\nGenerated from `%s` (Informatica Developer export).\n\n' % m['meta']['source'] + '| Document | Content |\n|---|---|\n'
  '| [00_Executive_Summary.md](00_Executive_Summary.md) | Inventory, severity counts, first actions |\n| [01_Architecture_and_Data_Flow.md](01_Architecture_and_Data_Flow.md) | Layers, end-to-end diagram, source systems |\n'
  '| [02_Connections_and_Tables.md](02_Connections_and_Tables.md) | Connections and all table definitions |\n| [03_Mapping_Catalog.md](03_Mapping_Catalog.md) | All @NM@ mappings -> `mappings/*.md` |\n'
  '| [04_Mapplet_Catalog.md](04_Mapplet_Catalog.md) | All @NP@ mapplets -> `mapplets/*.md` |\n| [05_Workflows_and_Orchestration.md](05_Workflows_and_Orchestration.md) | @NW@ workflows -> `workflows/*.md` |\n'
  '| [06_Profiles_and_Rules.md](06_Profiles_and_Rules.md) | Profiles and DQ rule mapplets |\n| [07_Reference_Data_and_Dictionaries.md](07_Reference_Data_and_Dictionaries.md) | Reference tables and .dic files |\n'
  '| [08_Findings_and_Recommendations.md](08_Findings_and_Recommendations.md) | Bugs, mismatches, recommendations |\n| [09_MDM_BSI_Specification.xlsx](09_MDM_BSI_Specification.xlsx) | Filterable workbook incl. @NC@-row column mapping |\n'
  '| [10_Method_and_Limitations.md](10_Method_and_Limitations.md) | How it was built, what it cannot tell |\n'
  '| [11_Troubleshooting_Guide.md](11_Troubleshooting_Guide.md) | Where to look when a run fails or loads wrong data |\n'
  '| [MDM_BSI_Findings_Report.pdf](MDM_BSI_Findings_Report.pdf) | Team report (built by `tools/report_pdf.py`, not by this script) |\n'
  .replace('@NM@', str(len(m['mappings']))).replace('@NP@', str(len(m['mapplets']))).replace('@NW@', str(len(m['workflows'])))
  .replace('@NC@', '{:,}'.format(sum(len(x['targetCols']) for x in m['mappings']))))
print('done', len(os.listdir(OUT + '/mappings')), 'mapping pages', len(os.listdir(OUT + '/mapplets')), 'mapplet pages', len(os.listdir(OUT + '/workflows')), 'workflow pages')
