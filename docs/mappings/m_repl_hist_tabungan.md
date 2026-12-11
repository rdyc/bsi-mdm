# Mapping `m_repl_hist_tabungan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_repl_hist_tabungan |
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
| Run by workflow(s) | **none** |
| Transformations | 3 |
| Target columns mapped | 5 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_REPL_TAB_ACCOUNT[("Read_REPL_TAB_ACCOUNT<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_HIST_TAB_ACCOUNT[["Write_HIST_TAB_ACCOUNT<br/>Target"]]
  nRead_REPL_TAB_ACCOUNT --> nUpdate_Strategy
  nUpdate_Strategy --> nWrite_HIST_TAB_ACCOUNT
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_REPL_TAB_ACCOUNT | Source | `REPL_TAB_ACCOUNT` @ Stg_Connection, 18 ports |
| Write_HIST_TAB_ACCOUNT | Target | `HIST_TAB_ACCOUNT` @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | `IIF(ISNULL(CIF), DD_INSERT, DD_UPDATE)` |

## Target `HIST_TAB_ACCOUNT`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | REPL_TAB_ACCOUNT.CIF |  |
| IS_FINANCING | string(2) | varchar2(2) | REPL_TAB_ACCOUNT.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | REPL_TAB_ACCOUNT.DATE_OF_FINANCING |  |
| DATE_OPEN_DEPOSITO | date/time(29) | date(19) | REPL_TAB_ACCOUNT.DATE_OPEN_DEPOSITO |  |
| DATE_OPEN_CIF | date/time(29) | date(19) | REPL_TAB_ACCOUNT.DATE_OPEN_CIF |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-15 | Medium | Update-else-insert targets have no primary key defined in the table definition |
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_repl_hist_tabungan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
