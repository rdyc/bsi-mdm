# Mapping `m_ldg_perusahaan_tabungan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_perusahaan_tabungan |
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
| Run by workflow(s) | **none** |
| Transformations | 2 |
| Target columns mapped | 16 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_PERUSAHAAN_TABGIRO_STG[("Read_C_LDG_PERUSAHAAN_TABGIRO_STG<br/>Source")]
  nWrite_C_LDG_PERUSAHAAN_TABGIRO[["Write_C_LDG_PERUSAHAAN_TABGIRO<br/>Target"]]
  nRead_C_LDG_PERUSAHAAN_TABGIRO_STG --> nWrite_C_LDG_PERUSAHAAN_TABGIRO
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_PERUSAHAAN_TABGIRO | Target | `C_LDG_PERUSAHAAN_TABGIRO` @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_PERUSAHAAN_TABGIRO_STG | Source | `C_LDG_PERUSAHAAN_TABGIRO_STG` @ Stg_Connection, 16 ports |

## Target `C_LDG_PERUSAHAAN_TABGIRO`

DB columns: 16, mapped: 16, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_PERUSAHAAN_TABGIRO_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_PERUSAHAAN_TABGIRO_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_PERUSAHAAN_TABGIRO_STG.ROWID_CUSTOMER |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.CIF |  |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.NAMA_PERUSAHAAN_1 |  |
| NO_AKTA | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.NO_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | C_LDG_PERUSAHAAN_TABGIRO_STG.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.NO_TELP_KANTOR |  |
| NO_TELP_1_KANTOR | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.NO_TELP_1_KANTOR |  |
| BIDANG_USAHA | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.BIDANG_USAHA |  |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.BENTUK_BADAN_USAHA |  |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | C_LDG_PERUSAHAAN_TABGIRO_STG.TEMPAT_PENDIRIAN |  |
| TGL_AKTA | date/time(29) | date(19) | C_LDG_PERUSAHAAN_TABGIRO_STG.TGL_AKTA |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_PERUSAHAAN_TABGIRO_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-25 | Low | Numeric/double port written to character column without explicit conversion |
| F-31 | Low | 20 landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_perusahaan_tabungan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
