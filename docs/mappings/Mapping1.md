# Mapping `Mapping1`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-Mapping1 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | X Other |
| Run by workflow(s) | CopyOf_wf_cust_all_to_ldg |
| Transformations | 2 |
| Target columns mapped | 107 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_REPL_CORE_BANKING1[("Read_REPL_CORE_BANKING1<br/>Source")]
  nWrite_REPL_CORE_BANKING_BU[["Write_REPL_CORE_BANKING_BU<br/>Target"]]
  nRead_REPL_CORE_BANKING1 --> nWrite_REPL_CORE_BANKING_BU
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_REPL_CORE_BANKING1 | Source | `REPL_CORE_BANKING1` @ Stg_Connection, 107 ports |
| Write_REPL_CORE_BANKING_BU | Target | `REPL_CORE_BANKING_BU` @ Stg_Connection; load=None |

## Target `REPL_CORE_BANKING_BU`

DB columns: 107, mapped: 107, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.CIF |  |
| PRIORITY | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.PRIORITY |  |
| NO_TLP_HP | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_TLP_HP |  |
| ALAMAT | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.ALAMAT |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KECAMATAN |  |
| PROVINSI | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.PROVINSI |  |
| KABUPATEN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KABUPATEN |  |
| KODE_POS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KODE_POS |  |
| NEGARA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NEGARA |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_KELAMIN |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_LENGKAP |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_PEKERJAAN |  |
| NPWP | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NPWP |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_IDENTITAS |  |
| NO_AKTA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_AKTA |  |
| TGL_AKTA | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NEGARA_1 |  |
| NO_TELP_1 | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.TIPE_NASABAH |  |
| EMAIL | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.EMAIL |  |
| BIDANG_USAHA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.AGAMA |  |
| RT_RW | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.FLAG_PAJAK |  |
| HUBUNGAN_NASABAH | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.HUBUNGAN_NASABAH |  |
| MAINCUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.MAINCUS |  |
| NAMA_PEMILIK | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NAMA_PEMILIK |  |
| NO_LEGAL_PEMILIK | string(255) | nvarchar2(255) | REPL_CORE_BANKING1.NO_LEGAL_PEMILIK |  |
| UPDATE_TIME | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.UPDATE_TIME |  |
| PROCESSED_DATE | date/time(29) | timestamp(29) | REPL_CORE_BANKING1.PROCESSED_DATE |  |
| BATCH_NO | double(15) | number(15) | REPL_CORE_BANKING1.BATCH_NO |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-23 | Low | Pushdown optimisation is set on 10 of 285 mappings and not on the rest |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-Mapping1 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
