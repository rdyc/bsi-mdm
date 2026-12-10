# bsi-mdm

Documentation and review of the **MDM_BSI** Informatica Developer project (customer data preparation for Informatica MDM at BSI).
Everything here is derived from the exported configuration. Nothing was executed against a database or an Informatica domain.

## What is in this folder

| Path | What it is |
|---|---|
| `src/` | **Read-only inputs**, kept in one folder. Do not edit or move. |
| `src/MDM_BSI_UAT.xml` | **Source of truth.** Informatica IMX export (71 MB, 470,811 lines, spec 14.0). Do not edit. |
| `src/IDQ_Cleansing/*.dic` | 17 dictionary files (CSV exports of the Informatica reference tables). |
| `src/Data_Reference/indv_nama_ibu_kandung_lama.dic` | Dictionary file, 0 bytes (empty). |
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

Inventory: 231 mappings, 137 mapplets, 36 workflows, 6 applications, 17 profiles, 510 table definitions, 21 reference tables, 14 connections.

## Where to start reading

1. `docs/MDM_BSI_Findings_Report.pdf` - the report for the team (15 pages, 36 findings).
2. `docs/README.md` - index of the generated documents.
3. `docs/08_Findings_and_Recommendations.md` - findings with evidence and recommendations.
4. `docs/09_MDM_BSI_Specification.xlsx` - filterable workbook; sheet `Column_Mapping` is the column-level mapping spec (12,258 rows).
5. `docs/mappings/<name>.md`, `docs/mapplets/<name>.md`, `docs/workflows/<name>.md` - one page per object.

## Current result

36 findings: 1 Critical, 6 High, 13 Medium, 15 Low, 1 Info. Most serious: a plaintext password in the `v_pwd` variable of 12 workflows, SQL override column order that differs from the source port order (values may bind to the wrong port), hard-coded row caps in 28 source queries, and GELAR title columns lost between STG and landing.
Each finding is labelled *Confirmed in export* or *Needs verification* (depends on database, data or product behaviour).

## Regenerate everything (one command)

From the `bsi-mdm/` folder, on Windows, Linux or macOS:

```
python run_all.py
```

With no options it reads `src/MDM_BSI_UAT.xml` and writes everything to `docs/`: Markdown pages, the Excel workbook and the PDF. It takes under a minute and stops at the first failing step.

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
```

## After a new export

`run_all.py` recomputes all counts and tables. Some sentences in the scripts contain numbers that were typed in, so check these after replacing the XML or the `.dic` files:

| File | Fixed text to check |
|---|---|
| `tools/report_pdf.py` | "248 element types" and the coverage paragraph. The source name, size, line count, SHA-256, dictionary counts and object counts are computed. |
| `tools/gen_docs.py` (doc 10) | "248 element types", "378 session settings", "230 mappings", "40 update-strategy expressions", "94 tasks" |
| `tools/findings.py` | counts inside some finding texts, for example "146 of 231 mappings", "20 branches", "Seven wf_main_cp_*", "of 17 profiles", "608" |
| `README.md`, `AGENTS.md` | the totals (findings, pages, mappings) |

Then compare the finding list with the previous run. A rule only flags what it was written to look for, so a new export can hold problems no rule covers.

## Style of the output

Every generated page and the PDF use one Carbon-aligned style (IBM Plex, Carbon colours, sentence-case headings, a document-control block and a footer on each page). It follows the public IBM Carbon design system, not the internal IBM Consulting guideline, which is not public. The rules are in `AGENTS.md`, section "Style", and the code is `tools/carbon.py`.

## Things to know

- **Secret handling.** The XML contains a clear-text password in the workflow variable `v_pwd`. The scripts mask it at parse time, and it does not appear in `docs/`. It is still in the original XML, so do not share that file together with the report.
- **Coverage.** The XML has 248 element types. All of it was parsed by script, but it was not read line by line, and "no finding" does not mean "checked and correct". docs/10_Method_and_Limitations.md lists what was extracted, what was checked and found uniform, and what was not examined.
- **Environment is unclear.** The file name and project annotation say UAT, but workflow variables and the staging connection name say DEV.
- **Not in the export:** connection credentials and hosts, Hub configuration, database contents and DDL defaults, run history, Joiner join type, the export date and exporter.
- **`docs/` is generated.** Edit the scripts, not the files in `docs/`.
