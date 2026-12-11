# Mapping `Mapping`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-Mapping__rtCppg |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S11_APPiK |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 3 |
| Target columns mapped | 102 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_REPL_APPEL[("Read_REPL_APPEL<br/>Source")]
  nWrite_REPL_APPEL_CAIR[["Write_REPL_APPEL_CAIR<br/>Target"]]
  nRead_REPL_APPEL --> nWrite_REPL_APPEL_CAIR
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_REPL_APPEL | Source | `REPL_APPEL` @ Stg_Connection, 102 ports |
| Write_REPL_APPEL_CAIR | Target | `REPL_APPEL_CAIR` @ None; load=Normal |
| Read_DUMMY_TARGET | Source | `DUMMY_TARGET` @ Stg_Connection, 2 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_DUMMY_TARGET** (`DUMMY_TARGET` @ Stg_Connection)

```sql
SELECT COUNT(1), 'APPEL_CAIR' FROM REPL_APPEL_CAIR
UNION ALL
SELECT COUNT(1), 'APPEL_BELUM_CAIR' FROM BELUM_CAIR_APPEL
```


## Target `REPL_APPEL_CAIR`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | nvarchar2(255) | REPL_APPEL.CIF |  |
| PRIORITY | string(255) | nvarchar2(255) | REPL_APPEL.PRIORITY |  |
| NO_TLP_HP | string(255) | nvarchar2(255) | REPL_APPEL.NO_TLP_HP |  |
| ALAMAT | string(255) | nvarchar2(255) | REPL_APPEL.ALAMAT |  |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | REPL_APPEL.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | nvarchar2(255) | REPL_APPEL.KECAMATAN |  |
| PROVINSI | string(255) | nvarchar2(255) | REPL_APPEL.PROVINSI |  |
| KABUPATEN | string(255) | nvarchar2(255) | REPL_APPEL.KABUPATEN |  |
| KODE_POS | string(255) | nvarchar2(255) | REPL_APPEL.KODE_POS |  |
| NEGARA | string(255) | nvarchar2(255) | REPL_APPEL.NEGARA |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | REPL_APPEL.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | REPL_APPEL.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | REPL_APPEL.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | timestamp(29) | REPL_APPEL.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_KELAMIN |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_LENGKAP |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_PEKERJAAN |  |
| NPWP | string(255) | nvarchar2(255) | REPL_APPEL.NPWP |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | REPL_APPEL.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | nvarchar2(255) | REPL_APPEL.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | REPL_APPEL.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | REPL_APPEL.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | REPL_APPEL.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | REPL_APPEL.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | timestamp(29) | REPL_APPEL.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | REPL_APPEL.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | REPL_APPEL.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | REPL_APPEL.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | REPL_APPEL.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | REPL_APPEL.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | timestamp(29) | REPL_APPEL.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | REPL_APPEL.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | REPL_APPEL.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | REPL_APPEL.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | REPL_APPEL.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | REPL_APPEL.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | REPL_APPEL.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | REPL_APPEL.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_IDENTITAS |  |
| NO_AKTA | string(255) | nvarchar2(255) | REPL_APPEL.NO_AKTA |  |
| TGL_AKTA | date/time(29) | timestamp(29) | REPL_APPEL.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | REPL_APPEL.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | timestamp(29) | REPL_APPEL.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | REPL_APPEL.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | nvarchar2(255) | REPL_APPEL.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | REPL_APPEL.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | timestamp(29) | REPL_APPEL.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | REPL_APPEL.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | REPL_APPEL.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | REPL_APPEL.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | nvarchar2(255) | REPL_APPEL.NEGARA_1 |  |
| NO_TELP_1 | string(255) | nvarchar2(255) | REPL_APPEL.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | REPL_APPEL.TIPE_NASABAH |  |
| EMAIL | string(255) | nvarchar2(255) | REPL_APPEL.EMAIL |  |
| BIDANG_USAHA | string(255) | nvarchar2(255) | REPL_APPEL.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | REPL_APPEL.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | timestamp(29) | REPL_APPEL.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | REPL_APPEL.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | REPL_APPEL.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | REPL_APPEL.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | nvarchar2(255) | REPL_APPEL.AGAMA |  |
| RT_RW | string(255) | nvarchar2(255) | REPL_APPEL.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | REPL_APPEL.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | nvarchar2(255) | REPL_APPEL.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | REPL_APPEL.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | REPL_APPEL.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | REPL_APPEL.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(29) | REPL_APPEL.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | timestamp(29) | REPL_APPEL.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | REPL_APPEL.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | REPL_APPEL.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | REPL_APPEL.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | timestamp(29) | REPL_APPEL.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | nvarchar2(255) | REPL_APPEL.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | REPL_APPEL.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | REPL_APPEL.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | REPL_APPEL.FLAG_PAJAK |  |
| PROCESSED_DATE | date/time(29) | timestamp(29) | REPL_APPEL.PROCESSED_DATE |  |
| UPDATE_TIME | date/time(29) | timestamp(29) | REPL_APPEL.UPDATE_TIME |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-27 | Low | SQL override aliases differ from source port names (positional match is OK, names misleading) |
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-Mapping__rtCppg | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
