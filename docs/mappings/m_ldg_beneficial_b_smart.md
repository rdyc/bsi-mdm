# Mapping `m_ldg_beneficial_b_smart`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_beneficial_b_smart |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/B_Smart |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |
| Transformations | 2 |
| Target columns mapped | 23 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_BENEFICIAL_B_SMART_STG[("Read_C_LDG_BENEFICIAL_B_SMART_STG<br/>Source")]
  nWrite_C_LDG_BENEFICIAL_B_SMART[["Write_C_LDG_BENEFICIAL_B_SMART<br/>Target"]]
  nRead_C_LDG_BENEFICIAL_B_SMART_STG --> nWrite_C_LDG_BENEFICIAL_B_SMART
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_LDG_BENEFICIAL_B_SMART_STG | Source | 'C_LDG_BENEFICIAL_B_SMART_STG' @ Stg_Connection, 23 ports |
| Write_C_LDG_BENEFICIAL_B_SMART | Target | 'C_LDG_BENEFICIAL_B_SMART' @ CMX_ORS; load=Normal; truncate |

## Target `C_LDG_BENEFICIAL_B_SMART`

DB columns: 23, mapped: 23, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_BENEFICIAL_B_SMART_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_BENEFICIAL_B_SMART_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_BENEFICIAL_B_SMART_STG.ROWID_CUSTOMER |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.CIF |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | C_LDG_BENEFICIAL_B_SMART_STG.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | C_LDG_BENEFICIAL_B_SMART_STG.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.STATUS_PERNIKAHAN_BO |  |
| NO_TELP_1 | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_B_SMART_STG.NO_TELP_1 |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_BENEFICIAL_B_SMART_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-21 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_beneficial_b_smart | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
