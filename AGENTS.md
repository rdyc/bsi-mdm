# AGENTS.md

Guide for AI agents working in `bsi-mdm/`. Read `README.md` first for what the project is.

## Ground rules

1. **Everything in `src/` is read-only input** (`MDM_BSI_UAT.xml`, `IDQ_Cleansing/*.dic`, `Data_Reference/*.dic`). Never modify or move it. The scripts expect these exact paths.
2. **Everything in `docs/` is generated, except nothing.** Do not hand-edit it. Change the script in `tools/` and regenerate. `gen_docs.py` deletes every `*.md` in the `docs/` root and the `mappings/`, `mapplets/`, `workflows/` subfolders on each run, so hand-written notes placed there will be lost. Put hand-written files at the `bsi-mdm/` level or elsewhere (not in `src/`).
3. **Never write the real password into any file.** `v_pwd` in the workflow variables holds a clear-text password. `imx.py` masks it at parse time (`***MASKED***`). Do not print it, and do not search the XML for its value. After any change, check the outputs: search `docs/` and `tools/tmp/` for the string the workflow variable `v_pwd` is set to (read it from the XML into a variable and compare, do not echo it).
4. **Static analysis only.** Do not claim anything about runtime behaviour, database contents or product behaviour unless you verified it. Mark such claims *Needs verification*.
5. **Verify before you assert.** Every finding rule was checked by hand against the raw XML. Do the same for new ones, and expect false positives (see "Lessons" below).
6. **Do not run Python with `-I`.** It hides the local `imx.py` and imports fail.

## Pipeline

**Normal route: `python run_all.py`** from `bsi-mdm/` (Windows, Linux, macOS). It runs the four steps below in order from `tools/` and stops at the first failure. Options: `--xml PATH` (export, default `src/MDM_BSI_UAT.xml`), `--out DIR` (output, default `docs`), `--dic DIR` (dictionary folders, default the folder of `--xml`), `--no-pdf`, `--verify`, `--force`. Relative paths count from the current directory and are made absolute before the steps run. `--out` is protected because `gen_docs.py` deletes `*.md` in it. Use it after any change. The steps below are for debugging one stage.

Run from `tools/`. Each step reads the previous step's output. Order matters.

| Step | Command | Output |
|---|---|---|
| 1 | `python extract.py <xml> tmp/model.json` | `tmp/model.json` (about 25 MB; inventory and column lineage) |
| 2 | `python findings.py tmp/model.json tmp/findings.json <dic>` | `tmp/findings.json` (the third argument is the folder holding `IDQ_Cleansing/` and `Data_Reference/`, normally `../src`) |
| 3 | `python gen_docs.py tmp/model.json tmp/findings.json <out>` | the Markdown set and the Excel workbook |
| 4 | `python report_pdf.py tmp/model.json tmp/findings.json <xml> <out>/MDM_BSI_Findings_Report.pdf` | the PDF (needs Edge, Chrome or Chromium; `BROWSER_BIN` overrides the lookup) |
| - | `python verify_raw.py [<xml> [<out>]]` | optional spot-check against the raw XML |

Takes about 30 seconds in total. Needs Python 3 and `openpyxl`.

## Git

`.gitignore` excludes what `run_all.py` regenerates or what is local: `tools/tmp/` (about 27 MB of JSON), `__pycache__/`, Excel lock files and `*_NEW.xlsx`, a leftover `docs/*.html`, and editor files. Never commit the exports in `src/`: `src/*.xml` is in `.gitignore` because those files hold a clear-text secret in the workflow variable `v_pwd` (see ground rule 3). Do not remove that rule, and do not use `git add -f` on them. Share the exports through a protected location instead.

## Files in `tools/`

| File | Role |
|---|---|
| `imx.py` | Streaming XML parser (`ElementTree.iterparse`) plus the `Graph` and `Tracer` classes for column lineage. |
| `extract.py` | Builds `model.json` from the parser: inventory, target columns with sources and logic, per-transformation summaries. |
| `sqlorder.py` | Parses the select list of SQL overrides (used by `findings.py`). |
| `findings.py` | Rules engine. One `add(...)` call per finding. Findings are sorted by severity and numbered `F-01...` at the end of the run. |
| `gen_docs.py` | Writes the Markdown set and `09_MDM_BSI_Specification.xlsx`. |
| `carbon.py` | Shared style: Carbon colours, severity scheme, Markdown page template (control block, contents, footer, callouts) and the PDF stylesheet. Imported by `gen_docs.py` and `report_pdf.py`. |
| `report_pdf.py` | Writes the PDF report. Looks finding IDs up by title (`fid(...)`), so a renumbering does not break cross-references. |
| `verify_raw.py` | Independent re-read of the raw XML to confirm a few claims. |
| `../run_all.py` | Runner for the whole pipeline (lives in `bsi-mdm/`, not here). Keep it in sync if a step's arguments change. |
| `scratch_exploration/` | One-off probes used to learn the file format. Not part of the pipeline. Safe to delete. |
| `tmp/` | Intermediate JSON. Regenerable. |

## How to change things

- **Add or change a finding:** edit `findings.py`, run steps 2-4. IDs shift when a finding is added, so never hard-code `F-nn` in prose. In `report_pdf.py` use `fid('keyword in title')` (it exits if the keyword matches zero or several findings). Fields of `add(sev, cat, title, objs, detail, evidence, rec, conf, rows)`; `conf` must say *Confirmed in export* or *Needs verification*.
- **Add a transformation type or fix lineage:** edit `imx.py` (`Graph._tx` for parsing, `Tracer._trace` for lineage), then `extract.py` for the summary. Re-run all steps.
- **Change page layout:** `carbon.py` for shared style, `gen_docs.py` for Markdown/Excel content, `report_pdf.py` for PDF content (printed with headless Edge, Chrome or Chromium).
- **No hard-coded input or output paths.** Take the export, dictionary folder and output folder from arguments, and the source file name from `model['meta']['source']`. Compute counts from the data instead of typing them into text.
- **Keep it portable.** `run_all.py` and the scripts must run on Windows and Linux: no hard-coded drive paths, build paths with `os.path`, use `sys.executable` rather than a `python` name, and do not add shell-only commands.
- **Check after any change:** rerun the pipeline, then compare the finding counts and spot-check one claim with `verify_raw.py`.

## Style

All generated output uses one Carbon-aligned style, defined in `tools/carbon.py`. It follows the public IBM Carbon design system. It is **not** the internal IBM Consulting brand guideline: that one sits behind an IBM sign-in and was not available. Do not describe the output as "IBM Consulting compliant". If someone supplies the real template, change `carbon.py` and the layout code, not the generated files.

| Rule | Value |
|---|---|
| Typeface | IBM Plex Sans (Light 300 headings, Regular 400 body, SemiBold 600 section headings), IBM Plex Mono for code. The PDF falls back to Segoe UI or Arial when Plex is not installed. |
| Headings | Sentence case: "Results at a glance", not "Results At A Glance". |
| Colours | Carbon tokens: Blue 60 `#0f62fe` (brand, rules), Gray 100 `#161616` (text), Gray 70 `#525252` (secondary), Gray 10 `#f4f4f4` (striping), Gray 20 `#e0e0e0` (table header), Blue 10 `#edf5ff` (notes). |
| Severity | Critical Red 60 `#da1e28`, High Orange 40 `#ff832b`, Medium Yellow 30 `#f1c21b`, Low Blue 60, Info Gray 60. The text label is always shown; colour is never the only signal. Markdown uses `[!!] [!] [~] [-] [i]` markers. |
| Markdown page | H1, one-line purpose quote, document-control table (document ID, version, status, date, source, audience, classification), contents list on long top-level pages, body, footer line. |
| Callouts | `carbon.callout('note', text)` produces a `> [!NOTE]` block. Use it for reading guides and cautions, not for ordinary prose. |
| Wording | Plain, direct, active voice. Say what was found, where, and what to do. Mark anything not proven as *Needs verification*. |
| Version and class | `DOC_VERSION` and `CLASSIFICATION` in `carbon.py`. Change them there and rerun. |

To change the look, edit `carbon.py` (colours, CSS, page template) and rerun `python run_all.py`. Do not hard-code colours or page chrome in `gen_docs.py` or `report_pdf.py`.

## Facts about the XML you will otherwise rediscover

- Container elements hold the real children. Use `taskInstances/TaskInstance`, `features/Feature`, `profileTasks/ProfileTask`. Reading the container gives empty results.
- Mapplets are stored as `Mapping` elements. They are told apart by having a `MappletInputTx`.
- Links are encoded as `fromPort` / `toPorts` on ports. **Joiner, Union and Router output ports have no `fromPort`**; they match input ports by field name, which the tracer handles explicitly.
- Expressions, conditions and SQL are URL-encoded (`unquote_plus`).
- Source SQL overrides bind columns **by position**, not by name.
- Primary key columns are in the `columns` attribute (space separated) of `uniqueKeys/UniqueKey`, not `column`.
- Connection **credentials are not exported**, only names and types. The Joiner join type is not exported.
- A lookup to a reference table has no inline `anonymousDso`; resolve it through `refTables`.
- `Stg_Bsi_Dev` (name) and `Stg_Bsi_Uat` (id) are the same connection.

- Profiles keep their rules in `ProfileDefinition/DerivedFieldSet` (name, `ruleMapplet` id, `ruleFieldBindings`, `ruleOutputs`). A binding's name can differ from the mapplet it points to; compare by id, not by name.
- Session settings are on the workflow `anonymousTask/mappingTaskConfig`, not on the mapping. Pushdown (`OptimizerConfig/pushdownType`) is on the mapping's `characteristics/Characteristic/configs`.
- Column annotations (code-value notes such as `F: Female; M: Male`) are in `Table/columns/Column/annotations/Annotation@body`.

## Coverage of the XML

248 element types exist. About 160 are never named in `imx.py` or `extract.py`; most are port/field definitions read through their owning transformation, or uniform session settings. Before claiming an area is fine, check that a rule actually reads it. `tools/scratch_exploration/probe_unread*.py` and `probe_profiles*.py` show how the unread types were checked.

## Lessons: false positives already ruled out

Do not report these again without new evidence.

- Joiner input ports named differently from the upstream `OUT_x` port: a naming convention, not a defect.
- Large "drift" between a source's table definition and its ports: normal when the source has a SQL override.
- `HUBUNGAN_NASABAH_DENGAN_BANK`, `hubungan_nasabah` and similar differences in `hc_asscend` / `jfast`: names only, the positions match.
- `Reference_Kelurahan*.dic` and `Reference_Kode_Negara.dic` "ambiguous variants": artefacts of the multi-column layout and CSV quoting. Only `Reference_Gelar_Belakang.dic` is a real conflict.
- The 20 unscheduled `m_ldg_*` mappings: no stage table feeds them, so they are dead code and not lost data.
- Profiling lineage showing five source columns for one rule output: correct, a rule consumes several inputs.
- `DATE_OPEN_CIF` always NULL: real, but nothing downstream reads it, so impact is low.

## Known gaps

- Nothing was run. The positional-binding finding (F-05) and the max-data-errors behaviour need a test load.
- Lineage through expressions is name-based. Long multi-step logic is shown as text.
- The XML does not say who exported it, when, or from which host.
- `run_all.py` was tested on Windows only. The browser lookup for Linux and macOS is written but was not run there.
- Hard-coded 1.9 MB `src/IDQ_Cleansing` and counts in prose (231 mappings, 36 findings) go stale after a new export. Re-read them from `tmp/model.json` and `tmp/findings.json`.
