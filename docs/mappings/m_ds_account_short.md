# Mapping `m_ds_account_short`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_account_short |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (core-banking DWH clone) |
| Run by workflow(s) | wf_p_clone_account_short |
| Transformations | 2 |
| Target columns mapped | 6 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_DS_ACCOUNT_SHORT[("Read_DS_ACCOUNT_SHORT<br/>Source")]
  nWrite_DS_ACCOUNT_SHORT_CLONE[["Write_DS_ACCOUNT_SHORT_CLONE<br/>Target"]]
  nRead_DS_ACCOUNT_SHORT --> nWrite_DS_ACCOUNT_SHORT_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DS_ACCOUNT_SHORT | Source | `DS_ACCOUNT_SHORT` @ DWH, 63 ports |
| Write_DS_ACCOUNT_SHORT_CLONE | Target | `VW_DS_ACCOUNT_SHORT_CLONE` @ Stg_Connection; load=Normal; truncate |

## Target `VW_DS_ACCOUNT_SHORT_CLONE`

DB columns: 6, mapped: 6, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| AS_OF_DT | date/time(29) | timestamp(26) | DS_ACCOUNT_SHORT.AS_OF_DT |  |
| RECID | string(255) | varchar2(255) | DS_ACCOUNT_SHORT.RECID |  |
| CUSTOMER | string(255) | varchar2(255) | DS_ACCOUNT_SHORT.CUSTOMER |  |
| CATEGORY | string(255) | varchar2(255) | DS_ACCOUNT_SHORT.CATEGORY |  |
| OPENING_DATE | string(255) | varchar2(255) | DS_ACCOUNT_SHORT.OPENING_DATE |  |
| DATE_TIME | string(255) | varchar2(255) | DS_ACCOUNT_SHORT.DATE_TIME |  |

---
_MDM_BSI-MAP-m_ds_account_short | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
