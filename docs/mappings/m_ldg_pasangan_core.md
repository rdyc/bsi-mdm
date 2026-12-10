# Mapping `m_ldg_pasangan_core`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_pasangan_core |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/Core |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec |
| Transformations | 2 |
| Target columns mapped | 10 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_PASANGAN_CORE_STG[("Read_C_LDG_PASANGAN_CORE_STG<br/>Source")]
  nWrite_C_LDG_PASANGAN_CORE[["Write_C_LDG_PASANGAN_CORE<br/>Target"]]
  nRead_C_LDG_PASANGAN_CORE_STG --> nWrite_C_LDG_PASANGAN_CORE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_PASANGAN_CORE | Target | 'C_LDG_PASANGAN_CORE' @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_PASANGAN_CORE_STG | Source | 'C_LDG_PASANGAN_CORE_STG' @ Stg_Connection, 10 ports |

## Target `C_LDG_PASANGAN_CORE`

DB columns: 10, mapped: 10, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_PASANGAN_CORE_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_PASANGAN_CORE_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_PASANGAN_CORE_STG.ROWID_CUSTOMER |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_PASANGAN_CORE_STG.CIF |  |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | C_LDG_PASANGAN_CORE_STG.NAMA_PASANGAN |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | C_LDG_PASANGAN_CORE_STG.TANGGAL_LAHIR_PASANGAN |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_PASANGAN_CORE_STG.SRC_SYSTEM |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | C_LDG_PASANGAN_CORE_STG.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN_NO_TITLE | string(255) | nvarchar2(255) | C_LDG_PASANGAN_CORE_STG.NAMA_PASANGAN_NO_TITLE |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_PASANGAN_CORE_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-21 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_pasangan_core | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
