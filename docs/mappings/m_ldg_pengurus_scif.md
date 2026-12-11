# Mapping `m_ldg_pengurus_scif`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_pengurus_scif |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/Supercif |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | **none** |
| Transformations | 2 |
| Target columns mapped | 24 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_PENGURUS_SCIF_STG[("Read_C_LDG_PENGURUS_SCIF_STG<br/>Source")]
  nWrite_C_LDG_PENGURUS_SCIF[["Write_C_LDG_PENGURUS_SCIF<br/>Target"]]
  nRead_C_LDG_PENGURUS_SCIF_STG --> nWrite_C_LDG_PENGURUS_SCIF
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_PENGURUS_SCIF | Target | `C_LDG_PENGURUS_SCIF` @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_PENGURUS_SCIF_STG | Source | `C_LDG_PENGURUS_SCIF_STG` @ Stg_Connection, 24 ports |

## Target `C_LDG_PENGURUS_SCIF`

DB columns: 24, mapped: 24, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_PENGURUS_SCIF_STG.LAST_UPDATE_DATE |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.CIF |  |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS_PENANGGUNGJAWAB | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.KOTA_PENGURUS_PENANGGUNGJAWAB |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.TEMPAT_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.JENIS_PEKERJAAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.KODE_POS_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.KELURAHAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | C_LDG_PENGURUS_SCIF_STG.PROVINSI_PENGURUS |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_PENGURUS_SCIF_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_PENGURUS_SCIF_STG.ROWID_CUSTOMER |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | C_LDG_PENGURUS_SCIF_STG.TGL_LAHIR_PENGURUS |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_PENGURUS_SCIF_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-25 | Low | Numeric/double port written to character column without explicit conversion |
| F-31 | Low | 20 landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_pengurus_scif | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
