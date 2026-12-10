# Mapping `m_ds_cif_dup`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_cif_dup |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (core-banking DWH clone) |
| Run by workflow(s) | wf_p_clone_cif_dup |
| Transformations | 2 |
| Target columns mapped | 4 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_DS_CIF_DUP_SINGLE[("Read_DS_CIF_DUP_SINGLE<br/>Source")]
  nWrite_DS_CIF_DUP_CLONE[["Write_DS_CIF_DUP_CLONE<br/>Target"]]
  nRead_DS_CIF_DUP_SINGLE --> nWrite_DS_CIF_DUP_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DS_CIF_DUP_SINGLE | Source | 'DS_CIF_DUP_SINGLE' @ DWH, 4 ports |
| Write_DS_CIF_DUP_CLONE | Target | 'DS_CIF_DUP1' @ Stg_Connection; load=Normal; truncate |

## Target `DS_CIF_DUP1`

DB columns: 4, mapped: 4, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| AS_OF_DT | date/time(29) | date(19) | DS_CIF_DUP_SINGLE.AS_OF_DT |  |
| CO_CODE | string(255) | varchar2(255) | DS_CIF_DUP_SINGLE.CO_CODE |  |
| RECID | string(255) | varchar2(255) | DS_CIF_DUP_SINGLE.SUPERCIF_NO |  |
| CIF_ANAK | string(255) | varchar2(255) | DS_CIF_DUP_SINGLE.CIF_NO |  |

---
_MDM_BSI-MAP-m_ds_cif_dup | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
