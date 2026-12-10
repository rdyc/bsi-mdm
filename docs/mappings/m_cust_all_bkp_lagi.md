# Mapping `m_cust_all_bkp_lagi`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_cust_all_bkp_lagi |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 2 |
| Target columns mapped | 115 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_CUSTOMER_ALL_BU[("Read_CUSTOMER_ALL_BU<br/>Source")]
  nWrite_CUSTOMER_ALL_BKP_LAGI[["Write_CUSTOMER_ALL_BKP_LAGI<br/>Target"]]
  nRead_CUSTOMER_ALL_BU --> nWrite_CUSTOMER_ALL_BKP_LAGI
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_CUSTOMER_ALL_BKP_LAGI | Target | 'CUSTOMER_ALL_BKP_LAGI' @ Stg_Connection; load=Normal |
| Read_CUSTOMER_ALL_BU | Source | 'CUSTOMER_ALL_BU' @ Stg_Connection, 115 ports |

## Target `CUSTOMER_ALL_BKP_LAGI`

DB columns: 115, mapped: 115, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | double(15) | number(15) | CUSTOMER_ALL_BU.ROWID_OBJECT |  |
| CIF | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.CIF |  |
| PRIORITY | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.PRIORITY |  |
| NO_TLP_HP | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_TLP_HP |  |
| ALAMAT | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.ALAMAT |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KECAMATAN |  |
| PROVINSI | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.PROVINSI |  |
| KABUPATEN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KABUPATEN |  |
| KODE_POS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KODE_POS |  |
| NEGARA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NEGARA |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_KELAMIN |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_PEKERJAAN |  |
| NPWP | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NPWP |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_IDENTITAS |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_LENGKAP |  |
| NO_AKTA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_AKTA |  |
| TGL_AKTA | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NEGARA_1 |  |
| NO_TELP_1 | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.TIPE_NASABAH |  |
| EMAIL | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.EMAIL |  |
| BIDANG_USAHA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.AGAMA |  |
| RT_RW | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.CONSENT_NASABAH |  |
| PROCESSED_DATE | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.PROCESSED_DATE |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.FLAG_PAJAK |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.SRC_SYSTEM |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_IBU_KANDUNG_NO_TITLE |  |
| CIF_ID | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.CIF_ID |  |
| IS_FINANCING | string(2) | nvarchar2(2) | CUSTOMER_ALL_BU.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.DATE_OF_FINANCING |  |
| DATE_OPEN_DEPOSITO | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.DATE_OPEN_DEPOSITO |  |
| DATE_OPEN_CIF | date/time(29) | timestamp(29) | CUSTOMER_ALL_BU.DATE_OPEN_CIF |  |
| NAMA_PASANGAN_NO_TITLE | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_PASANGAN_NO_TITLE |  |
| MAINCUS | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.MAINCUS |  |
| HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.HUBUNGAN_NASABAH_DENGAN_BANK |  |
| NAMA_PEMILIK | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NAMA_PEMILIK |  |
| NO_LEGAL_PEMILIK | string(255) | nvarchar2(255) | CUSTOMER_ALL_BU.NO_LEGAL_PEMILIK |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-28 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_cust_all_bkp_lagi | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
