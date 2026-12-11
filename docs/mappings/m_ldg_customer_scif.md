# Mapping `m_ldg_customer_scif`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_customer_scif |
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
| Run by workflow(s) | wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec |
| Transformations | 2 |
| Target columns mapped | 70 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_CUSTOMER_SCIF_STG2[("Read_C_LDG_CUSTOMER_SCIF_STG2<br/>Source")]
  nWrite_C_LDG_CUSTOMER_SCIF1[["Write_C_LDG_CUSTOMER_SCIF1<br/>Target"]]
  nRead_C_LDG_CUSTOMER_SCIF_STG2 --> nWrite_C_LDG_CUSTOMER_SCIF1
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_CUSTOMER_SCIF1 | Target | `C_LDG_CUSTOMER_SCIF1` @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_CUSTOMER_SCIF_STG2 | Source | `C_LDG_CUSTOMER_SCIF_STG2` @ Stg_Connection, 70 ports |

## Target `C_LDG_CUSTOMER_SCIF1`

DB columns: 73, mapped: 70, primary key: **none defined**

**Unmapped DB columns:** GELAR_DEPAN, GELAR_BELAKANG, HUBUNGAN_NASABAH

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_CUSTOMER_SCIF_STG2.LAST_UPDATE_DATE |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.CIF |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NAMA_LENGKAP |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.WARGA_NEGARA |  |
| NPWP | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NPWP |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.SUMBER_DANA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.GOL_NASABAH_LBUS |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.JENIS_PEKERJAAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NAMA_IDENTITAS |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | C_LDG_CUSTOMER_SCIF_STG2.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.JENIS_KELAMIN |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.PENDIDIKAN |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NAMA_IBU_KANDUNG |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.JENIS_IDENTITAS |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NOMOR_IDENTITAS |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | C_LDG_CUSTOMER_SCIF_STG2.TGL_EXPIRED_ID |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NAMA_INSTANSI |  |
| KODE_POS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.KODE_POS |  |
| ALAMAT | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.ALAMAT |  |
| PRIORITY | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.PRIORITY |  |
| KECAMATAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.KECAMATAN |  |
| NEGARA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NEGARA |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.DESA_KELURAHAN |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.JUMLAH_TANGGUNGAN |  |
| PROVINSI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.PROVINSI |  |
| AGAMA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.AGAMA |  |
| NO_HP_UTAMA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NO_HP_UTAMA |  |
| JALAN_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.JALAN_DQ |  |
| RT_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.RT_DQ |  |
| RW_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.RW_DQ |  |
| DESA_KELURAHAN_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.DESA_KELURAHAN_DQ |  |
| KECAMATAN_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.KECAMATAN_DQ |  |
| PROVINSI_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.PROVINSI_DQ |  |
| KODE_POS_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.KODE_POS_DQ |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_CUSTOMER_SCIF_STG2.ROWID_OBJECT |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.JUMLAH_SUMBER_DANA |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_CUSTOMER_SCIF_STG2.ROWID_CUSTOMER |  |
| CIF_ID | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.CIF_ID |  |
| RT_RW | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.RT_RW |  |
| NEGARA_1 | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NEGARA_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.GOLONGAN_NASABAH_SID |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.RISK_PROFILE |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.TIPE_NASABAH |  |
| BIDANG_USAHA_CUST | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.BIDANG_USAHA_CUST |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.STATUS_PEKERJAAN |  |
| TANGGAL_CIF | date/time(29) | date(19) | C_LDG_CUSTOMER_SCIF_STG2.TANGGAL_CIF |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.ACCOUNT_OFFICER |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.CABANG_STAFF_BEKERJA |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.ALAMAT_PERUSAHAAN |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.BAHASA_YANG_DIGUNAKAN |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.KODE_CABANG |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | C_LDG_CUSTOMER_SCIF_STG2.TGL_BERAKHIR_LEGALITAS |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.FLAG_PAJAK |  |
| KABUPATEN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.KABUPATEN |  |
| PENDUDUK | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.PENDUDUK |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.NAMA_IBU_KANDUNG_NO_TITLE |  |
| IS_FINANCING | string(1) | char(1) | C_LDG_CUSTOMER_SCIF_STG2.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | C_LDG_CUSTOMER_SCIF_STG2.DATE_OF_FINANCING |  |
| OPEN_DATE_DEPOSITO | date/time(29) | date(19) | C_LDG_CUSTOMER_SCIF_STG2.OPEN_DATE_DEPOSITO |  |
| MAINCUS | string(255) | varchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.MAINCUS |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_SCIF_STG2.SRC_SYSTEM |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_CUSTOMER_SCIF_STG2.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-02 | High | Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables |
| F-25 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_customer_scif | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
