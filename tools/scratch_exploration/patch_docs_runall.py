def sub(path, pairs):
    s = open(path, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (path, a[:50])
        s = s.replace(a, b)
    open(path, 'w', encoding='utf-8').write(s)

# ---- README.md
s = open('README.md', encoding='utf-8').read()
a = s.index('## Regenerate everything'); b = s.index('## Things to know')
new = '''## Regenerate everything (one command)

From the `bsi-mdm/` folder, on Windows, Linux or macOS:

```
python run_all.py
```

It rebuilds `docs/` from `src/`: Markdown pages, the Excel workbook and the PDF. It takes under a minute and stops at the first failing step.
Options: `--no-pdf` skips the PDF (no browser needed), `--verify` also runs the raw-XML spot check.

Needs:
- Python 3.8 or newer, with `openpyxl` (`python -m pip install openpyxl`).
- For the PDF: Microsoft Edge, Google Chrome or Chromium. Set the environment variable `BROWSER_BIN` to its path if it is not found.
- Close the Excel workbook first. If it is open the script writes `09_MDM_BSI_Specification_NEW.xlsx` instead.

The four steps it runs, if you want them one by one (from `tools/`):

```
python extract.py  ../src/MDM_BSI_UAT.xml  tmp/model.json
python findings.py tmp/model.json  tmp/findings.json  ../src
python gen_docs.py tmp/model.json  tmp/findings.json  ../docs
python report_pdf.py tmp/model.json tmp/findings.json ../src/MDM_BSI_UAT.xml ../docs/MDM_BSI_Findings_Report.pdf
python verify_raw.py        # optional independent spot-check against the raw XML
```

## After a new export

`run_all.py` recomputes all counts and tables. Some sentences in the scripts contain numbers that were typed in, so check these after replacing the XML or the `.dic` files:

| File | Fixed text to check |
|---|---|
| `tools/report_pdf.py` | line count of the XML, "18 dictionary files", "17 in IDQ_Cleansing (about 1.9 MB)", "248 element types" |
| `tools/gen_docs.py` (doc 10) | "248 element types", "378 session settings", "230 mappings", "40 update-strategy expressions", "94 tasks" |
| `tools/findings.py` | counts inside some finding texts, for example "146 of 231 mappings", "20 branches", "Seven wf_main_cp_*", "of 17 profiles", "608" |
| `README.md`, `AGENTS.md` | the totals (findings, pages, mappings) |

Then compare the finding list with the previous run. A rule only flags what it was written to look for, so a new export can hold problems no rule covers.

'''
s = s[:a] + new + s[b:]
s = s.replace("| `tools/` | Python scripts that produce `docs/` from the XML. See `tools/README.md`. |",
              "| `run_all.py` | **The single command** that rebuilds `docs/` from `src/`. |\n| `tools/` | Python scripts that produce `docs/` from the XML. See `tools/README.md`. |")
open('README.md', 'w', encoding='utf-8').write(s)

# ---- AGENTS.md
s = open('AGENTS.md', encoding='utf-8').read()
old = "## Pipeline\n\nRun from `tools/`. Each step reads the previous step's output. Order matters.\n"
new = ("## Pipeline\n\n**Normal route: `python run_all.py`** from `bsi-mdm/` (Windows, Linux, macOS). It runs the four steps below in order from `tools/`, stops at the first failure, and takes `--no-pdf` and `--verify`. "
       "Use it after any change. The steps below are for debugging one stage.\n\n"
       "Run from `tools/`. Each step reads the previous step's output. Order matters.\n")
assert s.count(old) == 1; s = s.replace(old, new)
old = "| `scratch_exploration/` |"
new = "| `../run_all.py` | Runner for the whole pipeline (lives in `bsi-mdm/`, not here). Keep it in sync if a step's arguments change. |\n| `scratch_exploration/` |"
assert s.count(old) == 1; s = s.replace(old, new)
s = s.replace("| 4 | `python report_pdf.py", "| 4 | `python report_pdf.py")
s = s.replace("the PDF (needs Edge) |", "the PDF (needs Edge, Chrome or Chromium; `BROWSER_BIN` overrides the lookup) |")
old = "- **Check after any change:**"
new = ("- **Keep it portable.** `run_all.py` and the scripts must run on Windows and Linux: no hard-coded drive paths, build paths with `os.path`, use `sys.executable` rather than a `python` name, and do not add shell-only commands.\n"
       "- **Check after any change:**")
assert s.count(old) == 1; s = s.replace(old, new)
old = "- Hard-coded 1.9 MB"
new = ("- `run_all.py` was tested on Windows only. The browser lookup for Linux and macOS is written but was not run there.\n- Hard-coded 1.9 MB")
assert s.count(old) == 1; s = s.replace(old, new)
open('AGENTS.md', 'w', encoding='utf-8').write(s)

# ---- tools/README.md
s = open('tools/README.md', encoding='utf-8').read()
s = s.replace("# Pipeline (re-run on a new export)\n", "# Pipeline (re-run on a new export)\n\nEasiest: `python ../run_all.py` runs everything below on Windows, Linux or macOS. The commands here are for running one step.\n")
s = s.replace("Needs Python 3 and `openpyxl`; the PDF step also needs Microsoft Edge.", "Needs Python 3 and `openpyxl`; the PDF step also needs Edge, Chrome or Chromium (`BROWSER_BIN` overrides the lookup).")
s = s.replace("(HTML printed by headless Edge;", "(HTML printed by a headless Chromium-family browser;")
open('tools/README.md', 'w', encoding='utf-8').write(s)
print('ok')
