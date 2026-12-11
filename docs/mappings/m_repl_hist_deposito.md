# Mapping `m_repl_hist_deposito`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_repl_hist_deposito |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L2 History (REPL_* -> HIST_*) |
| Run by workflow(s) | wf_core_banking |
| Transformations | 3 |
| Target columns mapped | 2 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_REPL_DEPOSITO[("Read_REPL_DEPOSITO<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_HIST_DEPOSITO[["Write_HIST_DEPOSITO<br/>Target"]]
  nRead_REPL_DEPOSITO --> nUpdate_Strategy
  nUpdate_Strategy --> nWrite_HIST_DEPOSITO
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_HIST_DEPOSITO | Target | `HIST_DEPOSITO` @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Read_REPL_DEPOSITO | Source | `REPL_DEPOSITO` @ Stg_Connection, 18 ports |
| Update_Strategy | UpdateStrategy | `IIF(ISNULL(CIF), DD_INSERT, DD_UPDATE)` |

## Target `HIST_DEPOSITO`

DB columns: 2, mapped: 2, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | REPL_DEPOSITO.CIF |  |
| DATE_OPEN_DEPOSITO | date/time(29) | date(19) | REPL_DEPOSITO.DATE_OPEN_DEPOSITO |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-15 | Medium | Update-else-insert targets have no primary key defined in the table definition |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_repl_hist_deposito | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
