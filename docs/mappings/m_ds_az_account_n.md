# Mapping `m_ds_az_account_n`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_az_account_n |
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
| Run by workflow(s) | wf_p_clone_az_account_n |
| Transformations | 2 |
| Target columns mapped | 6 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_DS_AZ_ACCOUNT_N[("Read_DS_AZ_ACCOUNT_N<br/>Source")]
  nWrite_DS_AZ_ACCOUNT_N_CLONE[["Write_DS_AZ_ACCOUNT_N_CLONE<br/>Target"]]
  nRead_DS_AZ_ACCOUNT_N --> nWrite_DS_AZ_ACCOUNT_N_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DS_AZ_ACCOUNT_N | Source | `DS_AZ_ACCOUNT_N` @ DWH, 46 ports |
| Write_DS_AZ_ACCOUNT_N_CLONE | Target | `DS_AZ_ACCOUNT_N_CLONE` @ Stg_Connection; load=Normal; truncate |

## Target `DS_AZ_ACCOUNT_N_CLONE`

DB columns: 6, mapped: 6, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| VALUE_DATE | string(64) | varchar2(64) | DS_AZ_ACCOUNT_N.VALUE_DATE |  |
| AS_OF_DT | date/time(29) | date(19) | DS_AZ_ACCOUNT_N.AS_OF_DT |  |
| DATE_TIME | string(64) | varchar2(64) | DS_AZ_ACCOUNT_N.DATE_TIME |  |
| RECID | string(255) | varchar2(255) | DS_AZ_ACCOUNT_N.ACCOUNT_NUMBER |  |
| CIF | string(255) | varchar2(255) | DS_AZ_ACCOUNT_N.CUSTOMER |  |
| CATEGORY | string(255) | varchar2(255) | DS_AZ_ACCOUNT_N.CATEGORY |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-12 | Medium | Source precision larger than target column precision (possible truncation) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ds_az_account_n | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
