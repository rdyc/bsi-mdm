# Mapping `m_ldg_beneficial_nos`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_beneficial_nos |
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
| Target columns mapped | 22 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_BENEFICIAL_NOS_STG[("Read_C_LDG_BENEFICIAL_NOS_STG<br/>Source")]
  nWrite_C_LDG_BENEFICIAL_NOS[["Write_C_LDG_BENEFICIAL_NOS<br/>Target"]]
  nRead_C_LDG_BENEFICIAL_NOS_STG --> nWrite_C_LDG_BENEFICIAL_NOS
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_LDG_BENEFICIAL_NOS_STG | Source | 'C_LDG_BENEFICIAL_NOS_STG' @ Stg_Connection, 23 ports |
| Write_C_LDG_BENEFICIAL_NOS | Target | 'C_LDG_BENEFICIAL_NOS' @ CMX_ORS; load=Normal; truncate |

## Target `C_LDG_BENEFICIAL_NOS`

DB columns: 23, mapped: 22, primary key: **none defined**

**Unmapped DB columns:** ALAMAT_TEMPAT_KERJA_BO_

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_BENEFICIAL_NOS_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_BENEFICIAL_NOS_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_BENEFICIAL_NOS_STG.ROWID_CUSTOMER |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.CIF |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | C_LDG_BENEFICIAL_NOS_STG.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | C_LDG_BENEFICIAL_NOS_STG.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.NO_TELP_SELULER_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.STATUS_PERNIKAHAN_BO |  |
| NO_TELP_1 | string(255) | nvarchar2(255) | C_LDG_BENEFICIAL_NOS_STG.NO_TELP_1 |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_BENEFICIAL_NOS_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-21 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_beneficial_nos | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
