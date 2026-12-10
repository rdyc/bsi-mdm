# Mapping `m_ldg_customer_pembiayaan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ldg_customer_pembiayaan |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing/Pembiayaan |
| Layer | L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) |
| Run by workflow(s) | wf_ldg_pt_dq_mdm |
| Transformations | 2 |
| Target columns mapped | 70 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_LDG_CUSTOMER_PMBYN_STG[("Read_C_LDG_CUSTOMER_PMBYN_STG<br/>Source")]
  nWrite_C_LDG_CUSTOMER_PMBYN[["Write_C_LDG_CUSTOMER_PMBYN<br/>Target"]]
  nRead_C_LDG_CUSTOMER_PMBYN_STG --> nWrite_C_LDG_CUSTOMER_PMBYN
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_C_LDG_CUSTOMER_PMBYN | Target | 'C_LDG_CUSTOMER_PMBYN' @ CMX_ORS; load=Normal; truncate |
| Read_C_LDG_CUSTOMER_PMBYN_STG | Source | 'C_LDG_CUSTOMER_PMBYN_STG' @ Stg_Connection, 70 ports |

## Target `C_LDG_CUSTOMER_PMBYN`

DB columns: 72, mapped: 70, primary key: **none defined**

**Unmapped DB columns:** GELAR_DEPAN, GELAR_BELAKANG

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_LDG_CUSTOMER_PMBYN_STG.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | string(14) | char(14) | C_LDG_CUSTOMER_PMBYN_STG.ROWID_OBJECT |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.SRC_SYSTEM |  |
| CIF | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.CIF |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NAMA_LENGKAP |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.WARGA_NEGARA |  |
| NPWP | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NPWP |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.JUMLAH_SUMBER_DANA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.GOL_NASABAH_LBUS |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.JENIS_PEKERJAAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NAMA_IDENTITAS |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | C_LDG_CUSTOMER_PMBYN_STG.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.JENIS_KELAMIN |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.PENDIDIKAN |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NAMA_IBU_KANDUNG |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.JENIS_IDENTITAS |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NOMOR_IDENTITAS |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | C_LDG_CUSTOMER_PMBYN_STG.TGL_EXPIRED_ID |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NAMA_INSTANSI |  |
| KODE_POS | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KODE_POS |  |
| ALAMAT | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.ALAMAT |  |
| PRIORITY | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.PRIORITY |  |
| KECAMATAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KECAMATAN |  |
| NEGARA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NEGARA |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.DESA_KELURAHAN |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.JUMLAH_TANGGUNGAN |  |
| PROVINSI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.PROVINSI |  |
| AGAMA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.AGAMA |  |
| NO_HP_UTAMA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NO_HP_UTAMA |  |
| JALAN_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.JALAN_DQ |  |
| RT_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.RT_DQ |  |
| RW_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.RW_DQ |  |
| DESA_KELURAHAN_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.DESA_KELURAHAN_DQ |  |
| KECAMATAN_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KECAMATAN_DQ |  |
| KOTA_KABUPATEN_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KOTA_KABUPATEN_DQ |  |
| PROVINSI_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.PROVINSI_DQ |  |
| KODE_POS_DQ | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KODE_POS_DQ |  |
| ROWID_CUSTOMER | string(14) | char(14) | C_LDG_CUSTOMER_PMBYN_STG.ROWID_CUSTOMER |  |
| CIF_ID | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.CIF_ID |  |
| RT_RW | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.RT_RW |  |
| NEGARA_1 | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NEGARA_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.GOLONGAN_NASABAH_SID |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.RISK_PROFILE |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.TIPE_NASABAH |  |
| BIDANG_USAHA_CUST | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.BIDANG_USAHA_CUST |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.STATUS_PEKERJAAN |  |
| TANGGAL_CIF | date/time(29) | date(19) | C_LDG_CUSTOMER_PMBYN_STG.TANGGAL_CIF |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.ACCOUNT_OFFICER |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.CABANG_STAFF_BEKERJA |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.ALAMAT_PERUSAHAAN |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.BAHASA_YANG_DIGUNAKAN |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KODE_CABANG |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | C_LDG_CUSTOMER_PMBYN_STG.TGL_BERAKHIR_LEGALITAS |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.FLAG_PAJAK |  |
| KABUPATEN | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.KABUPATEN |  |
| PENDUDUK | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.PENDUDUK |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | C_LDG_CUSTOMER_PMBYN_STG.NAMA_IBU_KANDUNG_NO_TITLE |  |
| IS_FINANCING | string(1) | char(1) | C_LDG_CUSTOMER_PMBYN_STG.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | C_LDG_CUSTOMER_PMBYN_STG.DATE_OF_FINANCING |  |
| OPEN_DATE_DEPOSITO | date/time(29) | date(19) | C_LDG_CUSTOMER_PMBYN_STG.OPEN_DATE_DEPOSITO |  |
| SRC_ROWID | decimal(38) | number(p,s)(38) | C_LDG_CUSTOMER_PMBYN_STG.ROWID_OBJECT |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-02 | High | Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables |
| F-21 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ldg_customer_pembiayaan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
