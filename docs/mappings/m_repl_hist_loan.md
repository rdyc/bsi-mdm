# Mapping `m_repl_hist_loan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_repl_hist_loan |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L2 History (REPL_* -> HIST_*) |
| Run by workflow(s) | wf_core_banking |
| Transformations | 3 |
| Target columns mapped | 4 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_REPL_LOAN[("Read_REPL_LOAN<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_HIST_LOAN[["Write_HIST_LOAN<br/>Target"]]
  nRead_REPL_LOAN --> nUpdate_Strategy
  nUpdate_Strategy --> nWrite_HIST_LOAN
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_HIST_LOAN | Target | 'HIST_LOAN' @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Read_REPL_LOAN | Source | 'REPL_LOAN' @ Stg_Connection, 19 ports |
| Update_Strategy | UpdateStrategy | 'IIF(ISNULL(CIF), DD_INSERT, DD_UPDATE)' |

## Target `HIST_LOAN`

DB columns: 4, mapped: 4, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | REPL_LOAN.CIF |  |
| IS_FINANCING | string(2) | varchar2(2) | REPL_LOAN.IS_FINANCING |  |
| AMOUNT | double(15) | number(15) | REPL_LOAN.AMOUNT |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | REPL_LOAN.DATE_OF_FINANCING |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-14 | Medium | Update-else-insert targets have no primary key defined in the table definition |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_repl_hist_loan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
