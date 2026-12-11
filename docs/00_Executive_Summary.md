# 00 Executive summary

> Inventory of the export, results at a glance and the items to act on first.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-00 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

**Contents**

1. [What is in the export](#what-is-in-the-export)
2. [Results at a glance](#results-at-a-glance)
3. [How to use these documents](#how-to-use-these-documents)


Source: `MDM_BSI.xml` (Informatica Developer export, project **MDM_BSI**), plus 38 dictionary (.dic) files. Everything below is derived from the files; nothing was executed.

## What is in the export

| Object | Count |
|---|---|
| Mappings | 285 |
| Mapplets | 154 |
| Workflows | 49 |
| Applications | 5 |
| Profiles | 18 |
| Table definitions | 621 |
| Reference tables / .dic files | 41 / 38 |
| Connections | 15 |
| Target columns traced to source | 15648 |

## Results at a glance

| Severity | Findings |
|---|---|
| Critical | 1 |
| High | 4 |
| Medium | 17 |
| Low | 18 |
| Info | 1 |

### Items to act on first

| ID | Sev | Title |
|---|---|---|
| F-01 | Critical | Plaintext password stored in workflow variable |
| F-02 | High | Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables |
| F-03 | High | SQL override column order differs from source port order (values bound to the wrong port) |
| F-04 | High | The main workflow runs its stages one after another |
| F-05 | High | Batch orchestration runs as the domain Administrator account |

### What is in good shape

* All target columns of the data-flow mappings are linked (0 unlinked in 15648 columns); lineage resolves through all mapplets.
* 75 of 86 source SQL overrides match their ports exactly in order and count.
* The connection of 707 of 708 sources and targets agrees with the connection of its table definition. The 1 that do not: Mapping / REPL_APPEL_CAIR.


## How to use these documents

1. Start with [01](01_Architecture_and_Data_Flow.md) for the picture, [03](03_Mapping_Catalog.md) to find a mapping.
2. Each mapping page has the column-level spec; the same data is filterable in `09_MDM_BSI_Specification.xlsx` (sheet `Column_Mapping`).
3. [08](08_Findings_and_Recommendations.md) lists everything wrong or doubtful with recommendations.
4. [11](11_Troubleshooting_Guide.md) is for a failed run or wrong data: symptoms, how failure is signalled, each workflow step by step, and a table-to-workflow lookup.
5. [10](10_Method_and_Limitations.md) explains how this was produced and what it cannot tell you.

---
_MDM_BSI-DOC-00 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
