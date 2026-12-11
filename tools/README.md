# Pipeline (re-run on a new export)

Easiest: `python ../run_all.py` runs everything below on Windows, Linux or macOS. The commands here are for running one step.

Run from this folder. `<xml>` is the export, `<dic>` the folder with `IDQ_Cleansing/` and `Data_Reference/`, `<out>` the output folder
(`run_all.py` defaults: `../src/MDM_BSI_UAT.xml`, `../src`, `../docs`; the current export is `../src/MDM_BSI.xml`, so pass `--xml` to `run_all.py` for it). Needs Python 3 and `openpyxl`; the PDF step also needs Edge, Chrome or Chromium (`BROWSER_BIN` overrides the lookup).

    python extract.py  <xml>  tmp/model.json
    python findings.py tmp/model.json  tmp/findings.json  <dic>
    python gen_docs.py tmp/model.json  tmp/findings.json  <out>
    python report_pdf.py tmp/model.json tmp/findings.json <xml> <out>/MDM_BSI_Findings_Report.pdf
    python verify_raw.py <xml> <out>        (optional)
    python check_sync.py tmp/model.json tmp/findings.json <out> ../README.md <xml>

* imx.py        - streaming parser + port-graph lineage tracer
* extract.py    - builds model.json (inventory + column lineage for every mapping/mapplet)
* sqlorder.py   - parses SQL override select-lists (used by findings.py)
* findings.py   - rules engine (each rule was verified by hand against the raw XML)
* perf_rules.py - performance and design rules (called from findings.py)
* wf_rules.py   - workflow rules: recovery and restart, command output cap, unused variables (called from findings.py)
* exprfmt.py    - lays out long expressions over several lines; whitespace only, falls back to the original text
* carbon.py     - shared Carbon-aligned style (colours, severity scheme, page template, PDF stylesheet)
* gen_docs.py   - Markdown set + Excel workbook in docs/ (close the xlsx in Excel first; if locked it writes *_NEW.xlsx)
* troubleshoot.py - builds docs/11_Troubleshooting_Guide.md (by workflow, by table, how failure is signalled); called from gen_docs.py
* report_pdf.py - PDF team report (HTML printed by a headless Chromium-family browser; finding IDs resolved by title)
* verify_raw.py - independent spot-check of generated claims against the raw XML
* check_sync.py - checks that README.md, docs/ and the workbook agree with model.json and findings.json (last step of run_all.py; exit 1 on a mismatch)
* tmp/          - model.json (~25 MB) and findings.json; regenerable
* scratch_exploration/ - one-off probes used while learning the file format; safe to delete

Do not run with `python -I` (it hides the local imx.py). Secrets are masked at parse time.
See ../AGENTS.md for the full rules and ../README.md for the project overview.
