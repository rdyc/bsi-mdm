# Mapping `m_ldg_customer_b_smart`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_customer_b_smart |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/B_Smart |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |
| Transformations | 2 |
| Target columns mapped | 61 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_CUSTOMER_B_SMART_STG[("Read_C_LDG_CUSTOMER_B_SMART_STG<br/>Source")]
  nWrite_C_LDG_CUSTOMER_B_SMART[["Write_C_LDG_CUSTOMER_B_SMART<br/>Target"]]
  nRead_C_LDG_CUSTOMER_B_SMART_STG --> nWrite_C_LDG_CUSTOMER_B_SMART
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_LDG_CUSTOMER_B_SMART_STG | Source | `C_LDG_CUSTOMER_B_SMART_STG` @ Stg_Connection, 61 ports |
| Write_C_LDG_CUSTOMER_B_SMART | Target | `C_LDG_CUSTOMER_B_SMART` @ CMX_ORS; load=Normal; truncate |

## Target `C_LDG_CUSTOMER_B_SMART`

DB columns: 63, mapped: 61, primary key: **none defined**

**Unmapped DB columns:** GELAR_DEPAN, GELAR_BELAKANG

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_CUSTOMER_B_SMART_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_CUSTOMER_B_SMART_STG.ROWID_OBJECT |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_CUSTOMER_B_SMART_STG.ROWID_CUSTOMER |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.SRC_SYSTEM |  |
| CIF_ID | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.CIF_ID |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.CIF |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NAMA_IDENTITAS |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NAMA_LENGKAP |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.WARGA_NEGARA |  |
| ALAMAT | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.ALAMAT |  |
| RT_RW | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.RT_RW |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.KECAMATAN |  |
| PROVINSI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.PROVINSI |  |
| KABUPATEN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.KABUPATEN |  |
| KODE_POS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.KODE_POS |  |
| NEGARA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NEGARA |  |
| NEGARA_1 | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NEGARA_1 |  |
| NPWP | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NPWP |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.JUMLAH_SUMBER_DANA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.GOL_NASABAH_LBUS |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.RISK_PROFILE |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.TIPE_NASABAH |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | C_LDG_CUSTOMER_B_SMART_STG.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.JENIS_KELAMIN |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.PENDIDIKAN |  |
| AGAMA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.AGAMA |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NAMA_IBU_KANDUNG |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.JENIS_IDENTITAS |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NOMOR_IDENTITAS |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | C_LDG_CUSTOMER_B_SMART_STG.TGL_EXPIRED_ID |  |
| BIDANG_USAHA_CUST | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.BIDANG_USAHA_CUST |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.JENIS_PEKERJAAN |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.STATUS_PEKERJAAN |  |
| TANGGAL_CIF | date/time(29) | date(19) | C_LDG_CUSTOMER_B_SMART_STG.TANGGAL_CIF |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.ACCOUNT_OFFICER |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.CABANG_STAFF_BEKERJA |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.ALAMAT_PERUSAHAAN |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.BAHASA_YANG_DIGUNAKAN |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.KODE_CABANG |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.JUMLAH_TANGGUNGAN |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | C_LDG_CUSTOMER_B_SMART_STG.TGL_BERAKHIR_LEGALITAS |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.FLAG_PAJAK |  |
| PRIORITY | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.PRIORITY |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.GOLONGAN_NASABAH_SID |  |
| PENDUDUK | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.PENDUDUK |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_B_SMART_STG.NAMA_IBU_KANDUNG_NO_TITLE |  |
| IS_FINANCING | string(1) | char(1) | C_LDG_CUSTOMER_B_SMART_STG.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | C_LDG_CUSTOMER_B_SMART_STG.DATE_OF_FINANCING |  |
| OPEN_DATE_DEPOSITO | date/time(29) | date(19) | C_LDG_CUSTOMER_B_SMART_STG.OPEN_DATE_DEPOSITO |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_CUSTOMER_B_SMART_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-02 | High | Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables |
| F-25 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_customer_b_smart | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
