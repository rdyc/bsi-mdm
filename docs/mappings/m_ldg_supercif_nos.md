# Mapping `m_ldg_supercif_nos`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_supercif_nos |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/Nos |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec |
| Transformations | 2 |
| Target columns mapped | 6 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_SUPERCIF_NOS_STG[("Read_C_LDG_SUPERCIF_NOS_STG<br/>Source")]
  nWrite_C_LDG_SUPERCIF_NOS[["Write_C_LDG_SUPERCIF_NOS<br/>Target"]]
  nRead_C_LDG_SUPERCIF_NOS_STG --> nWrite_C_LDG_SUPERCIF_NOS
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_LDG_SUPERCIF_NOS_STG | Source | 'C_LDG_SUPERCIF_NOS_STG' @ Stg_Connection, 7 ports |
| Write_C_LDG_SUPERCIF_NOS | Target | 'C_LDG_SUPERCIF_NOS' @ CMX_ORS; load=Normal; truncate |

## Target `C_LDG_SUPERCIF_NOS`

DB columns: 6, mapped: 6, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_SUPERCIF_NOS_STG.LAST_UPDATE_DATE |  |
| CIF_ID | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_NOS_STG.CIF_ID |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_NOS_STG.CIF |  |
| PEMBIAYAAN | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_NOS_STG.PEMBIAYAAN |  |
| OPEN_DATE | date/time(29) | date(19) | C_LDG_SUPERCIF_NOS_STG.OPEN_DATE |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_SUPERCIF_NOS_STG.ROWID_OBJECT |  |

---
_MDM_BSI-MAP-m_ldg_supercif_nos | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
