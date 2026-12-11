# Mapping `m_call_sp_archive_customer_hist_delete`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_call_sp_archive_customer_hist_delete |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 2 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_DUMMY_SOURCE[("Read_DUMMY_SOURCE<br/>Source")]
  nWrite_DUMMY_TARGET_CMX_ORS[["Write_DUMMY_TARGET_CMX_ORS<br/>Target"]]
  nRead_DUMMY_SOURCE --> nWrite_DUMMY_TARGET_CMX_ORS
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DUMMY_SOURCE | Source | `DUMMY_SOURCE` @ Stg_Connection, 1 ports |
| Write_DUMMY_TARGET_CMX_ORS | Target | `DUMMY_TARGET_CMX_ORS` @ CMX_ORS; load=Normal; truncate; preSQL `CALL SP_ARCHIVE_CUSTOMER_HIST_DELETE()` |

## Target `DUMMY_TARGET_CMX_ORS`

DB columns: 1, mapped: 1, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(255) | nvarchar2(255) | DUMMY_SOURCE.ID |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_call_sp_archive_customer_hist_delete | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
