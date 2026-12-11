# bsi-mdm

Documentation and review of the **MDM_BSI** Informatica Developer project (customer data preparation for Informatica MDM at BSI).
Everything here is derived from the exported configuration. Nothing was executed against a database or an Informatica domain.

## What is in this folder

| Path | What it is |
|---|---|
| `src/` | **Read-only inputs**, kept in one folder. Do not edit or move. |
| `src/MDM_BSI.xml` | **Source of truth, current export.** Informatica IMX export (73 MB, 468,826 lines, spec 14.0). The `docs/` folder is built from this file. Do not edit. |
| `src/MDM_BSI_UAT.xml` | An earlier export (68 MB, 231 mappings). Kept for comparison; `run_all.py` still uses it when you give no `--xml`. Do not edit. |
| `src/IDQ_Cleansing/*.dic` | 34 dictionary files (CSV exports of the Informatica reference tables). |
| `src/Data_Reference/*.dic` | 4 dictionary files, all 0 bytes (empty). Three of them have the same name as a file in `IDQ_Cleansing/`. |
| `docs/` | **Generated** documentation set and the PDF team report. |
| `run_all.py` | **The single command** that rebuilds `docs/` from `src/`. |
| `tools/` | Python scripts that produce `docs/` from the XML. See `tools/README.md`. |
| `AGENTS.md` | Instructions for AI agents working in this folder. |

## What the project is

An Informatica **Developer** project (ETL and data quality), not an MDM Hub configuration. It has no base objects or match rules.

```
sources -> REPL_* -> HIST_*            (L1 extract, L2 history)
        -> STG_* (cleansing mapplets)   (L3)
        -> CUSTOMER_ALL                 (L4 union of 20)
        -> C_LDG_*_STG -> C_LDG_*       (L5, L6: MDM landing on CMX_ORS)
HIST_* -> PRF_* + profiles              (profiling, rule mapplets)
CMX_ORS C_BO_* -> *_DQ                  (L0 reference copy)
```

The files are an **Informatica Developer / Data Quality (IDQ)** export: mappings and mapplets for cleansing, profiles with rule mapplets, workflows that run them with `infacmd`, and reference tables backed by `.dic` dictionaries.

Inventory of `MDM_BSI.xml`: 285 mappings, 154 mapplets, 49 workflows, 5 applications, 18 profiles, 621 table definitions, 41 reference tables, 15 connections, 15,648 target columns traced.
(`MDM_BSI_UAT.xml` has 231 mappings, 137 mapplets, 36 workflows, 6 applications and 17 profiles.)

## Where to start reading

1. `docs/MDM_BSI_Findings_Report.pdf` - the report for the team (19 pages, 41 findings).
2. `docs/README.md` - index of the generated documents.
3. `docs/11_Troubleshooting_Guide.md` - **when a run fails or loads wrong data.** Symptom table, how failure is signalled (exit code, status variables, status files, logs, status table), start-up problems, recovery settings, every workflow step by step with its branch conditions, and a table-to-mapping-to-workflow lookup. The export has no run history, so it says where to look, not what happened.
4. `docs/08_Findings_and_Recommendations.md` - findings with evidence and recommendations.
5. `docs/09_MDM_BSI_Specification.xlsx` - filterable workbook; sheet `Column_Mapping` is the column-level mapping spec (15,648 rows).
6. `docs/mappings/<name>.md`, `docs/mapplets/<name>.md`, `docs/workflows/<name>.md` - one page per object. A workflow page lists every setting the export holds: recovery and log level, parameters, variables, per-task end mode, restartability, session and command settings, and the input and output bindings. Expressions are shown as code; long ones are laid out over several lines under the table. Two mappings with the same name get a page each (`Mapping.md`, `Mapping__<id>.md`).

## Current result

Results for `MDM_BSI.xml`: 41 findings: 1 Critical, 4 High, 17 Medium, 18 Low, 1 Info. 25 are *Confirmed in export* and 16 are *Needs verification* (they depend on the database, data or product behaviour).

Most serious:
- A plaintext password in the `v_pwd` variable of `wf_main`.
- A SQL override whose column order differs from the source port order, so two values bind to the wrong ports.
- The main workflow runs its 9 non-source stages one after another, so their run times add up. This is read from the structure only; the export has no run times (*Needs verification*).
- The name-title columns (GELAR) are lost between the staging and landing tables.
- Batch orchestration runs as the domain Administrator account.
- `wf_main` starts `wf_clone_dwh_dev` and passes the application name `App_Main`; neither is defined in this export (*Needs verification*: they may exist in the target domain).
- `wf_main` and `wf_run_maping` point at DEV services while 19 other workflows point at PROD.

The counts are as of the last run. Regenerate after a new export, and read `docs/08_Findings_and_Recommendations.md` for the current list.

## Regenerate everything (one command)

From the `bsi-mdm/` folder, on Windows, Linux or macOS:

```
python run_all.py --xml src/MDM_BSI.xml
```

This rebuilds the current `docs/` from the current export: Markdown pages, the Excel workbook and the PDF. It takes under a minute and stops at the first failing step.

Without `--xml` the command reads `src/MDM_BSI_UAT.xml`, the earlier export, and overwrites `docs/` with its results. Always pass `--xml` unless you want that.

### Parameters

| Option | Meaning | Default |
|---|---|---|
| `--xml PATH` | The Informatica export to read (a `.xml` file). | `src/MDM_BSI_UAT.xml` |
| `--out DIR` | Folder for the Markdown pages, the workbook and the PDF. Created if it does not exist. | `docs` |
| `--dic DIR` | Folder that holds the dictionary subfolders (`IDQ_Cleansing/`, `Data_Reference/`). | the folder of `--xml` |
| `--no-pdf` | Skip the PDF. No browser needed. | off |
| `--verify` | Also run the raw-XML spot check. | off |
| `--force` | Allow `--out` to be a folder that already holds other files. | off |

Relative paths are counted from the folder where you run the command. The report takes the source file name from `--xml`, so it shows whatever you pass.

Examples:

```
python run_all.py --xml D:/exports/MDM_BSI.xml
python run_all.py --xml D:/exports/MDM_BSI.xml --out D:/reports/bsi --dic D:/exports
python run_all.py --out build/docs --no-pdf
```

Safety checks. The Markdown step deletes every `*.md` file in the output folder and in its `mappings/`, `mapplets/` and `workflows/` subfolders. For that reason `run_all.py` refuses an `--out` that is the project, `tools/` or the input folder. It also refuses a non-empty folder that does not look like earlier output of this tool, unless you add `--force`. Use a folder that is only for this output.

Needs:
- Python 3.8 or newer, with `openpyxl` (`python -m pip install openpyxl`).
- For the PDF: Microsoft Edge, Google Chrome or Chromium. Set the environment variable `BROWSER_BIN` to its path if it is not found.
- Close the Excel workbook first. If it is open the script writes `09_MDM_BSI_Specification_NEW.xlsx` instead.

The steps it runs, if you want them one by one (from `tools/`; `<xml>`, `<dic>` and `<out>` are the values of the options above):

```
python extract.py  <xml>  tmp/model.json
python findings.py tmp/model.json  tmp/findings.json  <dic>
python gen_docs.py tmp/model.json  tmp/findings.json  <out>
python report_pdf.py tmp/model.json tmp/findings.json <xml> <out>/MDM_BSI_Findings_Report.pdf
python verify_raw.py <xml> <out>       # optional independent spot-check against the raw XML
python check_sync.py tmp/model.json tmp/findings.json <out> ../README.md <xml>   # numbers in README and docs agree with the model
```

## After a new export

`run_all.py` recomputes all counts and tables. Some sentences in the scripts contain numbers that were typed in, so check these after replacing the XML or the `.dic` files:

| File | Fixed text to check |
|---|---|
| `tools/report_pdf.py` | The coverage paragraph (wording only). The source name, size, line count, SHA-256, element-type count, dictionary counts, object counts and the environment row are computed. |
| `tools/gen_docs.py` (doc 10) | Computed now: element types, session settings, runtime settings, update-strategy expressions, rule bindings, profile settings. The sentences about what was "found uniform" are wording: re-read them if a count shows differences. |
| `tools/findings.py`, `tools/perf_rules.py` | counts inside some finding texts. Most are now read from the data (mappings, profiles, mapping tasks, optimisation level). Still typed in: "20 branches" and "20-way union", "Seven wf_main_cp_*", "608", "36 lookups" in a recommendation. |
| `README.md`, `AGENTS.md` | the totals (findings, pages, mappings) |

Then compare the finding list with the previous run. A rule only flags what it was written to look for, so a new export can hold problems no rule covers.

## Working on the findings

The documents describe the export. They do not hold the fixes. Fix the objects in Informatica Developer, then export again.

1. Read the finding in `docs/08_Findings_and_Recommendations.md` (or the PDF) and open the page of the object it names.
2. Fix the object in Informatica Developer. Do not edit `docs/`: `gen_docs.py` deletes every `*.md` in it on each run.
3. Test the fix in a non-production environment. A finding marked *Needs verification* (truncation, `ROWID_OBJECT`, performance) needs a test load or a database query, because the docs come from static analysis only.
4. Export the project and put the new XML in `src/`. Never commit it: it holds a clear-text password.
5. Run `python run_all.py --xml src/<new export>.xml`. A fixed finding is gone from the new report. A fix that did not work is still there.
6. Record the result in `FIX_LOG.md` (template in this folder).

Rules for the team:

- **Refer to a finding by its title and the object name, not by `F-nn`.** The numbers are reassigned whenever a finding is added or removed.
- **Track the work in the team's issue tracker**, one ticket per finding, or in `FIX_LOG.md`. The tool has no "resolved" or "owner" field.
- **The password finding** (plaintext `v_pwd`): the fix is to rotate the password, and a security owner should do it. Do not write the old or new value in a ticket, a log or a file.
- **A false positive, or a defect no rule covers:** change the rule in `tools/findings.py` (or `tools/perf_rules.py`), then run `run_all.py`. Check the claim against the raw XML first, and add confirmed false positives to the "Lessons" list in `AGENTS.md`.

## Style of the output

Every generated page and the PDF use one Carbon-aligned style (IBM Plex, Carbon colours, sentence-case headings, a document-control block and a footer on each page). It follows the public IBM Carbon design system, not the internal IBM Consulting guideline, which is not public. The rules are in `AGENTS.md`, section "Style", and the code is `tools/carbon.py`.

## Things to know

- **Secret handling.** The XML contains a clear-text password in the workflow variable `v_pwd`. The scripts mask it at parse time, and it does not appear in `docs/`. It is still in the original XML, so do not share that file together with the report.
- **Coverage.** `MDM_BSI.xml` has 230 element types (`MDM_BSI_UAT.xml` has 248). All of it was parsed by script, but it was not read line by line, and "no finding" does not mean "checked and correct". docs/10_Method_and_Limitations.md lists what was extracted, what was checked and found uniform, and what was not examined.
- **Environment is unclear.** In `MDM_BSI.xml` the project annotation and most workflow variables say PROD, but `wf_main` and `wf_run_maping` point at DEV services. See the finding "Environment markers are inconsistent". The older `MDM_BSI_UAT.xml` has a different mix, so read this finding for the file you ran.
- **Not in the export:** connection credentials and hosts, Hub configuration, database contents and DDL defaults, run history, Joiner join type, the export date and exporter.
- **`docs/` is generated.** Edit the scripts, not the files in `docs/`.
