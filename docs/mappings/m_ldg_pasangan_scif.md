# Mapping `m_ldg_pasangan_scif`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_pasangan_scif |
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
| Target columns mapped | 10 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_PASANGAN_SCIF_STG[("Read_C_LDG_PASANGAN_SCIF_STG<br/>Source")]
  nWrite_C_LDG_PASANGAN_SCIF[["Write_C_LDG_PASANGAN_SCIF<br/>Target"]]
  nRead_C_LDG_PASANGAN_SCIF_STG --> nWrite_C_LDG_PASANGAN_SCIF
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_PASANGAN_SCIF | Target | `C_LDG_PASANGAN_SCIF` @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_PASANGAN_SCIF_STG | Source | `C_LDG_PASANGAN_SCIF_STG` @ Stg_Connection, 10 ports |

## Target `C_LDG_PASANGAN_SCIF`

DB columns: 10, mapped: 10, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_PASANGAN_SCIF_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_PASANGAN_SCIF_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_PASANGAN_SCIF_STG.ROWID_CUSTOMER |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_PASANGAN_SCIF_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_PASANGAN_SCIF_STG.CIF |  |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | C_LDG_PASANGAN_SCIF_STG.NAMA_PASANGAN |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | C_LDG_PASANGAN_SCIF_STG.NOMOR_IDENTITAS_PASANGAN |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | C_LDG_PASANGAN_SCIF_STG.TANGGAL_LAHIR_PASANGAN |  |
| NAMA_PASANGAN_NO_TITLE | string(255) | nvarchar2(255) | C_LDG_PASANGAN_SCIF_STG.NAMA_PASANGAN_NO_TITLE |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_PASANGAN_SCIF_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-25 | Low | Numeric/double port written to character column without explicit conversion |
| F-31 | Low | 20 landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_pasangan_scif | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
