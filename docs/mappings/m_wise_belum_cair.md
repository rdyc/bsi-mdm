# Mapping `m_wise_belum_cair`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_wise_belum_cair |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S13_Wise |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 2 |
| Target columns mapped | 102 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_WISE_BELUM_CAIR[("Read_WISE_BELUM_CAIR<br/>Source")]
  nWrite_WISE_BELUM_CAIR_CMX[["Write_WISE_BELUM_CAIR_CMX<br/>Target"]]
  nRead_WISE_BELUM_CAIR --> nWrite_WISE_BELUM_CAIR_CMX
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_WISE_BELUM_CAIR | Source | `WISE_BELUM_CAIR` @ Stg_Connection, 102 ports |
| Write_WISE_BELUM_CAIR_CMX | Target | `WISE_BELUM_CAIR_CMX` @ CMX_ORS; load=Normal |

## Target `WISE_BELUM_CAIR_CMX`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.CIF |  |
| PRIORITY | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.PRIORITY |  |
| NO_TLP_HP | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_TLP_HP |  |
| ALAMAT | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.ALAMAT |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KECAMATAN |  |
| PROVINSI | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.PROVINSI |  |
| KABUPATEN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KABUPATEN |  |
| KODE_POS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KODE_POS |  |
| NEGARA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NEGARA |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_KELAMIN |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_LENGKAP |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_PEKERJAAN |  |
| NPWP | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NPWP |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_IDENTITAS |  |
| NO_AKTA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_AKTA |  |
| TGL_AKTA | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NEGARA_1 |  |
| NO_TELP_1 | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.TIPE_NASABAH |  |
| EMAIL | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.EMAIL |  |
| BIDANG_USAHA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.AGAMA |  |
| RT_RW | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.CONSENT_NASABAH |  |
| UPDATE_TIME | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.UPDATE_TIME |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | WISE_BELUM_CAIR.FLAG_PAJAK |  |
| PROCESSED_DATE | date/time(29) | timestamp(29) | WISE_BELUM_CAIR.PROCESSED_DATE |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_wise_belum_cair | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
