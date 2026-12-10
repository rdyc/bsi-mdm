# Mapping `m_ldg_supercif_jfast`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_supercif_jfast |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/JFast |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |
| Transformations | 2 |
| Target columns mapped | 6 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_SUPERCIF_JFAST_STG[("Read_C_LDG_SUPERCIF_JFAST_STG<br/>Source")]
  nWrite_C_LDG_SUPERCIF_JFAST[["Write_C_LDG_SUPERCIF_JFAST<br/>Target"]]
  nRead_C_LDG_SUPERCIF_JFAST_STG --> nWrite_C_LDG_SUPERCIF_JFAST
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_LDG_SUPERCIF_JFAST_STG | Source | 'C_LDG_SUPERCIF_JFAST_STG' @ Stg_Connection, 7 ports |
| Write_C_LDG_SUPERCIF_JFAST | Target | 'C_LDG_SUPERCIF_JFAST' @ CMX_ORS; load=Normal; truncate |

## Target `C_LDG_SUPERCIF_JFAST`

DB columns: 6, mapped: 6, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_SUPERCIF_JFAST_STG.LAST_UPDATE_DATE |  |
| CIF_ID | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_JFAST_STG.CIF_ID |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_JFAST_STG.CIF |  |
| PEMBIAYAAN | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_JFAST_STG.PEMBIAYAAN |  |
| OPEN_DATE | date/time(29) | date(19) | C_LDG_SUPERCIF_JFAST_STG.OPEN_DATE |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_SUPERCIF_JFAST_STG.ROWID_OBJECT |  |

---
_MDM_BSI-MAP-m_ldg_supercif_jfast | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
