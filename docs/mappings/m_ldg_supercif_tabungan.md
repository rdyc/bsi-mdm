# Mapping `m_ldg_supercif_tabungan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_supercif_tabungan |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/Tabungan |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | wf_ldg_pt_dq_mdm |
| Transformations | 2 |
| Target columns mapped | 6 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_SUPERCIF_TABGIRO_STG[("Read_C_LDG_SUPERCIF_TABGIRO_STG<br/>Source")]
  nWrite_C_LDG_SUPERCIF_TABGIRO[["Write_C_LDG_SUPERCIF_TABGIRO<br/>Target"]]
  nRead_C_LDG_SUPERCIF_TABGIRO_STG --> nWrite_C_LDG_SUPERCIF_TABGIRO
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_SUPERCIF_TABGIRO | Target | `C_LDG_SUPERCIF_TABGIRO` @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_SUPERCIF_TABGIRO_STG | Source | `C_LDG_SUPERCIF_TABGIRO_STG` @ Stg_Connection, 7 ports |

## Target `C_LDG_SUPERCIF_TABGIRO`

DB columns: 6, mapped: 6, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_SUPERCIF_TABGIRO_STG.LAST_UPDATE_DATE |  |
| CIF_ID | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_TABGIRO_STG.CIF_ID |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_TABGIRO_STG.CIF |  |
| PEMBIAYAAN | string(255) | nvarchar2(255) | C_LDG_SUPERCIF_TABGIRO_STG.PEMBIAYAAN |  |
| OPEN_DATE | date/time(29) | date(19) | C_LDG_SUPERCIF_TABGIRO_STG.OPEN_DATE |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_SUPERCIF_TABGIRO_STG.ROWID_OBJECT |  |

---
_MDM_BSI-MAP-m_ldg_supercif_tabungan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
