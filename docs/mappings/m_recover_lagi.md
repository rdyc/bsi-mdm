# Mapping `m_recover_lagi`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_recover_lagi |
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
| Transformations | 4 |
| Target columns mapped | 115 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_CUSTOMER_ALL[("Read_CUSTOMER_ALL<br/>Source")]
  nWrite_CUSTOMER_ALL_BKP_LAGI[["Write_CUSTOMER_ALL_BKP_LAGI<br/>Target"]]
  nmpl_recover_lagi(["mpl_recover_lagi<br/>Mapplet"])
  nExpression --> nWrite_CUSTOMER_ALL_BKP_LAGI
  nRead_CUSTOMER_ALL --> nExpression
  nRead_CUSTOMER_ALL --> nmpl_recover_lagi
  nmpl_recover_lagi --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| mpl_recover_lagi | Mapplet | mapplet 'mpl_recover_lagi' |
| Expression | Expression | 0 output expressions |
| Read_CUSTOMER_ALL | Source | 'CUSTOMER_ALL' @ Stg_Connection, 115 ports; filter 'SRC_SYSTEM NOT IN ('FCOS','FCOS ASSCEND')' |
| Write_CUSTOMER_ALL_BKP_LAGI | Target | 'CUSTOMER_ALL_BKP_LAGI' @ Stg_Connection; load=Normal; truncate |

## Target `CUSTOMER_ALL_BKP_LAGI`

DB columns: 115, mapped: 115, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | CUSTOMER_ALL.LAST_UPDATE_DATE |  |
| ROWID_OBJECT | double(15) | number(15) | CUSTOMER_ALL.ROWID_OBJECT |  |
| CIF | string(255) | nvarchar2(255) | CUSTOMER_ALL.CIF |  |
| PRIORITY | string(255) | nvarchar2(255) | CUSTOMER_ALL.PRIORITY |  |
| NO_TLP_HP | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_TLP_HP |  |
| ALAMAT | string(255) | nvarchar2(255) | CUSTOMER_ALL.ALAMAT | Expression.O_ALAMAT = REPLACESTR(1,REG_REPLACE(REPLACESTR(1,REPLACESTR(1,ALAMAT,'JLN.','JALAN '),'JLN','JALAN '),'JLAN','JALAN '),'GG.','GANG '); mapplet:mpl_recover_lagi |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.KECAMATAN |  |
| PROVINSI | string(255) | nvarchar2(255) | CUSTOMER_ALL.PROVINSI |  |
| KABUPATEN | string(255) | nvarchar2(255) | CUSTOMER_ALL.KABUPATEN | Expression1.KABUPATEN1 = KABUPATEN1; Expression.KABUPATEN = KABUPATEN; mapplet:mpl_recover_lagi |
| KODE_POS | string(255) | nvarchar2(255) | CUSTOMER_ALL.KODE_POS |  |
| NEGARA | string(255) | nvarchar2(255) | CUSTOMER_ALL.NEGARA |  |
| SUMBER_DANA | string(255) | nvarchar2(255) | CUSTOMER_ALL.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | CUSTOMER_ALL.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | CUSTOMER_ALL.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | timestamp(29) | CUSTOMER_ALL.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_KELAMIN |  |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_PEKERJAAN |  |
| NPWP | string(255) | nvarchar2(255) | CUSTOMER_ALL.NPWP |  |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.STATUS_PERKAWINAN | Standardizer.STATUS_PERKAWINAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.STATUS_PERKAWINAN = STATUS_PERKAWINAN; mapplet:mpl_recover_lagi |
| PENDIDIKAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | nvarchar2(255) | CUSTOMER_ALL.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | timestamp(29) | CUSTOMER_ALL.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | CUSTOMER_ALL.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | timestamp(29) | CUSTOMER_ALL.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | CUSTOMER_ALL.STATUS_PERNIKAHAN_BO | Standardizer.STATUS_PERNIKAHAN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.STATUS_PERNIKAHAN_BO = STATUS_PERNIKAHAN_BO; mapplet:mpl_recover_lagi |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_IDENTITAS |  |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_LENGKAP |  |
| NO_AKTA | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_AKTA |  |
| TGL_AKTA | date/time(29) | timestamp(29) | CUSTOMER_ALL.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | timestamp(29) | CUSTOMER_ALL.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | nvarchar2(255) | CUSTOMER_ALL.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | CUSTOMER_ALL.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_KELAMIN_PENGURUS | Expression.O_JENIS_KELAMIN = DECODE(JENIS_KELAMIN_PENGURUS, '1','MALE','0','NON PERSONAL',JENIS_KELAMIN_PENGURUS); mapplet:mpl_recover_lagi |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.KOTA_PENGURUS | Expression1.KOTA_PENGURUS1 = KOTA_PENGURUS1; Expression.KOTA_PENGURUS = KOTA_PENGURUS; mapplet:mpl_recover_lagi |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | timestamp(29) | CUSTOMER_ALL.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | CUSTOMER_ALL.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | nvarchar2(255) | CUSTOMER_ALL.NEGARA_1 |  |
| NO_TELP_1 | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL.TIPE_NASABAH |  |
| EMAIL | string(255) | nvarchar2(255) | CUSTOMER_ALL.EMAIL |  |
| BIDANG_USAHA | string(255) | nvarchar2(255) | CUSTOMER_ALL.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | timestamp(29) | CUSTOMER_ALL.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | CUSTOMER_ALL.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | nvarchar2(255) | CUSTOMER_ALL.AGAMA |  |
| RT_RW | string(255) | nvarchar2(255) | CUSTOMER_ALL.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL.KELOMPOK_NASABAH | Expression.O_KELOMPOK_NASABAH = REPLACESTR(1,KELOMPOK_NASABAH, ' INDV (INDIVIDUAL)','INDV'); mapplet:mpl_recover_lagi |
| RISK_PROFILE | string(255) | nvarchar2(255) | CUSTOMER_ALL.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | CUSTOMER_ALL.CONSENT_NASABAH |  |
| PROCESSED_DATE | date/time(29) | timestamp(29) | CUSTOMER_ALL.PROCESSED_DATE |  |
| NO_ALTERNATE | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | nvarchar2(255) | CUSTOMER_ALL.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(29) | CUSTOMER_ALL.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | timestamp(29) | CUSTOMER_ALL.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | CUSTOMER_ALL.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | timestamp(29) | CUSTOMER_ALL.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | nvarchar2(255) | CUSTOMER_ALL.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | CUSTOMER_ALL.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | CUSTOMER_ALL.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | nvarchar2(255) | CUSTOMER_ALL.FLAG_PAJAK |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | CUSTOMER_ALL.SRC_SYSTEM |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_IBU_KANDUNG_NO_TITLE |  |
| CIF_ID | string(255) | nvarchar2(255) | CUSTOMER_ALL.CIF_ID |  |
| IS_FINANCING | string(2) | nvarchar2(2) | CUSTOMER_ALL.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | timestamp(29) | CUSTOMER_ALL.DATE_OF_FINANCING |  |
| DATE_OPEN_DEPOSITO | date/time(29) | timestamp(29) | CUSTOMER_ALL.DATE_OPEN_DEPOSITO |  |
| DATE_OPEN_CIF | date/time(29) | timestamp(29) | CUSTOMER_ALL.DATE_OPEN_CIF |  |
| NAMA_PASANGAN_NO_TITLE | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE |  |
| MAINCUS | string(255) | nvarchar2(255) | CUSTOMER_ALL.MAINCUS |  |
| HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | nvarchar2(255) | CUSTOMER_ALL.HUBUNGAN_NASABAH_DENGAN_BANK |  |
| NAMA_PEMILIK | string(255) | nvarchar2(255) | CUSTOMER_ALL.NAMA_PEMILIK |  |
| NO_LEGAL_PEMILIK | string(255) | nvarchar2(255) | CUSTOMER_ALL.NO_LEGAL_PEMILIK |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-28 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_recover_lagi | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
