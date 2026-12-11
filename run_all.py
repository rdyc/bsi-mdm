#!/usr/bin/env python3
"""One command to rebuild the documentation from an Informatica export.   Works on Windows, Linux and macOS.

    python run_all.py                                   # defaults: src/MDM_BSI_UAT.xml -> docs/
    python run_all.py --xml D:/exports/MDM_BSI.xml      # another export
    python run_all.py --xml in.xml --out D:/reports/bsi # another output folder
    python run_all.py --no-pdf                          # skip the PDF (no browser needed)
    python run_all.py --verify                          # also run the raw-XML spot check

Options
    --xml PATH   the Informatica export (.xml). Default: src/MDM_BSI_UAT.xml
    --out DIR    output folder for the Markdown, workbook and PDF. Default: docs. Created if missing.
    --dic DIR    folder that holds the dictionary subfolders (IDQ_Cleansing/, Data_Reference/). Default: the folder of --xml.
    --force      allow --out to be a folder that already holds other files (see the warning below)

Relative paths are taken from the folder you run the command in. The Markdown step deletes every *.md in --out and in its
mappings/, mapplets/ and workflows/ subfolders, so use a folder that is only for this output.

Steps: extract -> findings -> gen_docs -> report_pdf -> check_sync.
check_sync compares the counts in README.md, docs/ and the workbook with the model and stops with a list of stale values.
Needs Python 3 with openpyxl. The PDF step needs Edge, Chrome or Chromium (set BROWSER_BIN to use a specific one).
"""
import argparse, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.join(HERE, 'tools')
MODEL = os.path.join('tmp', 'model.json')               # intermediate files stay in tools/tmp
FIND = os.path.join('tmp', 'findings.json')
PDF_NAME = 'MDM_BSI_Findings_Report.pdf'
DEFAULT_XML = os.path.join(HERE, 'src', 'MDM_BSI_UAT.xml')
DEFAULT_OUT = os.path.join(HERE, 'docs')


def step(n, total, title, script, *args):
    print('\n[%d/%d] %s' % (n, total, title), flush=True)
    t = time.time()
    # no "-I": it hides the local imx.py and the imports fail
    r = subprocess.run([sys.executable, script, *args], cwd=TOOLS)
    if r.returncode != 0:
        sys.exit('\nFAILED at step %d (%s), exit code %d. Later steps were not run, so docs/ may be partly updated.' % (n, title, r.returncode))
    print('    done in %.0f s' % (time.time() - t), flush=True)


def check_out(out, xml_dir, force):
    """Refuse an output folder that could lose someone's files, because gen_docs.py deletes *.md in it."""
    protected = {os.path.normcase(p) for p in (HERE, TOOLS, os.path.dirname(HERE), xml_dir, os.path.join(HERE, 'src'))}
    if os.path.normcase(out) in protected:
        sys.exit('Refusing --out %s: it is the project, tools or input folder. Use a separate folder (for example docs).' % out)
    if os.path.exists(out) and not os.path.isdir(out): sys.exit('--out is a file, not a folder: %s' % out)
    if os.path.isdir(out) and os.listdir(out) and not force:
        known = os.path.isfile(os.path.join(out, '00_Executive_Summary.md')) or os.path.isfile(os.path.join(out, PDF_NAME))
        if not known:
            sys.exit('--out %s is not empty and does not look like earlier output of this tool. The Markdown step would delete the *.md files in it.\n'
                     'Use an empty or new folder, or add --force if that is what you want.' % out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--xml', default=DEFAULT_XML, help='Informatica export (.xml). Default: src/MDM_BSI_UAT.xml')
    ap.add_argument('--out', default=DEFAULT_OUT, help='output folder. Default: docs')
    ap.add_argument('--dic', default=None, help='folder with the dictionary subfolders. Default: the folder of --xml')
    ap.add_argument('--force', action='store_true', help='allow a non-empty --out folder')
    ap.add_argument('--no-pdf', action='store_true', help='skip the PDF report')
    ap.add_argument('--verify', action='store_true', help='also run verify_raw.py')
    a = ap.parse_args()

    if sys.version_info < (3, 8): sys.exit('Python 3.8 or newer is required.')
    try:
        import openpyxl  # noqa: F401
    except ImportError:
        sys.exit('openpyxl is missing. Install it with:  %s -m pip install openpyxl' % sys.executable)

    xml = os.path.abspath(a.xml)                       # relative paths count from where the command was started
    out = os.path.abspath(a.out)
    dic = os.path.abspath(a.dic) if a.dic else os.path.dirname(xml)
    if not os.path.isfile(xml): sys.exit('Input not found: %s' % xml)
    if not xml.lower().endswith('.xml'): sys.exit('--xml should be an Informatica export ending in .xml: %s' % xml)
    if a.dic and not os.path.isdir(dic): sys.exit('--dic folder not found: %s' % dic)
    check_out(out, os.path.dirname(xml), a.force)
    if not any(f.endswith('.dic') for _, _, fs in os.walk(dic) for f in fs):
        print('Warning: no .dic files under %s, the dictionary checks will be empty.' % dic)
    os.makedirs(out, exist_ok=True)
    os.makedirs(os.path.join(TOOLS, 'tmp'), exist_ok=True)
    pdf = os.path.join(out, PDF_NAME)
    print('Input : %s' % xml)
    print('Output: %s' % out)
    print('Dictionaries: %s' % dic)

    total = 4 + (0 if a.no_pdf else 1) + (1 if a.verify else 0)
    t0 = time.time(); n = 0
    n += 1; step(n, total, 'Extract model from the XML', 'extract.py', xml, MODEL)
    n += 1; step(n, total, 'Run the findings rules', 'findings.py', MODEL, FIND, dic)
    n += 1; step(n, total, 'Write Markdown and Excel', 'gen_docs.py', MODEL, FIND, out)
    if not a.no_pdf:
        n += 1; step(n, total, 'Write the PDF report', 'report_pdf.py', MODEL, FIND, xml, pdf)
    if a.verify:
        n += 1; step(n, total, 'Spot-check against the raw XML', 'verify_raw.py', xml, out)
    # last: compare README.md, docs/ and the workbook with the model. A mismatch means a hand-written number is stale.
    n += 1; step(n, total, 'Check that the documents agree with the model', 'check_sync.py', MODEL, FIND, out, os.path.join(HERE, 'README.md'), xml)
    print('\nAll done in %.0f s. Output: %s' % (time.time() - t0, out))
    print('Reminder: some sentences in the scripts contain fixed numbers; see README.md "After a new export".')


if __name__ == '__main__':
    main()
