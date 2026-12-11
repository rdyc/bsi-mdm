# Mapping `m_ldg_pengurus_tabungan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_pengurus_tabungan |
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
| Target columns mapped | 24 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_PENGURUS_TABGIRO_STG[("Read_C_LDG_PENGURUS_TABGIRO_STG<br/>Source")]
  nWrite_C_LDG_PENGURUS_TABGIRO[["Write_C_LDG_PENGURUS_TABGIRO<br/>Target"]]
  nRead_C_LDG_PENGURUS_TABGIRO_STG --> nWrite_C_LDG_PENGURUS_TABGIRO
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_PENGURUS_TABGIRO | Target | `C_LDG_PENGURUS_TABGIRO` @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_PENGURUS_TABGIRO_STG | Source | `C_LDG_PENGURUS_TABGIRO_STG` @ Stg_Connection, 24 ports |

## Target `C_LDG_PENGURUS_TABGIRO`

DB columns: 24, mapped: 24, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_PENGURUS_TABGIRO_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_PENGURUS_TABGIRO_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_PENGURUS_TABGIRO_STG.ROWID_CUSTOMER |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.CIF |  |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.NAMA_PENGURUS |  |
| NO_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.NO_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.TEMPAT_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_TABGIRO_STG.KODE_POS_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | C_LDG_PENGURUS_TABGIRO_STG.TGL_LAHIR_PENGURUS |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_PENGURUS_TABGIRO_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-25 | Low | Numeric/double port written to character column without explicit conversion |
| F-31 | Low | 20 landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_pengurus_tabungan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
