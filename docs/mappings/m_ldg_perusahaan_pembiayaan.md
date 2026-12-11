# Mapping `m_ldg_perusahaan_pembiayaan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_perusahaan_pembiayaan |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/Pembiayaan |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | **none** |
| Transformations | 2 |
| Target columns mapped | 16 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_PERUSAHAAN_PMBYN_STG[("Read_C_LDG_PERUSAHAAN_PMBYN_STG<br/>Source")]
  nWrite_C_LDG_PERUSAHAAN_PMBYN[["Write_C_LDG_PERUSAHAAN_PMBYN<br/>Target"]]
  nRead_C_LDG_PERUSAHAAN_PMBYN_STG --> nWrite_C_LDG_PERUSAHAAN_PMBYN
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_LDG_PERUSAHAAN_PMBYN_STG | Source | `C_LDG_PERUSAHAAN_PMBYN_STG` @ Stg_Connection, 16 ports |
| Write_C_LDG_PERUSAHAAN_PMBYN | Target | `C_LDG_PERUSAHAAN_PMBYN` @ CMX_ORS; load=Normal; truncate |

## Target `C_LDG_PERUSAHAAN_PMBYN`

DB columns: 16, mapped: 16, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_PERUSAHAAN_PMBYN_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_PERUSAHAAN_PMBYN_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_PERUSAHAAN_PMBYN_STG.ROWID_CUSTOMER |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.CIF |  |
| NO_AKTA | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.NO_AKTA |  |
| TGL_AKTA | date/time(29) | date(19) | C_LDG_PERUSAHAAN_PMBYN_STG.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | C_LDG_PERUSAHAAN_PMBYN_STG.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.NO_TELP_KANTOR |  |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.BENTUK_BADAN_USAHA |  |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.TEMPAT_PENDIRIAN |  |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.NAMA_PERUSAHAAN_1 |  |
| NO_TELP_1_KANTOR | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.NO_TELP_1_KANTOR |  |
| BIDANG_USAHA | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_PMBYN_STG.BIDANG_USAHA |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_PERUSAHAAN_PMBYN_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-25 | Low | Numeric/double port written to character column without explicit conversion |
| F-31 | Low | 20 landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_perusahaan_pembiayaan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
