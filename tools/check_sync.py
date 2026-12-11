"""Check that the documents agree with the model and with each other.

usage: python check_sync.py <model.json> <findings.json> <docs dir> <README.md> [<export.xml>]

Checks (each prints OK or a line starting with MISMATCH):
  1. Counts quoted in README.md for the CURRENT export (mappings, mapplets, workflows, ...), taken from the line "Inventory of `<file>`".
  2. Finding totals and the severity split quoted in README.md and in docs/00_Executive_Summary.md.
  3. Every Markdown link and in-page anchor in docs/ resolves.
  4. One page per mapping, mapplet and workflow; no page without an object.
  5. The workbook has a sheet for each workflow setting and the row counts match the model.
  6. Counts quoted in docs/README.md.
  7. Names of findings quoted in README.md still exist (match by title keyword).
  8. The password value appears nowhere in docs/ (only when the export is given).

Exit code 1 if anything mismatches, so run_all.py can stop and tell the user which file is stale.
"""
import json, os, re, sys, glob, collections


def main():
    MODEL, FIND, DOCS, README = sys.argv[1:5]
    XML = sys.argv[5] if len(sys.argv) > 5 else None
    M = json.load(open(MODEL, encoding='utf-8')); FD = json.load(open(FIND, encoding='utf-8')); F = FD['findings']
    rd = open(README, encoding='utf-8').read() if os.path.exists(README) else ''
    bad = []; ok = []

    def chk(name, cond, detail=''):
        (ok if cond else bad).append('%s%s' % (name, (': ' + detail) if detail and not cond else ''))

    # ---------------------------------------------------------------- 1. README inventory for the current export
    src = M['meta']['source']
    inv = re.search(r'Inventory of `%s`:([^\n]*)' % re.escape(src), rd)
    if not inv:
        chk('README has an "Inventory of `%s`" line' % src, False, 'the README does not describe the export this run used; add or update the inventory line')
    else:
        txt = inv.group(1)
        want = {'mappings': len(M['mappings']), 'mapplets': len(M['mapplets']), 'workflows': len(M['workflows']), 'applications': len(M['apps']),
                'profiles': len(M['profiles']), 'table definitions': len(M['tables']), 'reference tables': len(M['refTables']), 'connections': len(M['connections']),
                'target columns': sum(len(x['targetCols']) for x in M['mappings'])}
        for k, v in want.items():
            mm = re.search(r'([\d,]+) %s' % re.escape(k), txt)
            got = int(mm.group(1).replace(',', '')) if mm else None
            chk('README inventory: %s' % k, got == v, 'README says %s, the model has %d' % (got, v))

    # ---------------------------------------------------------------- 2. finding totals
    sev = collections.Counter(f['sev'] for f in F)
    conf = collections.Counter('confirmed' if f['conf'].startswith('Confirmed') else 'verify' for f in F)
    res = re.search(r'Results for `%s`: (\d+) findings: (\d+) Critical, (\d+) High, (\d+) Medium, (\d+) Low, (\d+) Info\. (\d+) are \*Confirmed in export\* and (\d+) are \*Needs verification\*' % re.escape(src), rd)
    if not res:
        chk('README has a "Results for `%s`" line' % src, False, 'missing or its wording changed')
    else:
        g = [int(x) for x in res.groups()]
        w = [len(F), sev['Critical'], sev['High'], sev['Medium'], sev['Low'], sev['Info'], conf['confirmed'], conf['verify']]
        for n, a, b in zip(('findings', 'Critical', 'High', 'Medium', 'Low', 'Info', 'confirmed', 'needs verification'), g, w):
            chk('README results: %s' % n, a == b, 'README says %d, findings.json has %d' % (a, b))
    pdf = os.path.join(DOCS, 'MDM_BSI_Findings_Report.pdf')
    if os.path.exists(pdf):
        data = open(pdf, 'rb').read(); pages = len(re.findall(rb'/Type\s*/Page(?!s)', data))
        mm = re.search(r'\((\d+) pages, (\d+) findings\)', rd)
        if mm: chk('README: PDF pages / findings', (int(mm.group(1)), int(mm.group(2))) == (pages, len(F)), 'README says %s pages / %s findings, the PDF has %d / %d' % (mm.group(1), mm.group(2), pages, len(F)))
    es = open(os.path.join(DOCS, '00_Executive_Summary.md'), encoding='utf-8').read() if os.path.exists(os.path.join(DOCS, '00_Executive_Summary.md')) else ''
    for k in ('Critical', 'High', 'Medium', 'Low', 'Info'):
        mm = re.search(r'\|\s*%s\s*\|\s*(\d+)\s*\|' % k, es)
        if mm: chk('doc 00 severity %s' % k, int(mm.group(1)) == sev[k], 'doc 00 says %s, findings.json has %d' % (mm.group(1), sev[k]))

    # ---------------------------------------------------------------- 3. links and anchors
    miss = []
    for f in glob.glob(os.path.join(DOCS, '*.md')) + glob.glob(os.path.join(DOCS, '*', '*.md')):
        t = open(f, encoding='utf-8').read(); base = os.path.dirname(f)
        heads = {re.sub(r'[^a-z0-9 _-]', '', h.lower()).replace(' ', '-') for h in re.findall(r'(?m)^#{1,6} (.+)$', t)}
        for l, a in re.findall(r'\]\(([^)#\s]*\.md)?(?:#([^)]*))?\)', t):
            if l.startswith('http'): continue
            tgt = os.path.normpath(os.path.join(base, l)) if l else f
            if l and not os.path.exists(tgt): miss.append('%s -> %s' % (os.path.relpath(f, DOCS), l))
            elif a and not l and a not in heads: miss.append('%s -> #%s' % (os.path.relpath(f, DOCS), a))
    chk('links and anchors in docs/', not miss, '%d broken, e.g. %s' % (len(miss), miss[:3]))

    # ---------------------------------------------------------------- 4. one page per object
    for kind, key in (('mappings', 'mappings'), ('mapplets', 'mapplets'), ('workflows', 'workflows')):
        n = len(glob.glob(os.path.join(DOCS, kind, '*.md')))
        chk('pages in docs/%s' % kind, n == len(M[key]), '%d pages for %d objects' % (n, len(M[key])))

    # ---------------------------------------------------------------- 5. workbook
    xl = os.path.join(DOCS, '09_MDM_BSI_Specification.xlsx')
    if os.path.exists(xl):
        try:
            import openpyxl
            wb = openpyxl.load_workbook(xl, read_only=True)
            T = [t for w in M['workflows'] for t in w['tasks']]
            exp = {'Workflow_Settings': len(M['workflows']), 'Task_Settings': len(T), 'Workflow_Tasks': len(T),
                   'Task_Bindings': sum(len(t['bindings']) + len(t['outBindings']) for t in T), 'Mappings': len(M['mappings'])}
            for sh, n in exp.items():
                if sh not in wb.sheetnames: chk('workbook sheet %s' % sh, False, 'sheet is missing'); continue
                rows = sum(1 for _ in wb[sh].iter_rows(min_row=2, values_only=True))
                chk('workbook sheet %s rows' % sh, rows == n, '%d rows, the model has %d' % (rows, n))
        except ImportError:
            ok.append('workbook check skipped (openpyxl missing)')

    # ---------------------------------------------------------------- 6. docs/README.md
    dr = os.path.join(DOCS, 'README.md')
    if os.path.exists(dr):
        t = open(dr, encoding='utf-8').read()
        for k, v in (('mappings', len(M['mappings'])), ('mapplets', len(M['mapplets'])), ('workflows', len(M['workflows']))):
            mm = re.search(r'(\d+) %s ->' % k, t)
            if mm: chk('docs/README.md %s' % k, int(mm.group(1)) == v, 'says %s, model has %d' % (mm.group(1), v))

    # ---------------------------------------------------------------- 7. finding titles quoted in the README exist
    titles = [f['title'].lower() for f in F]
    for q in re.findall(r'the finding "([^"]+)"', rd):
        chk('README quotes finding "%s"' % q, any(q.lower()[:30] in t for t in titles), 'no finding has a title starting like that; the README names a finding that no longer exists')

    # ---------------------------------------------------------------- 8. the password value
    if XML and os.path.exists(XML):
        pw = None
        # read the v_pwd value into a variable (never printed) and look for it in the Markdown pages
        import urllib.parse, xml.etree.ElementTree as ET
        for ev, el in ET.iterparse(XML, events=('end',)):
            tg = el.tag.split('}')[-1]
            if tg == 'Variable' and el.get('name') == 'v_pwd':
                iv = el.find('initialValue')
                if iv is not None and iv.get('stringValue'): pw = urllib.parse.unquote_plus(iv.get('stringValue'))
                el.clear()
                if pw: break
            elif tg in ('Mapping', 'Table'): el.clear()
        if pw:
            hits = 0
            for f in glob.glob(os.path.join(DOCS, '**', '*.md'), recursive=True): hits += open(f, encoding='utf-8', errors='replace').read().count(pw)
            chk('the password value does not appear in docs/*.md', hits == 0, '%d occurrence(s): remove them and rotate the password' % hits)

    for o in ok: print('OK       ', o)
    for b in bad: print('MISMATCH ', b)
    print('\n%d checks passed, %d mismatched.' % (len(ok), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
