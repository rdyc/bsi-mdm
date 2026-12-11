"""findings.json + model.json -> team report (HTML), then headless Edge prints it to PDF.
usage: python report_pdf.py tmp/model.json tmp/findings.json <export .xml> <output .pdf>
"""
import json, sys, os, hashlib, html, collections, subprocess, datetime, re
import carbon

MODEL, FIND, SRC, OUTPDF = sys.argv[1:5]
m = json.load(open(MODEL, encoding='utf-8'))
FD = json.load(open(FIND, encoding='utf-8'))
F = FD['findings']; DIC = FD['dic']
E = lambda s: html.escape(str(s if s is not None else ''))
SEV = ['Critical', 'High', 'Medium', 'Low', 'Info']
CNT = collections.Counter(f['sev'] for f in F)
def fid(*kw):
    """Finding id whose title contains all keywords (case-insensitive).
    Returns None when this export has no such finding (a different export may not). Several matches is an error."""
    hit = [f['id'] for f in F if all(k.lower() in f['title'].lower() for k in kw)]
    if len(hit) > 1:
        sys.exit('fid%r matched several findings: %r' % (kw, hit))
    return hit[0] if hit else None


def ids(*groups):
    """Comma-joined ids of the keyword groups that exist in this export. Each group is a keyword or a tuple of keywords."""
    out = [fid(*g) if isinstance(g, tuple) else fid(g) for g in groups]
    return ', '.join(x for x in out if x)


COL = carbon.SEV_COLOR

h = hashlib.sha256()
nlines = 0
with open(SRC, 'rb') as fh:
    for chunk in iter(lambda: fh.read(1 << 20), b''):
        h.update(chunk); nlines += chunk.count(b'\n')
size = os.path.getsize(SRC)
SRC_NAME = os.path.basename(SRC)
dic_files = [d for d in DIC]
today = datetime.date.today().strftime('%d %B %Y')
env_vars = {v['name']: v['initial'] for w in m['workflows'] if w['name'] == 'wf_main' for v in w['vars']}
_envw = {}
for _w in m['workflows']:
    for _v in _w['vars']:
        if _v['name'] in ('v_service_name', 'v_domain_name', 'v_mrs_name') and _v['initial']:
            _envw.setdefault(_v['initial'], set()).add(_w['name'])
_ann = m['meta'].get('projectAnn') or []
ENV_TEXT = ('Workflow variables name %s. The project annotation says %s. See finding %s.'
            % ('; '.join('<code>%s</code> in %d workflow(s)' % (E(k), len(v)) for k, v in sorted(_envw.items(), key=lambda kv: -len(kv[1]))[:6]) or 'no environment',
               E(', '.join(_ann)) or 'nothing', fid('Environment markers') or 'n/a in this export'))
saved = sorted({x for p in m['profiles'] for x in [p['saved']] if x})
n_cols = sum(len(x['targetCols']) for x in m['mappings'])


def chip(s): return '<span class="chip" style="background:%s;color:%s">%s</span>' % (carbon.SEV_COLOR[s], carbon.SEV_TEXT[s], s)


def kv(rows):
    return '<table class="kv">' + ''.join('<tr><th>%s</th><td>%s</td></tr>' % (E(a), b) for a, b in rows) + '</table>'


css = carbon.pdf_css('BSI MDM configuration review  |  v%s  |  %s' % (carbon.DOC_VERSION, carbon.CLASSIFICATION))

P = []
P.append('<html><head><meta charset="utf-8"><title>BSI MDM - Configuration Review</title><style>%s</style></head><body>' % css)

# ---------------- cover
P.append('<div class="cover"><h1>BSI MDM &ndash; Configuration Review</h1><div class="sub">Findings and recommendations from the exported Informatica Developer project</div>')
P.append(kv([('Document', 'MDM_BSI-RPT-01'), ('Version', carbon.DOC_VERSION), ('Classification', carbon.CLASSIFICATION), ('Report date', today), ('Subject', 'Project <b>%s</b> (%s) and %d dictionary files' % (E(m['meta']['project']), E(SRC_NAME), len(DIC))),
             ('Review type', 'Static analysis of the exported configuration. Nothing was executed against a database or an Informatica domain.'),
             ('Audience', 'MDM / ETL / data-quality developers and the team leads who decide on the open questions in section 7'),
             ('Companion material', 'Full documentation set in the folder <code>%s</code> (%d mapping pages, %d mapplets, %d workflows) and the filterable workbook <code>09_MDM_BSI_Specification.xlsx</code>. For a failed run use <code>11_Troubleshooting_Guide.md</code>' % (E(os.path.basename(os.path.dirname(os.path.abspath(OUTPDF)))), len(m['mappings']), len(m['mapplets']), len(m['workflows'])))]))
P.append('<h2>Result in one glance</h2>')
mx = max(CNT.values())
P.append('<table><tr><th style="width:15%">Severity</th><th style="width:8%">Findings</th><th>&nbsp;</th></tr>' + ''.join(
    '<tr><td>%s</td><td>%d</td><td><span class="bar" style="width:%dpx;background:%s"></span></td></tr>' % (chip(s), CNT[s], 12 + int(280 * CNT[s] / mx), COL[s]) for s in SEV if CNT[s]) +
    '<tr><td><b>Total</b></td><td><b>%d</b></td><td></td></tr></table>' % len(F))
top = [f for f in F if f['sev'] in ('Critical', 'High')]
P.append('<p><b>Act on first:</b></p><table><tr><th>ID</th><th>Severity</th><th>Finding</th></tr>' + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (f['id'], chip(f['sev']), E(f['title'])) for f in top) + '</table></div>')

# ---------------- 1 source
P.append('<h2 class="pb">1. Where the information came from</h2>')
P.append('<p>All statements in this report come from the files below. Anything not in these files (database contents, run history, credentials, the live domain) is <b>not</b> covered.</p>')
P.append('<h3>1.1 Primary source: Informatica export</h3>')
P.append(kv([
    ('File', '<code>%s</code>' % E(SRC_NAME)), ('Size', '{:,} bytes ({:.1f} MiB), {:,} lines'.format(size, size / 1048576, nlines)),
    ('SHA-256', '<code>%s</code>' % h.hexdigest()),
    ('Format', 'Informatica IMX export, serialization spec version 14.0 (Informatica Developer / Data Integration Service project export)'),
    ('Project', '<code>%s</code>; internal annotation <code>projectName = %s</code>' % (E(m['meta']['project']), E((m['meta']['projectAnn'] or ['?'])[0]))),
    ('Latest activity visible in file', 'Profile save timestamps range %s to %s. The export date itself is not stored in the file.' % (E(saved[0].split(':')[0]) if saved else '?', E(saved[-1].split(':')[0]) if saved else '?')),
    ('Environment', ENV_TEXT),
    ('Who exported it / from which host', 'Not recorded in the file. Please add this to the report if you know it.'),
]))
P.append('<p><b>What the file contains</b></p>')
P.append('<table><tr><th>Object</th><th>Count</th><th>Object</th><th>Count</th></tr>' + ''.join(
    '<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in [
        ('Mappings', len(m['mappings']), 'Table definitions', len(m['tables'])),
        ('Mapplets', len(m['mapplets']), 'Reference tables', len(m['refTables'])),
        ('Workflows', len(m['workflows']), 'Connections', len(m['connections'])),
        ('Applications', len(m['apps']), 'Profiles', len(m['profiles'])),
        ('Target columns traced to source', '{:,}'.format(n_cols), 'REST endpoint / flat file', '%d / %d' % (len(m['rest']), len(m['flat'])))]) + '</table>')
P.append('<h3>1.2 Supporting source: dictionary files</h3>')
by_dir = collections.Counter(d.get('dir', '?') for d in DIC); empty = sorted(d['file'] for d in DIC if d['bytes'] == 0)
P.append('<p>%d <code>.dic</code> files (CSV dictionary exports of the reference tables): %s. %d are empty (0 bytes). Used for the dictionary checks (%s).</p>' % (len(DIC), ', '.join('%d in <code>%s/</code>' % (n, E(k)) for k, n in sorted(by_dir.items())), len(empty), ids('Reference_Gelar_Belakang', 'Empty dictionary', 'Reference tables defined') or 'no related finding in this export'))
P.append('<table><tr><th>File</th><th>Rows</th><th>Bytes</th><th>File</th><th>Rows</th><th>Bytes</th></tr>')
ds = sorted(dic_files, key=lambda d: d['file']); half = (len(ds) + 1) // 2
for i in range(half):
    a = ds[i]; b = ds[i + half] if i + half < len(ds) else None
    P.append('<tr><td>%s</td><td>%d</td><td>{:,}</td>'.format(a['bytes']) % (E(a['file']), a['rows']) + ('<td>%s</td><td>%d</td><td>{:,}</td></tr>'.format(b['bytes']) % (E(b['file']), b['rows']) if b else '<td></td><td></td><td></td></tr>'))
P.append('</table>')
P.append('<h3>1.3 What is NOT in the sources</h3><ul>'
         '<li>Connection credentials, host names and driver settings (only connection names and types are exported).</li>'
         '<li>The MDM Hub configuration (base objects, match &amp; merge rules, trust, hierarchy). This is the ETL / data-quality side only.</li>'
         '<li>Database contents, DDL defaults, triggers, sequences and indexes. Findings that depend on them are marked <i>Needs verification</i>.</li>'
         '<li>Run logs, schedules, and the join type of Joiner transformations (not present in this export format).</li></ul>')

# ---------------- 2 method
P.append('<h2>2. How the review was done</h2><ol>'
         '<li>The %d MB XML was read as a stream with a script (no Informatica software needed) and converted to a model of connections, tables, mappings, mapplets, workflows and profiles.</li>'
         '<li><b>Column lineage:</b> for each of the %s target columns the link graph was followed back to its source columns, through mapplets, joiners, unions, routers, lookups and standardisers.</li>'
         '<li>A rules engine checked the model. <b>Every rule was first validated by hand against the raw XML</b>; several early suspicions were discarded as false positives (for example joiner port renames, and column differences that are normal for SQL-override sources).</li>'
         '<li>Final claims were spot-checked against the raw XML independently of the analysis code.</li></ol>'
         '<div class="note"><b>Confidence labels.</b> <i>Confirmed in export</i> = visible in the files. <i>Needs verification</i> = depends on something outside the files (database defaults, data, product behaviour). Treat the latter as questions for the owning team, not as proven defects.</div>' % (round(size / 1048576), '{:,}'.format(n_cols)))

# ---------------- 3 summary table
P.append('<h2>3. Findings overview</h2><table><tr><th>ID</th><th>Severity</th><th>Category</th><th>Finding</th><th>Objects</th><th>Confidence</th></tr>' +
         ''.join('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%d</td><td>%s</td></tr>' % (f['id'], chip(f['sev']), E(f['cat']), E(f['title']), len(f['objects']), E(f['conf'].split(' (')[0])) for f in F) + '</table>')
cc = collections.Counter(f['cat'] for f in F)
P.append('<p class="small">By category: ' + ', '.join('%s %d' % kv_ for kv_ in sorted(cc.items(), key=lambda x: -x[1])) + '.</p>')

# ---------------- 4 data mapping focus
dm = [f for f in F if f['cat'] == 'Data Mapping']
P.append('<h2 class="pb">4. Data mapping issues (focus area)</h2><p>%d of the %d findings concern data mappings. In short:</p><ul>' % (len(dm), len(F)))
for f in dm:
    P.append('<li><b>%s</b> %s &ndash; %s</li>' % (f['id'], chip(f['sev']), E(f['title'])))
P.append('</ul><p class="small">Detail for each is in section 6. Row-level lists (mapping / target / column) are in the workbook, sheet <code>Findings_Rows</code>.</p>')

# ---------------- 5 order of work
P.append('<h2>5. Suggested order of work</h2><table><tr><th>#</th><th>Action</th><th>Findings</th><th>Owner</th><th>Due</th></tr>')
plan = [('Rotate the exposed password; move batch execution to a least-privilege service account; stop storing the password in workflow variables', ids('Plaintext password', 'Administrator')),
        ('Fix the swapped UPDATE_TIME / PROCESSED_DATE columns in the Gadai source SQL and reload the affected rows', ids('SQL override column order')),
        ('Decide on the hard-coded row caps; remove them or make them parameters with ORDER BY on the watermark', ids('row caps')),
        ('Add truncate to the m_ref_* mappings that append; fix the profile name used by the profiling workflow', ids('append without truncating', 'profile that does not exist')),
        ('Decide whether name titles (GELAR_*) must reach MDM, then fix or remove the column chain', ids('GELAR_DEPAN')),
        ('Confirm DB-side items: ROWID_OBJECT defaults, HIST_* keys, string-to-date conversions, precision limits', ids('ROWID_OBJECT', 'explicit TO_DATE', 'Source precision larger', 'no primary key')),
        ('Rebuild the copied profiles and wire the missing rule column in the m_prf_* mappings', ids('Profiles are copies', 'R_INDV_NMR_IDENTITAS_PSNGN')),
        ('Clean-up: unused mappings, mapplets, tables, dictionaries and duplicate workflows', 'Low / Info findings')]
plan = [(a, b) for a, b in plan if b]          # drop an action when this export has none of its findings
for i, (a, b) in enumerate(plan, 1): P.append('<tr><td>%d</td><td>%s</td><td>%s</td><td></td><td></td></tr>' % (i, E(a), E(b)))
P.append('</table><p class="small">Owner and due date are left blank for the team to fill in.</p>')

# ---------------- 6 detail
P.append('<h2 class="pb">6. Findings in detail</h2>')
for s in SEV:
    for f in [x for x in F if x['sev'] == s]:
        objs = ', '.join('<code>%s</code>' % E(o) for o in f['objects'][:8]) + (' &hellip; (+%d more)' % (len(f['objects']) - 8) if len(f['objects']) > 8 else '')
        P.append('<div class="f" style="border-left-color:%s"><h3>%s &nbsp;%s&nbsp; %s</h3><div class="meta">%s &middot; %s &middot; %d object(s): %s</div>' % (COL[s], f['id'], chip(s), E(f['title']), E(f['cat']), E(f['conf']), len(f['objects']), objs))
        P.append('<p><span class="lbl">Finding.</span> %s</p><p><span class="lbl">Evidence.</span> %s</p><p><span class="lbl">Recommendation.</span> %s</p></div>' % (E(f['detail']), E(f['evidence'][:700] + ('...' if len(f['evidence']) > 700 else '')), E(f['rec'])))

# ---------------- 7 decisions
P.append('<h2 class="pb">7. Decisions needed from the team</h2><table><tr><th>#</th><th>Question</th><th>Why it matters</th><th>Finding</th><th>Answer</th></tr>')
rc = fid('row caps')
qs = [('Are the TOP / FETCH FIRST / LIMIT caps in the source queries test leftovers?', 'Decides whether %s is a real data-loss risk in production loads.' % rc, rc),
      ('Must name titles (GELAR_DEPAN / GELAR_BELAKANG) reach the MDM landing tables?', 'If yes, columns must be added along the chain; if no, remove the dead ports.', fid('GELAR_DEPAN')),
      ('Is TANGGAL_CIF the intended master date, replacing DATE_OPEN_CIF in CUSTOMER_ALL?', 'Decides whether DATE_OPEN_CIF is dropped or rewired.', fid('DATE_OPEN_CIF')),
      ('Do the staging and landing tables have a default / sequence / trigger for ROWID_OBJECT?', 'Otherwise inserts fail on NOT NULL.', fid('ROWID_OBJECT')),
      ('What is the real key of the HIST_* tables, and is there a unique index?', 'Determines whether update-else-insert duplicates rows.', fid('no primary key')),
      ('Which DIS version is in use, and what does "maximum data errors = 1" do there?', 'Decides whether one oversized value rejects one row or fails the load.', fid('Source precision larger')),
      ('Which environment is this export meant for, and do the workflows that point at another one belong there? Who owns the export?', 'Needed before the config is promoted anywhere.', fid('Environment markers'))]
qs = [q for q in qs if q[2]]                   # drop a question when this export has no matching finding
for i, (a, b, c) in enumerate(qs, 1): P.append('<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td></td></tr>' % (i, E(a), E(b), c))
P.append('</table>')

# ---------------- 8 limits
P.append('<h2>8. Limits of this review</h2><ul>'
         '<li>Static analysis only; no run was made. Behaviour claims (for example positional binding of SQL columns) are standard product behaviour but should be confirmed by a test load before a fix goes to production.</li>'
         '<li>Lineage through expressions is name-based. Long multi-step logic is shown as text and not proven equivalent.</li>'
         '<li>Lineage in the %d profiling mappings shows rule inputs as sources, which is correct for rules but is not a data copy.</li>'
         '<li>The password found in the export is masked everywhere in this report and in the documentation set. It is still present in the original XML file, so handle that file accordingly.</li>'
         '<li>Coverage: the export has @ET@ element types. The whole file was parsed by script but not read line by line. Mappings, mapplets, workflows (including recovery, restart, session, command-task settings and parameter bindings), profiles (with their rule bindings), tables, reference tables and connections were analysed.'
         'Session settings, streaming settings, profile tuning and update-strategy expressions were checked and are uniform, so they produce no finding (the pushdown setting is not uniform and is reported). The REST schema and type-library definitions were not examined. A missing finding for an area does not prove the area is correct.</li>'
         '<li>The reproducible scripts are in <code>bsi-mdm/tools</code>.</li></ul>'
         % sum(1 for x in m['mappings'] if x['name'].startswith('m_prf_')))
P[-1] = P[-1].replace('@ET@', str(m['meta'].get('elementTypes', 'an unknown number of')))
P.append('</body></html>')

out_html = os.path.splitext(OUTPDF)[0] + '.html'
open(out_html, 'w', encoding='utf-8').write('\n'.join(P))
import tempfile, time, shutil, pathlib


def find_browser():
    """Chromium-family browser able to print a PDF headless: env BROWSER_BIN, then Edge / Chrome / Chromium on Windows, macOS, Linux."""
    env = os.environ.get('BROWSER_BIN')
    if env and os.path.exists(env): return env
    fixed = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
             r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
             '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    for p in fixed:
        if os.path.exists(p): return p
    for n in ('microsoft-edge', 'microsoft-edge-stable', 'google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'msedge'):
        p = shutil.which(n)
        if p: return p
    return None


browser = find_browser()
if not browser:
    sys.exit('No Edge / Chrome / Chromium found. Install one, or set BROWSER_BIN to its path. The HTML is at %s (open it and print to PDF).' % out_html)
prof = tempfile.mkdtemp()
cmd = [browser, '--headless=new', '--disable-gpu', '--no-first-run', '--user-data-dir=' + prof, '--no-pdf-header-footer',
       '--print-to-pdf=' + os.path.abspath(OUTPDF), pathlib.Path(out_html).resolve().as_uri()]
if os.name == 'posix' and hasattr(os, 'geteuid') and os.geteuid() == 0:
    cmd.insert(1, '--no-sandbox')          # Chromium refuses to start as root (containers, CI) without this
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
time.sleep(2)
shutil.rmtree(prof, ignore_errors=True)
if os.path.exists(OUTPDF): os.remove(out_html)
print('pdf bytes', os.path.getsize(OUTPDF) if os.path.exists(OUTPDF) else 'MISSING', r.stderr[-200:] if r.returncode else '')
