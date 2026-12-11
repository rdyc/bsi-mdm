# Mapping `m_cust_all_to_ldg_supercif`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_cust_all_to_ldg_supercif |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing |
| Layer | L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) |
| Run by workflow(s) | wf_cust_all_to_ldg, wf_recover_supercif |
| Transformations | 4 |
| Target columns mapped | 67 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_CUSTOMER_ALL[("Read_CUSTOMER_ALL<br/>Source")]
  nWrite_C_LDG_CUSTOMER_SCIF_STG2[["Write_C_LDG_CUSTOMER_SCIF_STG2<br/>Target"]]
  nWrite_C_LDG_SUPERCIF_SCIF_STG[["Write_C_LDG_SUPERCIF_SCIF_STG<br/>Target"]]
  nExpression --> nWrite_C_LDG_CUSTOMER_SCIF_STG2
  nExpression --> nWrite_C_LDG_SUPERCIF_SCIF_STG
  nRead_CUSTOMER_ALL --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_CUSTOMER_ALL | Source | `CUSTOMER_ALL` @ Stg_Connection, 115 ports; filter `"CUSTOMER_ALL"."SRC_SYSTEM"='SUPERCIF'` |
| Expression | Expression | 2 output expressions |
| Write_C_LDG_SUPERCIF_SCIF_STG | Target | `C_LDG_SUPERCIF_SCIF_STG` @ Stg_Connection; load=Normal; truncate |
| Write_C_LDG_CUSTOMER_SCIF_STG2 | Target | `C_LDG_CUSTOMER_SCIF_STG2` @ Stg_Connection; load=Normal; truncate |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | CIF_ID | string(255) | `CIF_ID` |
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |

## Target `C_LDG_SUPERCIF_SCIF_STG`

DB columns: 7, mapped: 5, primary key: **none defined**

**Unmapped DB columns:** ROWID_OBJECT (NOT NULL), OPEN_DATE

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | CUSTOMER_ALL.LAST_UPDATE_DATE |  |
| CIF | string(255) | nvarchar2(255) | CUSTOMER_ALL.CIF |  |
| CIF_ID | string(255) | nvarchar2(255) | CUSTOMER_ALL.CIF_ID | Expression.CIF_ID = CIF_ID |
| PEMBIAYAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.IS_FINANCING |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |

## Target `C_LDG_CUSTOMER_SCIF_STG2`

DB columns: 70, mapped: 62, primary key: **none defined**

**Unmapped DB columns:** JALAN_DQ, RT_DQ, RW_DQ, DESA_KELURAHAN_DQ, KECAMATAN_DQ, PROVINSI_DQ, KODE_POS_DQ, ROWID_OBJECT (NOT NULL)

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | CUSTOMER_ALL.LAST_UPDATE_DATE |  |
| CIF | string(255) | nvarchar2(255) | CUSTOMER_ALL.CIF |  |
| PRIORITY | string(255) | nvarchar2(255) | CUSTOMER_ALL.PRIORITY |  |
| ALAMAT | string(255) | nvarchar2(255) | CUSTOMER_ALL.ALAMAT |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.KECAMATAN |  |
| PROVINSI | string(255) | nvarchar2(255) | CUSTOMER_ALL.PROVINSI |  |
| KABUPATEN | string(255) | nvarchar2(255) | CUSTOMER_ALL.KABUPATEN |  |
| KODE_POS | string(255) | nvarchar2(255) | CUSTOMER_ALL.KODE_POS |  |
| NEGARA | string(255) | nvarchar2(255) | CUSTOMER_ALL.NEGARA |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | CUSTOMER_ALL.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | CUSTOMER_ALL.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | CUSTOMER_ALL.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | CUSTOMER_ALL.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_KELAMIN |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_PEKERJAAN |  |
| NPWP | string(255) | nvarchar2(255) | CUSTOMER_ALL.NPWP |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | CUSTOMER_ALL.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.ALAMAT_PERUSAHAAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_IDENTITAS |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_LENGKAP |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | CUSTOMER_ALL.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | nvarchar2(255) | CUSTOMER_ALL.NEGARA_1 |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL.TIPE_NASABAH |  |
| BIDANG_USAHA_CUST | string(255) | nvarchar2(255) | CUSTOMER_ALL.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | CUSTOMER_ALL.TGL_EXPIRED_ID |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | CUSTOMER_ALL.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | nvarchar2(255) | CUSTOMER_ALL.AGAMA |  |
| RT_RW | string(255) | nvarchar2(255) | CUSTOMER_ALL.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | CUSTOMER_ALL.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | CUSTOMER_ALL.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | date(19) | CUSTOMER_ALL.TANGGAL_CIF |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | CUSTOMER_ALL.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | CUSTOMER_ALL.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | nvarchar2(255) | CUSTOMER_ALL.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | CUSTOMER_ALL.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | CUSTOMER_ALL.FLAG_PAJAK |  |
| SRC_SYSTEM | string(255) | varchar2(255) | CUSTOMER_ALL.SRC_SYSTEM |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_IBU_KANDUNG_NO_TITLE |  |
| CIF_ID | string(255) | nvarchar2(255) | CUSTOMER_ALL.CIF_ID | Expression.CIF_ID = CIF_ID |
| IS_FINANCING | string(1) | char(1) | CUSTOMER_ALL.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | CUSTOMER_ALL.DATE_OF_FINANCING |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| MAINCUS | string(255) | varchar2(255) | CUSTOMER_ALL.MAINCUS |  |
| NO_HP_UTAMA | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_TLP_HP |  |
| ROWID_CUSTOMER | string(14) | char(14) | CUSTOMER_ALL.ROWID_OBJECT |  |
| OPEN_DATE_DEPOSITO | date/time(29) | date(19) | CUSTOMER_ALL.DATE_OPEN_DEPOSITO |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-10 | Medium | NOT NULL ROWID_OBJECT is not mapped in 79 targets (94 mapping/target pairs) |
| F-12 | Medium | Source precision larger than target column precision (possible truncation) |
| F-25 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_cust_all_to_ldg_supercif | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
