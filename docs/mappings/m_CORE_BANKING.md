# Mapping `m_CORE_BANKING`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_CORE_BANKING |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Layer | L3 Cleansing (REPL_* -> STG_*) |
| Run by workflow(s) | wf_data_cleansing, wf_recover |
| Transformations | 28 |
| Target columns mapped | 107 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression2["Expression2<br/>Expression"]
  nRead_REPL_CORE_BANKING1[("Read_REPL_CORE_BANKING1<br/>Source")]
  nWrite_STG_CORE_BANKING[["Write_STG_CORE_BANKING<br/>Target"]]
  nmpl_agama(["mpl_agama<br/>Mapplet"])
  nmpl_alamat(["mpl_alamat<br/>Mapplet"])
  nmpl_alamat_new(["mpl_alamat_new<br/>Mapplet"])
  nmpl_gender(["mpl_gender<br/>Mapplet"])
  nmpl_hubungan_nasabah(["mpl_hubungan_nasabah<br/>Mapplet"])
  nmpl_jabatan_pengurus(["mpl_jabatan_pengurus<br/>Mapplet"])
  nmpl_jenis_identitas(["mpl_jenis_identitas<br/>Mapplet"])
  nmpl_kelompok_nasabah(["mpl_kelompok_nasabah<br/>Mapplet"])
  nmpl_kewarganegaraan(["mpl_kewarganegaraan<br/>Mapplet"])
  nmpl_kode_negara(["mpl_kode_negara<br/>Mapplet"])
  nmpl_kota_pengurus(["mpl_kota_pengurus<br/>Mapplet"])
  nmpl_marital_status(["mpl_marital_status<br/>Mapplet"])
  nmpl_nama(["mpl_nama<br/>Mapplet"])
  nmpl_nama_ibu_kandung(["mpl_nama_ibu_kandung<br/>Mapplet"])
  nmpl_nama_lengkap(["mpl_nama_lengkap<br/>Mapplet"])
  nmpl_nama_no_title(["mpl_nama_no_title<br/>Mapplet"])
  nmpl_no_telp_hp(["mpl_no_telp_hp<br/>Mapplet"])
  nmpl_nomor_identitas(["mpl_nomor_identitas<br/>Mapplet"])
  nmpl_pendidikan(["mpl_pendidikan<br/>Mapplet"])
  nmpl_risk_profile(["mpl_risk_profile<br/>Mapplet"])
  nmpl_spcl_chr(["mpl_spcl_chr<br/>Mapplet"])
  nmpl_spcl_chr_numeric(["mpl_spcl_chr_numeric<br/>Mapplet"])
  nmpl_status_pekerjaan(["mpl_status_pekerjaan<br/>Mapplet"])
  nmpl_sumber_dana(["mpl_sumber_dana<br/>Mapplet"])
  nExpression --> nExpression2
  nExpression2 --> nWrite_STG_CORE_BANKING
  nRead_REPL_CORE_BANKING1 --> nExpression
  nRead_REPL_CORE_BANKING1 --> nmpl_agama
  nRead_REPL_CORE_BANKING1 --> nmpl_alamat
  nRead_REPL_CORE_BANKING1 --> nmpl_alamat_new
  nRead_REPL_CORE_BANKING1 --> nmpl_gender
  nRead_REPL_CORE_BANKING1 --> nmpl_hubungan_nasabah
  nRead_REPL_CORE_BANKING1 --> nmpl_jabatan_pengurus
  nRead_REPL_CORE_BANKING1 --> nmpl_jenis_identitas
  nRead_REPL_CORE_BANKING1 --> nmpl_kelompok_nasabah
  nRead_REPL_CORE_BANKING1 --> nmpl_kewarganegaraan
  nRead_REPL_CORE_BANKING1 --> nmpl_kode_negara
  nRead_REPL_CORE_BANKING1 --> nmpl_kota_pengurus
  nRead_REPL_CORE_BANKING1 --> nmpl_marital_status
  nRead_REPL_CORE_BANKING1 --> nmpl_nama
  nRead_REPL_CORE_BANKING1 --> nmpl_nama_ibu_kandung
  nRead_REPL_CORE_BANKING1 --> nmpl_nama_lengkap
  nRead_REPL_CORE_BANKING1 --> nmpl_nama_no_title
  nRead_REPL_CORE_BANKING1 --> nmpl_no_telp_hp
  nRead_REPL_CORE_BANKING1 --> nmpl_nomor_identitas
  nRead_REPL_CORE_BANKING1 --> nmpl_pendidikan
  nRead_REPL_CORE_BANKING1 --> nmpl_risk_profile
  nRead_REPL_CORE_BANKING1 --> nmpl_spcl_chr
  nRead_REPL_CORE_BANKING1 --> nmpl_spcl_chr_numeric
  nRead_REPL_CORE_BANKING1 --> nmpl_status_pekerjaan
  nRead_REPL_CORE_BANKING1 --> nmpl_sumber_dana
  nmpl_agama --> nExpression
  nmpl_alamat --> nExpression
  nmpl_alamat_new --> nExpression2
  nmpl_gender --> nExpression
  nmpl_gender --> nmpl_marital_status
  nmpl_hubungan_nasabah --> nExpression
  nmpl_jabatan_pengurus --> nExpression
  nmpl_jenis_identitas --> nExpression
  nmpl_jenis_identitas --> nmpl_nomor_identitas
  nmpl_kelompok_nasabah --> nExpression
  nmpl_kewarganegaraan --> nExpression
  nmpl_kode_negara --> nExpression
  nmpl_kota_pengurus --> nExpression2
  nmpl_marital_status --> nExpression
  nmpl_nama --> nExpression
  nmpl_nama_ibu_kandung --> nExpression
  nmpl_nama_lengkap --> nExpression
  nmpl_nama_no_title --> nExpression
  nmpl_no_telp_hp --> nExpression
  nmpl_nomor_identitas --> nExpression
  nmpl_pendidikan --> nExpression
  nmpl_risk_profile --> nExpression
  nmpl_spcl_chr --> nExpression
  nmpl_spcl_chr_numeric --> nExpression
  nmpl_status_pekerjaan --> nExpression
  nmpl_sumber_dana --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression2 | Expression | 107 output expressions |
| Expression | Expression | 83 output expressions |
| Read_REPL_CORE_BANKING1 | Source | `REPL_CORE_BANKING` @ Stg_Connection, 106 ports; **SQL override** (SEMI) |
| mpl_no_telp_hp | Mapplet | mapplet `mpl_no_telp_hp` |
| mpl_spcl_chr | Mapplet | mapplet `mpl_spcl_chr` |
| mpl_nama_ibu_kandung | Mapplet | mapplet `mpl_nama_ibu_kandung` |
| mpl_spcl_chr_numeric | Mapplet | mapplet `mpl_spcl_chr_numeric` |
| mpl_nomor_identitas | Mapplet | mapplet `mpl_nomor_identitas` |
| mpl_sumber_dana | Mapplet | mapplet `mpl_sumber_dana` |
| mpl_alamat | Mapplet | mapplet `mpl_alamat` |
| mpl_gender | Mapplet | mapplet `mpl_gender` |
| mpl_nama_lengkap | Mapplet | mapplet `mpl_nama_lengkap` |
| mpl_kewarganegaraan | Mapplet | mapplet `mpl_kewarganegaraan` |
| mpl_nama_no_title | Mapplet | mapplet `mpl_nama_no_title` |
| mpl_nama | Mapplet | mapplet `mpl_nama` |
| mpl_marital_status | Mapplet | mapplet `mpl_marital_status` |
| Write_STG_CORE_BANKING | Target | `STG_CORE_BANKING` @ Stg_Connection; load=Normal; truncate |
| mpl_pendidikan | Mapplet | mapplet `mpl_pendidikan` |
| mpl_risk_profile | Mapplet | mapplet `mpl_risk_profile` |
| mpl_agama | Mapplet | mapplet `mpl_agama` |
| mpl_jenis_identitas | Mapplet | mapplet `mpl_jenis_identitas` |
| mpl_status_pekerjaan | Mapplet | mapplet `mpl_status_pekerjaan` |
| mpl_jabatan_pengurus | Mapplet | mapplet `mpl_jabatan_pengurus` |
| mpl_kelompok_nasabah | Mapplet | mapplet `mpl_kelompok_nasabah` |
| mpl_kode_negara | Mapplet | mapplet `mpl_kode_negara` |
| mpl_alamat_new | Mapplet | mapplet `mpl_alamat_new` |
| mpl_kota_pengurus | Mapplet | mapplet `mpl_kota_pengurus` |
| mpl_hubungan_nasabah | Mapplet | mapplet `mpl_hubungan_nasabah` |

## Source SQL overrides

**Read_REPL_CORE_BANKING1** (`REPL_CORE_BANKING` @ Stg_Connection)

```sql
SELECT 
 CIF,
 PRIORITY,
 NO_TLP_HP,
 ALAMAT,
 DESA_KELURAHAN,
 KECAMATAN,
 PROVINSI,
 KABUPATEN,
 KODE_POS,
 NEGARA,
 SUMBER_DANA,
 JUMLAH_SUMBER_DANA,
 NAMA_IBU_KANDUNG,
 TEMPAT_LAHIR,
 TGL_LAHIR,
 JENIS_KELAMIN,
 NAMA_LENGKAP,
 JENIS_PEKERJAAN,
 NPWP,
 STATUS_PERKAWINAN,
 PENDIDIKAN,
 NOMOR_IDENTITAS,
 JENIS_IDENTITAS,
 WARGA_NEGARA,
 GOL_NASABAH_LBUS,
 NAMA_INSTANSI,
 ALAMAT_PERUSAHAAN,
 TANGGAL_LAHIR_BO,
 NO_IDENTITAS_BO,
 HUBUNGAN_NASABAH_SISWA_EXA,
 JENIS_IDENTITAS_BO,
 TEMPAT_LAHIR_BO,
 PEKERJAAN_BO,
 NAMA_WALI,
 ALAMAT_SESUAI_DOMISILI_BO,
 TGL_EXPIRED_ID_YYYYMMDD,
 KEWARGANEGARAAN_BO,
 SUMBER_DANA_BO,
 NO_TELP_SELULER_BO,
 ALAMAT_TEMPAT_KERJA_BO,
 NO_TLP_TEMPAT_KERJA_BO,
 JENIS_KELAMIN_BO,
 STATUS_PERNIKAHAN_BO,
 NOMOR_IDENTITAS_PASANGAN,
 NAMA_PASANGAN,
 NAMA_IDENTITAS,
 NO_AKTA,
 TGL_AKTA,
 NO_SIUP_NO_LEGALITAS,
 TGL_TERBIT_SIUP_LEGALITAS,
 NO_TELP_KANTOR,
 BIDANG_USAHA_BD,
 BENTUK_BADAN_USAHA,
 NAMA_PENGURUS,
 NOMOR_IDENTITAS_PENGURUS,
 JENIS_KELAMIN_PENGURUS,
 ALAMAT_PENGURUS,
 KOTA_PENGURUS,
 TEMPAT_LAHIR_PENGURUS,
 TGL_LAHIR_PENGURUS,
 NEGARA_PENGURUS,
 KEWARGANEGARAAN_PENGURUS,
 JENIS_IDENTITAS_PENGURUS,
 NO_HP_PENGURUS,
 NPWP_PENGURUS,
 JABATAN_PENGURUS,
 JENIS_PEKERJAAN_PENGURUS,
 PROVINSI_PENGURUS,
 KECAMATAN_PENGURUS,
 KELURAHAN_PENGURUS,
 KODE_POS_PENGURUS,
 TEMPAT_PENDIRIAN,
 ACCOUNT_OFFICER,
 NEGARA_1,
 NO_TELP_1,
 TIPE_NASABAH,
 EMAIL,
 BIDANG_USAHA,
 STATUS_PEKERJAAN,
 TGL_EXPIRED_ID,
 NAMA_PERUSAHAAN_1,
 GOLONGAN_NASABAH_SID,
 BAHASA_YANG_DIGUNAKAN,
 AGAMA,
 RT_RW,
 KELOMPOK_NASABAH,
 RISK_PROFILE,
 CONSENT_NASABAH,
 UPDATE_TIME,
 NO_ALTERNATE,
 KODE_CABANG,
 TANGGAL_CIF,
 TANGGAL_LAHIR_PASANGAN,
 JUMLAH_TANGGUNGAN,
 CABANG_STAFF_BEKERJA,
 LAPORAN_KEUANGAN,
 TGL_BERAKHIR_LEGALITAS,
 PENDUDUK,
 NIP_KARYAWAN,
 STATUS_CIF_TERPAKAI,
 FLAG_PAJAK,
 PROCESSED_DATE,
 HUBUNGAN_NASABAH,
 NAMA_PEMILIK,
 NO_LEGAL_PEMILIK,
 MAINCUS
 FROM (
 SELECT 
 t.CIF,
 t.PRIORITY,
 t.NO_TLP_HP,
 t.ALAMAT,
 t.DESA_KELURAHAN,
 t.KECAMATAN,
 t.PROVINSI,
 t.KABUPATEN,
 t.KODE_POS,
 t.NEGARA,
 t.SUMBER_DANA,
 t.JUMLAH_SUMBER_DANA,
 t.NAMA_IBU_KANDUNG,
 t.TEMPAT_LAHIR,
 t.TGL_LAHIR,
 t.JENIS_KELAMIN,
 t.NAMA_LENGKAP,
 t.JENIS_PEKERJAAN,
 t.NPWP,
 t.STATUS_PERKAWINAN,
 t.PENDIDIKAN,
 t.NOMOR_IDENTITAS,
 t.JENIS_IDENTITAS,
 t.WARGA_NEGARA,
 t.GOL_NASABAH_LBUS,
 t.NAMA_INSTANSI,
 t.ALAMAT_PERUSAHAAN,
 t.TANGGAL_LAHIR_BO,
 t.NO_IDENTITAS_BO,
 t.HUBUNGAN_NASABAH_SISWA_EXA,
 t.JENIS_IDENTITAS_BO,
 t.TEMPAT_LAHIR_BO,
 t.PEKERJAAN_BO,
 t.NAMA_WALI,
 t.ALAMAT_SESUAI_DOMISILI_BO,
 t.TGL_EXPIRED_ID_YYYYMMDD,
 t.KEWARGANEGARAAN_BO,
 t.SUMBER_DANA_BO,
 t.NO_TELP_SELULER_BO,
 t.ALAMAT_TEMPAT_KERJA_BO,
 t.NO_TLP_TEMPAT_KERJA_BO,
 t.JENIS_KELAMIN_BO,
 t.STATUS_PERNIKAHAN_BO,
 t.NOMOR_IDENTITAS_PASANGAN,
 t.NAMA_PASANGAN,
 t.NAMA_IDENTITAS,
 t.NO_AKTA,
 t.TGL_AKTA,
 t.NO_SIUP_NO_LEGALITAS,
 t.TGL_TERBIT_SIUP_LEGALITAS,
 t.NO_TELP_KANTOR,
 t.BIDANG_USAHA_BD,
 t.BENTUK_BADAN_USAHA,
 t.NAMA_PENGURUS,
 t.NOMOR_IDENTITAS_PENGURUS,
 t.JENIS_KELAMIN_PENGURUS,
 t.ALAMAT_PENGURUS,
 t.KOTA_PENGURUS,
 t.TEMPAT_LAHIR_PENGURUS,
 t.TGL_LAHIR_PENGURUS,
 t.NEGARA_PENGURUS,
 t.KEWARGANEGARAAN_PENGURUS,
 t.JENIS_IDENTITAS_PENGURUS,
 t.NO_HP_PENGURUS,
 t.NPWP_PENGURUS,
 t.JABATAN_PENGURUS,
 t.JENIS_PEKERJAAN_PENGURUS,
 t.PROVINSI_PENGURUS,
 t.KECAMATAN_PENGURUS,
 t.KELURAHAN_PENGURUS,
 t.KODE_POS_PENGURUS,
 t.TEMPAT_PENDIRIAN,
 t.ACCOUNT_OFFICER,
 t.NEGARA_1,
 t.NO_TELP_1,
 t.TIPE_NASABAH,
 t.EMAIL,
 t.BIDANG_USAHA,
 t.STATUS_PEKERJAAN,
 t.TGL_EXPIRED_ID,
 t.NAMA_PERUSAHAAN_1,
 t.GOLONGAN_NASABAH_SID,
 t.BAHASA_YANG_DIGUNAKAN,
 t.AGAMA,
 t.RT_RW,
 t.KELOMPOK_NASABAH,
 t.RISK_PROFILE,
 t.CONSENT_NASABAH,
 t.UPDATE_TIME,
 t.NO_ALTERNATE,
 t.KODE_CABANG,
 t.TANGGAL_CIF,
 t.TANGGAL_LAHIR_PASANGAN,
 t.JUMLAH_TANGGUNGAN,
 t.CABANG_STAFF_BEKERJA,
 t.LAPORAN_KEUANGAN,
 t.TGL_BERAKHIR_LEGALITAS,
 t.PENDUDUK,
 t.NIP_KARYAWAN,
 t.STATUS_CIF_TERPAKAI,
 t.FLAG_PAJAK,
 t.PROCESSED_DATE,
 t.HUBUNGAN_NASABAH,
 t.NAMA_PEMILIK,
 t.NO_LEGAL_PEMILIK,
 t.MAINCUS,
 ROW_NUMBER() OVER (PARTITION BY t.CIF ORDER BY t.UPDATE_TIME DESC) rn
 FROM REPL_CORE_BANKING t
) x WHERE rn=1
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression2 | CIF | string(255) | `CIF` |
| Expression2 | PRIORITY | string(255) | `PRIORITY` |
| Expression2 | NO_TLP_HP | string(255) | `NO_TLP_HP` |
| Expression2 | ALAMAT | string(255) | `ALAMAT` |
| Expression2 | DESA_KELURAHAN | string(255) | `DESA_KELURAHAN` |
| Expression2 | KECAMATAN | string(255) | `KECAMATAN` |
| Expression2 | PROVINSI | string(255) | `PROVINSI` |
| Expression2 | KABUPATEN | string(255) | `KABUPATEN` |
| Expression2 | KODE_POS | string(255) | `KODE_POS` |
| Expression2 | NEGARA | string(255) | `NEGARA` |
| Expression2 | SUMBER_DANA | string(255) | `SUMBER_DANA` |
| Expression2 | JUMLAH_SUMBER_DANA | string(255) | `JUMLAH_SUMBER_DANA` |
| Expression2 | NAMA_IBU_KANDUNG | string(255) | `NAMA_IBU_KANDUNG` |
| Expression2 | NAMA_IBU_KANDUNG_NO_TITLE | string(255) | `NAMA_IBU_KANDUNG_NO_TITLE` |
| Expression2 | TEMPAT_LAHIR | string(255) | `TEMPAT_LAHIR` |
| Expression2 | TGL_LAHIR | date/time(29) | `TGL_LAHIR` |
| Expression2 | JENIS_KELAMIN | string(255) | `JENIS_KELAMIN` |
| Expression2 | JENIS_PEKERJAAN | string(255) | `JENIS_PEKERJAAN` |
| Expression2 | NPWP | string(255) | `NPWP` |
| Expression2 | STATUS_PERKAWINAN | string(255) | `STATUS_PERKAWINAN` |
| Expression2 | PENDIDIKAN | string(255) | `PENDIDIKAN` |
| Expression2 | NOMOR_IDENTITAS | string(255) | `NOMOR_IDENTITAS` |
| Expression2 | JENIS_IDENTITAS | string(255) | `JENIS_IDENTITAS` |
| Expression2 | WARGA_NEGARA | string(255) | `WARGA_NEGARA` |
| Expression2 | GOL_NASABAH_LBUS | string(255) | `GOL_NASABAH_LBUS` |
| Expression2 | NAMA_INSTANSI | string(255) | `NAMA_INSTANSI` |
| Expression2 | ALAMAT_PERUSAHAAN | string(255) | `ALAMAT_PERUSAHAAN` |
| Expression2 | TANGGAL_LAHIR_BO | date/time(29) | `TANGGAL_LAHIR_BO` |
| Expression2 | NO_IDENTITAS_BO | string(255) | `NO_IDENTITAS_BO` |
| Expression2 | HUBUNGAN_NASABAH_SISWA_EXA | string(255) | `HUBUNGAN_NASABAH_SISWA_EXA` |
| Expression2 | JENIS_IDENTITAS_BO | string(255) | `JENIS_IDENTITAS_BO` |
| Expression2 | TEMPAT_LAHIR_BO | string(255) | `TEMPAT_LAHIR_BO` |
| Expression2 | PEKERJAAN_BO | string(255) | `PEKERJAAN_BO` |
| Expression2 | NAMA_WALI | string(255) | `NAMA_WALI` |
| Expression2 | ALAMAT_SESUAI_DOMISILI_BO | string(255) | `ALAMAT_SESUAI_DOMISILI_BO` |
| Expression2 | TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | `TGL_EXPIRED_ID_YYYYMMDD` |
| Expression2 | KEWARGANEGARAAN_BO | string(255) | `KEWARGANEGARAAN_BO` |
| Expression2 | SUMBER_DANA_BO | string(255) | `SUMBER_DANA_BO` |
| Expression2 | NO_TELP_SELULER_BO | string(255) | `NO_TELP_SELULER_BO` |
| Expression2 | ALAMAT_TEMPAT_KERJA_BO | string(255) | `ALAMAT_TEMPAT_KERJA_BO` |
| Expression2 | NO_TLP_TEMPAT_KERJA_BO | string(255) | `NO_TLP_TEMPAT_KERJA_BO` |
| Expression2 | JENIS_KELAMIN_BO | string(255) | `JENIS_KELAMIN_BO` |
| Expression2 | STATUS_PERNIKAHAN_BO | string(255) | `STATUS_PERNIKAHAN_BO` |
| Expression2 | NOMOR_IDENTITAS_PASANGAN | string(255) | `NOMOR_IDENTITAS_PASANGAN` |
| Expression2 | NAMA_PASANGAN | string(255) | `NAMA_PASANGAN` |
| Expression2 | NAMA_IDENTITAS | string(255) | `NAMA_IDENTITAS` |
| Expression2 | NAMA_LENGKAP | string(255) | `NAMA_LENGKAP` |
| Expression2 | NO_AKTA | string(255) | `NO_AKTA` |
| Expression2 | TGL_AKTA | date/time(29) | `TGL_AKTA` |
| Expression2 | NO_SIUP_NO_LEGALITAS | string(255) | `NO_SIUP_NO_LEGALITAS` |
| Expression2 | TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | `TGL_TERBIT_SIUP_LEGALITAS` |
| Expression2 | NO_TELP_KANTOR | string(255) | `NO_TELP_KANTOR` |
| Expression2 | BIDANG_USAHA_BD | string(255) | `BIDANG_USAHA_BD` |
| Expression2 | BENTUK_BADAN_USAHA | string(255) | `BENTUK_BADAN_USAHA` |
| Expression2 | NAMA_PENGURUS | string(255) | `NAMA_PENGURUS` |
| Expression2 | NOMOR_IDENTITAS_PENGURUS | string(255) | `NOMOR_IDENTITAS_PENGURUS` |
| Expression2 | JENIS_KELAMIN_PENGURUS | string(255) | `JENIS_KELAMIN_PENGURUS` |
| Expression2 | ALAMAT_PENGURUS | string(255) | `ALAMAT_PENGURUS` |
| Expression2 | KOTA_PENGURUS | string(255) | `KOTA_PENGURUS` |
| Expression2 | TEMPAT_LAHIR_PENGURUS | string(255) | `TEMPAT_LAHIR_PENGURUS` |
| Expression2 | TGL_LAHIR_PENGURUS | date/time(29) | `TGL_LAHIR_PENGURUS` |
| Expression2 | NEGARA_PENGURUS | string(255) | `NEGARA_PENGURUS` |
| Expression2 | KEWARGANEGARAAN_PENGURUS | string(255) | `KEWARGANEGARAAN_PENGURUS` |
| Expression2 | JENIS_IDENTITAS_PENGURUS | string(255) | `JENIS_IDENTITAS_PENGURUS` |
| Expression2 | NO_HP_PENGURUS | string(255) | `NO_HP_PENGURUS` |
| Expression2 | NPWP_PENGURUS | string(255) | `NPWP_PENGURUS` |
| Expression2 | JABATAN_PENGURUS | string(255) | `JABATAN_PENGURUS` |
| Expression2 | JENIS_PEKERJAAN_PENGURUS | string(255) | `JENIS_PEKERJAAN_PENGURUS` |
| Expression2 | PROVINSI_PENGURUS | string(255) | `PROVINSI_PENGURUS` |
| Expression2 | KECAMATAN_PENGURUS | string(255) | `KECAMATAN_PENGURUS` |
| Expression2 | KELURAHAN_PENGURUS | string(255) | `KELURAHAN_PENGURUS` |
| Expression2 | KODE_POS_PENGURUS | string(255) | `KODE_POS_PENGURUS` |
| Expression2 | TEMPAT_PENDIRIAN | string(255) | `TEMPAT_PENDIRIAN` |
| Expression2 | ACCOUNT_OFFICER | string(255) | `ACCOUNT_OFFICER` |
| Expression2 | NEGARA_1 | string(255) | `NEGARA_1` |
| Expression2 | NO_TELP_1 | string(255) | `NO_TELP_1` |
| Expression2 | TIPE_NASABAH | string(255) | `TIPE_NASABAH` |
| Expression2 | EMAIL | string(255) | `EMAIL` |
| Expression2 | BIDANG_USAHA | string(255) | `BIDANG_USAHA` |
| Expression2 | STATUS_PEKERJAAN | string(255) | `STATUS_PEKERJAAN` |
| Expression2 | TGL_EXPIRED_ID | date/time(29) | `TGL_EXPIRED_ID` |
| Expression2 | NAMA_PERUSAHAAN_1 | string(255) | `NAMA_PERUSAHAAN_1` |
| Expression2 | GOLONGAN_NASABAH_SID | string(255) | `GOLONGAN_NASABAH_SID` |
| Expression2 | BAHASA_YANG_DIGUNAKAN | string(255) | `BAHASA_YANG_DIGUNAKAN` |
| Expression2 | AGAMA | string(255) | `AGAMA` |
| Expression2 | RT_RW | string(255) | `RT_RW` |
| Expression2 | KELOMPOK_NASABAH | string(255) | `KELOMPOK_NASABAH` |
| Expression2 | RISK_PROFILE | string(255) | `RISK_PROFILE` |
| Expression2 | CONSENT_NASABAH | string(255) | `CONSENT_NASABAH` |
| Expression2 | UPDATE_TIME | date/time(29) | `UPDATE_TIME` |
| Expression2 | NO_ALTERNATE | string(255) | `NO_ALTERNATE` |
| Expression2 | KODE_CABANG | string(255) | `KODE_CABANG` |
| Expression2 | TANGGAL_CIF | date/time(29) | `TANGGAL_CIF` |
| Expression2 | TANGGAL_LAHIR_PASANGAN | date/time(29) | `TANGGAL_LAHIR_PASANGAN` |
| Expression2 | JUMLAH_TANGGUNGAN | string(255) | `JUMLAH_TANGGUNGAN` |
| Expression2 | CABANG_STAFF_BEKERJA | string(255) | `CABANG_STAFF_BEKERJA` |
| Expression2 | LAPORAN_KEUANGAN | string(255) | `LAPORAN_KEUANGAN` |
| Expression2 | TGL_BERAKHIR_LEGALITAS | date/time(29) | `TGL_BERAKHIR_LEGALITAS` |
| Expression2 | PENDUDUK | string(255) | `PENDUDUK` |
| Expression2 | NIP_KARYAWAN | string(255) | `NIP_KARYAWAN` |
| Expression2 | STATUS_CIF_TERPAKAI | string(255) | `STATUS_CIF_TERPAKAI` |
| Expression2 | FLAG_PAJAK | string(255) | `FLAG_PAJAK` |
| Expression2 | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression2 | MAINCUS | string(255) | `MAINCUS` |
| Expression2 | HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | `HUBUNGAN_NASABAH_DENGAN_BANK` |
| Expression2 | NAMA_PEMILIK | string(255) | `NAMA_PEMILIK` |
| Expression2 | NO_LEGAL_PEMILIK | string(255) | `NO_LEGAL_PEMILIK` |
| Expression | PRIORITY | string(255) | `IIF(I_PRIORITY = '0', 'N', IIF(I_PRIORITY='1','Y', I_PRIORITY))` |
| Expression | NO_TLP_HP | string(255) | `NO_TLP_HP` |
| Expression | NO_TELP_SELULER_BO | string(255) | `NO_TELP_SELULER_BO` |
| Expression | NO_TELP_KANTOR | string(255) | `NO_TELP_KANTOR` |
| Expression | NO_TLP_TEMPAT_KERJA_BO | string(255) | `NO_TLP_TEMPAT_KERJA_BO` |
| Expression | NO_HP_PENGURUS | string(255) | `NO_HP_PENGURUS` |
| Expression | NO_TELP_1 | string(255) | `NO_TELP_1` |
| Expression | JUMLAH_SUMBER_DANA | string(255) | `JUMLAH_SUMBER_DANA` |
| Expression | TEMPAT_LAHIR | string(255) | `TEMPAT_LAHIR` |
| Expression | TEMPAT_LAHIR_BO | string(255) | `TEMPAT_LAHIR_BO` |
| Expression | PEKERJAAN_BO | string(255) | `PEKERJAAN_BO` |
| Expression | PROVINSI_PENGURUS | string(255) | `PROVINSI_PENGURUS` |
| Expression | KECAMATAN_PENGURUS | string(255) | `KECAMATAN_PENGURUS` |
| Expression | KELURAHAN_PENGURUS | string(255) | `KELURAHAN_PENGURUS` |
| Expression | NAMA_IBU_KANDUNG | string(255) | `NAMA_IBU_KANDUNG` |
| Expression | KODE_POS | string(255) | `KODE_POS` |
| Expression | NPWP | string(255) | `NPWP` |
| Expression | NPWP_PENGURUS | string(255) | `NPWP_PENGURUS` |
| Expression | KODE_POS_PENGURUS | string(255) | `KODE_POS_PENGURUS` |
| Expression | JUMLAH_TANGGUNGAN | string(255) | `JUMLAH_TANGGUNGAN` |
| Expression | NOMOR_IDENTITAS | string(255) | `NOMOR_IDENTITAS` |
| Expression | NOMOR_IDENTITAS_PASANGAN | string(255) | `NOMOR_IDENTITAS_PASANGAN` |
| Expression | NOMOR_IDENTITAS_PENGURUS | string(255) | `NOMOR_IDENTITAS_PENGURUS` |
| Expression | SUMBER_DANA | string(255) | `SUMBER_DANA` |
| Expression | SUMBER_DANA_BO | string(255) | `SUMBER_DANA_BO` |
| Expression | ALAMAT_PERUSAHAAN | string(255) | `ALAMAT_PERUSAHAAN` |
| Expression | ALAMAT_SESUAI_DOMISILI_BO | string(255) | `ALAMAT_SESUAI_DOMISILI_BO` |
| Expression | ALAMAT_TEMPAT_KERJA_BO | string(255) | `ALAMAT_TEMPAT_KERJA_BO` |
| Expression | ALAMAT_PENGURUS | string(255) | `ALAMAT_PENGURUS` |
| Expression | JENIS_KELAMIN | string(255) | `JENIS_KELAMIN` |
| Expression | JENIS_KELAMIN_BO | string(255) | `JENIS_KELAMIN_BO` |
| Expression | JENIS_KELAMIN_PENGURUS | string(255) | `JENIS_KELAMIN_PENGURUS` |
| Expression | NAMA_LENGKAP | string(255) | `NAMA_LENGKAP` |
| Expression | WARGA_NEGARA | string(255) | `WARGA_NEGARA` |
| Expression | KEWARGANEGARAAN_BO | string(255) | `KEWARGANEGARAAN_BO` |
| Expression | KEWARGANEGARAAN_PENGURUS | string(255) | `KEWARGANEGARAAN_PENGURUS` |
| Expression | NAMA_IBU_KANDUNG_NO_TITLE | string(255) | `NAMA_IBU_KANDUNG_NO_TITLE` |
| Expression | NAMA_PASANGAN | string(255) | `NAMA_PASANGAN` |
| Expression | NAMA_IDENTITAS | string(255) | `NAMA_IDENTITAS` |
| Expression | NEGARA_PENGURUS | string(255) | `NEGARA_PENGURUS` |
| Expression | NEGARA_1 | string(255) | `NEGARA_1` |
| Expression | NEGARA | string(255) | `NEGARA` |
| Expression | TGL_LAHIR | date/time(29) | `TGL_LAHIR` |
| Expression | JENIS_PEKERJAAN | string(255) | `UPPER(I_JENIS_PEKERJAAN)` |
| Expression | PENDIDIKAN | string(255) | `UPPER(I_PENDIDIKAN)` |
| Expression | JENIS_IDENTITAS | string(255) | `UPPER(I_JENIS_IDENTITAS)` |
| Expression | GOL_NASABAH_LBUS | string(255) | `UPPER(I_GOL_NASABAH_LBUS)` |
| Expression | NAMA_INSTANSI | string(255) | `UPPER(I_NAMA_INSTANSI)` |
| Expression | TANGGAL_LAHIR_BO | string(255) | `UPPER(I_TANGGAL_LAHIR_BO)` |
| Expression | NO_IDENTITAS_BO | string(255) | `UPPER(I_NO_IDENTITAS_BO)` |
| Expression | HUBUNGAN_NASABAH_SISWA_EXA | string(255) | `UPPER(I_HUBUNGAN_NASABAH_SISWA_EXA)` |
| Expression | JENIS_IDENTITAS_BO | string(255) | `UPPER(I_JENIS_IDENTITAS_BO)` |
| Expression | NO_AKTA | string(255) | `UPPER(I_NO_AKTA)` |
| Expression | NO_SIUP_NO_LEGALITAS | string(255) | `UPPER(I_NO_SIUP_NO_LEGALITAS)` |
| Expression | BIDANG_USAHA | string(255) | `UPPER(I_BIDANG_USAHA)` |
| Expression | BENTUK_BADAN_USAHA | string(255) | `UPPER(I_BENTUK_BADAN_USAHA)` |
| Expression | NAMA_PENGURUS | string(255) | `UPPER(I_NAMA_PENGURUS)` |
| Expression | KOTA_PENGURUS | string(255) | `UPPER(I_KOTA_PENGURUS)` |
| Expression | TEMPAT_LAHIR_PENGURUS | string(255) | `UPPER(I_TEMPAT_LAHIR_PENGURUS)` |
| Expression | JENIS_IDENTITAS_PENGURUS | string(255) | `UPPER(I_JENIS_IDENTITAS_PENGURUS)` |
| Expression | JABATAN_PENGURUS | string(255) | `UPPER(I_JABATAN_PENGURUS)` |
| Expression | TEMPAT_PENDIRIAN | string(255) | `UPPER(I_TEMPAT_PENDIRIAN)` |
| Expression | ACCOUNT_OFFICER | string(255) | `UPPER(I_ACCOUNT_OFFICER)` |
| Expression | TIPE_NASABAH | string(255) | `UPPER(I_TIPE_NASABAH)` |
| Expression | STATUS_PEKERJAAN | string(255) | `UPPER(I_STATUS_PEKERJAAN)` |
| Expression | NAMA_PERUSAHAAN_1 | string(255) | `UPPER(I_NAMA_PERUSAHAAN_1)` |
| Expression | GOLONGAN_NASABAH_SID | string(255) | `UPPER(I_GOLONGAN_NASABAH_SID)` |
| Expression | BAHASA_YANG_DIGUNAKAN | string(255) | `UPPER(I_BAHASA_YANG_DIGUNAKAN)` |
| Expression | AGAMA | string(255) | `UPPER(I_AGAMA)` |
| Expression | KELOMPOK_NASABAH | string(255) | `UPPER(I_KELOMPOK_NASABAH)` |
| Expression | RISK_PROFILE | string(255) | `UPPER(I_RISK_PROFILE)` |
| Expression | CONSENT_NASABAH | string(255) | `UPPER(I_CONSENT_NASABAH)` |
| Expression | NO_ALTERNATE | string(255) | `UPPER(I_NO_ALTERNATE)` |
| Expression | KODE_CABANG | string(255) | `UPPER(I_KODE_CABANG)` |
| Expression | CABANG_STAFF_BEKERJA | string(255) | `UPPER(I_CABANG_STAFF_BEKERJA)` |
| Expression | LAPORAN_KEUANGAN | string(255) | `UPPER(I_LAPORAN_KEUANGAN)` |
| Expression | PENDUDUK | string(255) | `UPPER(I_PENDUDUK)` |
| Expression | NIP_KARYAWAN | string(255) | `UPPER(I_NIP_KARYAWAN)` |
| Expression | STATUS_CIF_TERPAKAI | string(255) | `UPPER(I_STATUS_CIF_TERPAKAI)` |
| Expression | FLAG_PAJAK | string(255) | `UPPER(I_FLAG_PAJAK)` |
| Expression | BIDANG_USAHA_BD | string(255) | `UPPER(I_BIDANG_USAHA_BD)` |
| Expression | NAMA_WALI | string(255) | `UPPER(I_NAMA_WALI)` |
| Expression | MAINCUS | string(255) | `IIF(ISNULL(I_MAINCUS), CIF, I_MAINCUS)` |

## Target `STG_CORE_BANKING`

DB columns: 107, mapped: 107, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | nvarchar2(255) | REPL_CORE_BANKING.CIF | Expression2.CIF = CIF |
| PRIORITY | string(255) | nvarchar2(255) | REPL_CORE_BANKING.PRIORITY | Expression2.PRIORITY = PRIORITY; Expression.PRIORITY = IIF(I_PRIORITY = '0', 'N', IIF(I_PRIORITY='1','Y', I_PRIORITY)) |
| NO_TLP_HP | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_TLP_HP | Expression.NO_TLP_HP = NO_TLP_HP; Expression.Output = IIF( ISNULL(NO_TLP_HP) OR LENGTH(NO_TLP_HP) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHAR... |
| ALAMAT | string(255) | nvarchar2(255) | REPL_CORE_BANKING.ALAMAT | Standardizer.NEW_ALAMAT <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.NEW_ALAMAT = RTRIM(LTRIM(UPPER(REG_REPLACE(ALAMAT, '[\r\n\t!@#$%^*?<>"]', '')))); mapplet:mpl_alamat_new |
| DESA_KELURAHAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.DESA_KELURAHAN | Standardizer.NEW_DESA_KELURAHAN <- Standardizer2 Replace Custom Strings; Expression3.NEW_DESA_KELURAHAN = RTRIM(LTRIM(UPPER(REG_REPLACE(DESA_KELURAHAN, '[\t\r\n\!@#$%^&*?"<>]', '')))); mapplet:mpl_alamat_new |
| KECAMATAN | string(255) | nvarchar2(255) | LKP:Reference_Alamat_Indonesia.Field4, REPL_CORE_BANKING.KECAMATAN, REPL_CORE_BANKING.KODE_POS | LOOKUP Lookup_Reference_Alamat_Indonesia [Reference_Alamat_Indonesia] on Field1 = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))); mapplet:mpl_alamat_new |
| PROVINSI | string(255) | nvarchar2(255) | LKP:Reference_Alamat_Indonesia.Field2, REPL_CORE_BANKING.KODE_POS, REPL_CORE_BANKING.PROVINSI | LOOKUP Lookup_Reference_Alamat_Indonesia [Reference_Alamat_Indonesia] on Field1 = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))); mapplet:mpl_alamat_new |
| KABUPATEN | string(255) | nvarchar2(255) | LKP:Reference_Alamat_Indonesia.Field3, REPL_CORE_BANKING.KABUPATEN, REPL_CORE_BANKING.KODE_POS | LOOKUP Lookup_Reference_Alamat_Indonesia [Reference_Alamat_Indonesia] on Field1 = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))); mapplet:mpl_alamat_new |
| KODE_POS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KODE_POS | Expression.O_KODE_POS = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))); mapplet:mpl_alamat_new |
| NEGARA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NEGARA | Expression.NEGARA = NEGARA; Standardizer.NEGARA <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; mapplet:mpl_kode_negara |
| SUMBER_DANA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.SUMBER_DANA | Standardizer.O_SUMBER_DANA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEuLVzEfG7z-AauAse1A; Expression.O_SUMBER_DANA = IIF(ISNULL(SUMBER_DANA) OR LTRIM(SUMBER_DANA) = '', NULL, UPPER(SUMBER_DANA)); mapplet:mpl_sumber_dana |
| JUMLAH_SUMBER_DANA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JUMLAH_SUMBER_DANA | Expression.JUMLAH_SUMBER_DANA = JUMLAH_SUMBER_DANA; Expression.O_JUMLAH_SUMBER_DANA = REG_REPLACE(REG_REPLACE(UPPER(JUMLAH_SUMBER_DANA),'[!@#$%&*()?/""]',''), CHR(39), ''); mapplet:mpl_spcl_chr |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_IBU_KANDUNG | Expression.NAMA_IBU_KANDUNG = NAMA_IBU_KANDUNG; Expression.OUT_NAMA_IBU_KANDUNG = RTRIM(LTRIM(REG_REPLACE(UPPER(NAMA_IBU_KANDUNG),'[\r\n\t\!@#$%&*()?/]',' '))); mapplet:mpl_nama_ibu_kandung |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_IBU_KANDUNG | Standardizer.OUT_NAMA_IBU_NO_TITLE <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLXqQbVzEfG7z-AauAse1A,Remove Reference Table Matches; Expression.NAMA_IBU_KANDUNG_NO_TITLE = IIF(ISNULL(NAMA_IBU_KANDUNG) OR LTRIM(NAMA_IBU_KANDUNG) = ... |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | REPL_CORE_BANKING.TEMPAT_LAHIR | Expression.TEMPAT_LAHIR = TEMPAT_LAHIR; Expression.O_TEMPAT_LAHIR = RTRIM(LTRIM(REG_REPLACE(REPLACESTR(1,REG_REPLACE(UPPER(TEMPAT_LAHIR),'[\r\n\\t!@#.$%,&*()_?/""-]',''), 'CIF TIDAK DIGUNAKAN', ''), CHR(39),''))); mapplet:mpl_spcl_chr |
| TGL_LAHIR | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TGL_LAHIR | Expression2.TGL_LAHIR = TGL_LAHIR; Expression.TGL_LAHIR = TGL_LAHIR |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_KELAMIN | Standardizer.O_JENIS_KELAMIN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN = UPPER(JENIS_KELAMIN); mapplet:mpl_gender |
| JENIS_PEKERJAAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_PEKERJAAN | Expression2.JENIS_PEKERJAAN = JENIS_PEKERJAAN; Expression.JENIS_PEKERJAAN = UPPER(I_JENIS_PEKERJAAN) |
| NPWP | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NPWP | Expression.NPWP = NPWP; Expression.O_NPWP = REG_REPLACE(NPWP,'[^0-9]',''); mapplet:mpl_spcl_chr_numeric |
| STATUS_PERKAWINAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_KELAMIN, REPL_CORE_BANKING.STATUS_PERKAWINAN | Expression.O_JENIS_KELAMIN = UPPER(JENIS_KELAMIN); mapplet:mpl_gender; mapplet:mpl_marital_status |
| PENDIDIKAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.PENDIDIKAN | Expression.PENDIDIKAN = UPPER(I_PENDIDIKAN); Standardizer.PENDIDIKAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:dbPC99zxEfGxNtXVNZ9-wA; mapplet:mpl_pendidikan |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_IDENTITAS, REPL_CORE_BANKING.NOMOR_IDENTITAS | Standardizer.JENIS_IDENTITAS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas; mapplet:mpl_nomor_identitas |
| JENIS_IDENTITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_IDENTITAS | Expression.JENIS_IDENTITAS = UPPER(I_JENIS_IDENTITAS); Standardizer.JENIS_IDENTITAS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas |
| WARGA_NEGARA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.WARGA_NEGARA | Standardizer.OUT_WARGA_NEGARA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; Expression.OUT_WARGA_NEGARA = IIF(UPPER(WARGA_NEGARA) = 'ID', 'ID', UPPER(WARGA_NEGARA)); mapplet:mpl_kewarganegaraan |
| GOL_NASABAH_LBUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.GOL_NASABAH_LBUS | Expression2.GOL_NASABAH_LBUS = GOL_NASABAH_LBUS; Expression.GOL_NASABAH_LBUS = UPPER(I_GOL_NASABAH_LBUS) |
| NAMA_INSTANSI | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_INSTANSI | Expression2.NAMA_INSTANSI = NAMA_INSTANSI; Expression.NAMA_INSTANSI = UPPER(I_NAMA_INSTANSI) |
| ALAMAT_PERUSAHAAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.ALAMAT_PERUSAHAAN | Standardizer.ALAMAT_PERUSAHAAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_PERUSAHAAN = REG_REPLACE(REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(ALAMAT_PERUSAHAA... |
| TANGGAL_LAHIR_BO | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TANGGAL_LAHIR_BO | Expression2.TANGGAL_LAHIR_BO = TANGGAL_LAHIR_BO; Expression.TANGGAL_LAHIR_BO = UPPER(I_TANGGAL_LAHIR_BO) |
| NO_IDENTITAS_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_IDENTITAS_BO, REPL_CORE_BANKING.NO_IDENTITAS_BO | Standardizer.JENIS_IDENTITAS_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas; mapplet:mpl_nomor_identitas |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.HUBUNGAN_NASABAH_SISWA_EXA | Expression2.HUBUNGAN_NASABAH_SISWA_EXA = HUBUNGAN_NASABAH_SISWA_EXA; Expression.HUBUNGAN_NASABAH_SISWA_EXA = UPPER(I_HUBUNGAN_NASABAH_SISWA_EXA) |
| JENIS_IDENTITAS_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_IDENTITAS_BO | Expression.JENIS_IDENTITAS_BO = UPPER(I_JENIS_IDENTITAS_BO); Standardizer.JENIS_IDENTITAS_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas |
| TEMPAT_LAHIR_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.TEMPAT_LAHIR_BO | Expression.TEMPAT_LAHIR_BO = TEMPAT_LAHIR_BO; Expression.O_TEMPAT_LAHIR_BO = REG_REPLACE(REPLACESTR(1,REG_REPLACE(UPPER(TEMPAT_LAHIR_BO),'[!@#_$%&-*.,()?/""]',''), 'CIF TIDAK DIGUNAKAN', ''), CHR(39), ''); mapplet:mpl_spcl_chr |
| PEKERJAAN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.PEKERJAAN_BO | Expression.PEKERJAAN_BO = PEKERJAAN_BO; Expression.O_PEKERJAAN_BO = REG_REPLACE(REG_REPLACE(UPPER(PEKERJAAN_BO),'[!@#$%&*()?""]',''), CHR(39), ''); mapplet:mpl_spcl_chr |
| NAMA_WALI | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_WALI | Expression.NAMA_WALI = UPPER(I_NAMA_WALI); Expression.O_NAMA_WALI = REG_REPLACE(REG_REPLACE((NAMA_WALI),'[!@#$_%&*()?""]',''), CHR(39), ''); mapplet:mpl_spcl_chr |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.ALAMAT_SESUAI_DOMISILI_BO | Standardizer.ALAMAT_SESUAI_DOMISILI_BO <- Standardizer4 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_SESUAI_DOMISILI_BO = REG_REPLACE(REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(... |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TGL_EXPIRED_ID_YYYYMMDD | Expression2.TGL_EXPIRED_ID_YYYYMMDD = TGL_EXPIRED_ID_YYYYMMDD |
| KEWARGANEGARAAN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KEWARGANEGARAAN_BO | Standardizer.OUT_KEWARGANEGARAAN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; Expression.OUT_KEWARGANEGARAAN_BO = IIF(UPPER(KEWARGANEGARAAN_BO) = 'ID', 'ID', UPPER(KEWARGANEGARAAN_BO)); mapplet:mpl_kewarga... |
| SUMBER_DANA_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.SUMBER_DANA_BO | Standardizer.O_SUMBER_DANA_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGEuLVzEfG7z-AauAse1A; Expression.O_SUMBER_DANA_BO = IIF(ISNULL(SUMBER_DANA_BO) OR LTRIM(SUMBER_DANA_BO) = '', NULL, UPPER(SUMBER_DANA_BO)); mapplet:mpl_sum... |
| NO_TELP_SELULER_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_TELP_SELULER_BO | Expression.NO_TELP_SELULER_BO = NO_TELP_SELULER_BO; Expression.Output1 = IIF( ISNULL(NO_TELP_SELULER_BO) OR LENGTH(NO_TELP_SELULER_BO) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TELP_SELU... |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.ALAMAT_TEMPAT_KERJA_BO | Standardizer.ALAMAT_TEMPAT_KERJA_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_TEMPAT_KERJA_BO = REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(ALAMAT_TEMPAT_KERJ... |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_TLP_TEMPAT_KERJA_BO | Expression.NO_TLP_TEMPAT_KERJA_BO = NO_TLP_TEMPAT_KERJA_BO; Expression.Output2 = IIF( ISNULL(NO_TLP_TEMPAT_KERJA_BO) OR LENGTH(NO_TLP_TEMPAT_KERJA_BO) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(... |
| JENIS_KELAMIN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_KELAMIN_BO | Standardizer.O_JENIS_KELAMIN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN_BO = UPPER(JENIS_KELAMIN_BO); mapplet:mpl_gender |
| STATUS_PERNIKAHAN_BO | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_KELAMIN_BO, REPL_CORE_BANKING.STATUS_PERNIKAHAN_BO | Expression.O_JENIS_KELAMIN_BO = UPPER(JENIS_KELAMIN_BO); mapplet:mpl_gender; mapplet:mpl_marital_status |
| NOMOR_IDENTITAS_PASANGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_IDENTITAS, REPL_CORE_BANKING.NOMOR_IDENTITAS_PASANGAN | Standardizer.JENIS_IDENTITAS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas; mapplet:mpl_nomor_identitas |
| NAMA_PASANGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_PASANGAN | Expression.NAMA_PASANGAN = NAMA_PASANGAN; Expression.OUTPUT_NAMA_PASANGAN = REPLACESTR(1,REG_REPLACE(UPPER(Nama_Pasangan),'[\r\n\t\!@#$%&*()?/]',''), '�', ''); mapplet:mpl_nama |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_IDENTITAS | Expression.NAMA_IDENTITAS = NAMA_IDENTITAS; Expression.OUTPUT_NAMA_IDENTITAS = REPLACESTR(1,REG_REPLACE(UPPER(NAMA_IDENTITAS),'[\r\n\t\!@#$%&*()?/]',''), '�', ''); mapplet:mpl_nama |
| NAMA_LENGKAP | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_LENGKAP | Standardizer.output <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLXqQbVzEfG7z-AauAse1A,Remove Reference Table Matches; Expression.OUTPUT_NAMALENGKAP = REG_REPLACE(REPLACESTR(1,REG_REPLACE(NAMA_LENGKAP,'[\r\n\t\!@#$_%&*()?/""]','')... |
| NO_AKTA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_AKTA | Expression2.NO_AKTA = NO_AKTA; Expression.NO_AKTA = UPPER(I_NO_AKTA) |
| TGL_AKTA | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TGL_AKTA | Expression2.TGL_AKTA = TGL_AKTA |
| NO_SIUP_NO_LEGALITAS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_SIUP_NO_LEGALITAS | Expression2.NO_SIUP_NO_LEGALITAS = NO_SIUP_NO_LEGALITAS; Expression.NO_SIUP_NO_LEGALITAS = UPPER(I_NO_SIUP_NO_LEGALITAS) |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TGL_TERBIT_SIUP_LEGALITAS | Expression2.TGL_TERBIT_SIUP_LEGALITAS = TGL_TERBIT_SIUP_LEGALITAS |
| NO_TELP_KANTOR | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_TELP_KANTOR | Expression.NO_TELP_KANTOR = NO_TELP_KANTOR; Expression.Output3 = IIF( ISNULL(NO_TELP_KANTOR) OR LENGTH(NO_TELP_KANTOR) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), ... |
| BIDANG_USAHA_BD | string(255) | nvarchar2(255) | REPL_CORE_BANKING.BIDANG_USAHA_BD | Expression2.BIDANG_USAHA_BD = BIDANG_USAHA_BD; Expression.BIDANG_USAHA_BD = UPPER(I_BIDANG_USAHA_BD) |
| BENTUK_BADAN_USAHA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.BENTUK_BADAN_USAHA | Expression2.BENTUK_BADAN_USAHA = BENTUK_BADAN_USAHA; Expression.BENTUK_BADAN_USAHA = UPPER(I_BENTUK_BADAN_USAHA) |
| NAMA_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_PENGURUS | Expression.NAMA_PENGURUS = UPPER(I_NAMA_PENGURUS); Expression.OUTPUT_NAMA_PENGURUS = LTRIM(REG_REPLACE(UPPER(NAMA_PENGURUS),'[\r\n\t\!@#$%&*()?/]',' ')); mapplet:mpl_nama |
| NOMOR_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_IDENTITAS_PENGURUS, REPL_CORE_BANKING.NOMOR_IDENTITAS_PENGURUS | Standardizer.JENIS_IDENTITAS_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas; mapplet:mpl_nomor_identitas |
| JENIS_KELAMIN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_KELAMIN_PENGURUS | Standardizer.O_JENIS_KELAMIN_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN_PENGURUS = UPPER(JENIS_KELAMIN_PENGURUS); mapplet:mpl_gender |
| ALAMAT_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.ALAMAT_PENGURUS | Standardizer.ALAMAT_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_PENGURUS = REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(ALAMAT_PENGURUS), 'ALAMAT', ''),... |
| KOTA_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KOTA_PENGURUS | Expression.KOTA_PENGURUS = KOTA_PENGURUS; Standardizer.KOTA_PENGURUS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:uNxPIeMvEfG7Bjwn97Umgw; mapplet:mpl_kota_pengurus |
| TEMPAT_LAHIR_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.TEMPAT_LAHIR_PENGURUS | Expression2.TEMPAT_LAHIR_PENGURUS = TEMPAT_LAHIR_PENGURUS; Expression.TEMPAT_LAHIR_PENGURUS = UPPER(I_TEMPAT_LAHIR_PENGURUS) |
| TGL_LAHIR_PENGURUS | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TGL_LAHIR_PENGURUS | Expression2.TGL_LAHIR_PENGURUS = TGL_LAHIR_PENGURUS |
| NEGARA_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NEGARA_PENGURUS | Expression.NEGARA_PENGURUS = NEGARA_PENGURUS; Standardizer.NEGARA_PENGURUS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; mapplet:mpl_kode_negara |
| KEWARGANEGARAAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KEWARGANEGARAAN_PENGURUS | Expression.KEWARGANEGARAAN_PENGURUS = KEWARGANEGARAAN_PENGURUS; Expression.OUT_KEWARGANEGARAAN_PENGURUS = IIF(ISNULL(KEWARGANEGARAAN_PENGURUS) OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS)))='',NULL, IIF( UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='ID' OR... |
| JENIS_IDENTITAS_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_IDENTITAS_PENGURUS | Expression.JENIS_IDENTITAS_PENGURUS = UPPER(I_JENIS_IDENTITAS_PENGURUS); Standardizer.JENIS_IDENTITAS_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_HP_PENGURUS | Expression.NO_HP_PENGURUS = NO_HP_PENGURUS; Expression.Output4 = IIF( ISNULL(NO_HP_PENGURUS) OR LENGTH(NO_HP_PENGURUS) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), ... |
| NPWP_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NPWP_PENGURUS | Expression.NPWP_PENGURUS = NPWP_PENGURUS; Expression.O_NPWP_PENGURUS = REG_REPLACE(NPWP_PENGURUS,'[^0-9]',''); mapplet:mpl_spcl_chr_numeric |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JABATAN_PENGURUS | Expression.JABATAN_PENGURUS = UPPER(I_JABATAN_PENGURUS); Standardizer.JABATAN_PENGURUS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:pkw28-JbEfGg1dkDVAkH7Q; mapplet:mpl_jabatan_pengurus |
| JENIS_PEKERJAAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JENIS_PEKERJAAN_PENGURUS | Expression2.JENIS_PEKERJAAN_PENGURUS = JENIS_PEKERJAAN_PENGURUS |
| PROVINSI_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.PROVINSI_PENGURUS | Expression.PROVINSI_PENGURUS = PROVINSI_PENGURUS; Expression.O_PROVINSI_PENGURUS = LTRIM(REPLACESTR(1,REG_REPLACE(UPPER(PROVINSI_PENGURUS),'[,.!@#$%&*/]',''), 'PROVINSI', '', 'PROPINSI', '', 'PROV', '')); mapplet:mpl_spcl_chr |
| KECAMATAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KECAMATAN_PENGURUS | Expression.KECAMATAN_PENGURUS = KECAMATAN_PENGURUS; Expression.O_KECAMATAN_PENGURUS = LTRIM(REPLACESTR(1,REG_REPLACE(UPPER(KECAMATAN_PENGURUS),'[,.!@#$%&*/]',''), 'KECAMATAN', '', 'KEC', '')); mapplet:mpl_spcl_chr |
| KELURAHAN_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KELURAHAN_PENGURUS | Expression.KELURAHAN_PENGURUS = KELURAHAN_PENGURUS; Expression.O_KELURAHAN_PENGURUS = LTRIM(REPLACESTR(1,REG_REPLACE(UPPER(KELURAHAN_PENGURUS),'[,.!@#$%&*/]',''), 'KELURAHAN', '', 'KEL', '')); mapplet:mpl_spcl_chr |
| KODE_POS_PENGURUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KODE_POS_PENGURUS | Expression.KODE_POS_PENGURUS = KODE_POS_PENGURUS; Expression.O_KODE_POS_PENGURUS = REG_REPLACE(KODE_POS_PENGURUS,'[^0-9]',''); mapplet:mpl_spcl_chr_numeric |
| TEMPAT_PENDIRIAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.TEMPAT_PENDIRIAN | Expression2.TEMPAT_PENDIRIAN = TEMPAT_PENDIRIAN; Expression.TEMPAT_PENDIRIAN = UPPER(I_TEMPAT_PENDIRIAN) |
| ACCOUNT_OFFICER | string(255) | nvarchar2(255) | REPL_CORE_BANKING.ACCOUNT_OFFICER | Expression2.ACCOUNT_OFFICER = ACCOUNT_OFFICER; Expression.ACCOUNT_OFFICER = UPPER(I_ACCOUNT_OFFICER) |
| NEGARA_1 | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NEGARA_1 | Expression.NEGARA_1 = NEGARA_1; Standardizer.NEGARA_1 <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; mapplet:mpl_kode_negara |
| NO_TELP_1 | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_TELP_1 | Expression.NO_TELP_1 = NO_TELP_1; Expression.Output5 = IIF( ISNULL(NO_TELP_1) OR LENGTH(NO_TELP_1) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHA... |
| TIPE_NASABAH | string(255) | nvarchar2(255) | REPL_CORE_BANKING.TIPE_NASABAH | Expression2.TIPE_NASABAH = TIPE_NASABAH; Expression.TIPE_NASABAH = UPPER(I_TIPE_NASABAH) |
| EMAIL | string(255) | nvarchar2(255) | REPL_CORE_BANKING.EMAIL | Expression2.EMAIL = EMAIL |
| BIDANG_USAHA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.BIDANG_USAHA | Expression2.BIDANG_USAHA = BIDANG_USAHA; Expression.BIDANG_USAHA = UPPER(I_BIDANG_USAHA) |
| STATUS_PEKERJAAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.STATUS_PEKERJAAN | Expression.STATUS_PEKERJAAN = UPPER(I_STATUS_PEKERJAAN); Standardizer.STATUS_PEKERJAAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:_KY-tOI6EfGw5fUKc8RPoA; mapplet:mpl_status_pekerjaan |
| TGL_EXPIRED_ID | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TGL_EXPIRED_ID | Expression2.TGL_EXPIRED_ID = TGL_EXPIRED_ID |
| NAMA_PERUSAHAAN_1 | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NAMA_PERUSAHAAN_1 | Expression2.NAMA_PERUSAHAAN_1 = NAMA_PERUSAHAAN_1; Expression.NAMA_PERUSAHAAN_1 = UPPER(I_NAMA_PERUSAHAAN_1) |
| GOLONGAN_NASABAH_SID | string(255) | nvarchar2(255) | REPL_CORE_BANKING.GOLONGAN_NASABAH_SID | Expression2.GOLONGAN_NASABAH_SID = GOLONGAN_NASABAH_SID; Expression.GOLONGAN_NASABAH_SID = UPPER(I_GOLONGAN_NASABAH_SID) |
| BAHASA_YANG_DIGUNAKAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.BAHASA_YANG_DIGUNAKAN | Expression2.BAHASA_YANG_DIGUNAKAN = BAHASA_YANG_DIGUNAKAN; Expression.BAHASA_YANG_DIGUNAKAN = UPPER(I_BAHASA_YANG_DIGUNAKAN) |
| AGAMA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.AGAMA | Expression.AGAMA = UPPER(I_AGAMA); Standardizer.AGAMA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:Rjmewd5_EfGZ5bS-IGAxtQ; mapplet:mpl_agama |
| RT_RW | string(255) | nvarchar2(255) | REPL_CORE_BANKING.ALAMAT, REPL_CORE_BANKING.RT_RW | Expression.RT_RW = REPLACESTR(1,O_RT_RW,'OO','00'); Expression3.O_RT_RW = IIF(REG_match(UPPER(ALAMAT),'.*RT[^0-9]*([0-9]+).*')=1 AND REG_match(UPPER(ALAMAT),'.*RW[^0-9]*([0-9]+).*')=1, CONCAT(CONCAT(REG_EXTRACT(UPPER(ALAMAT),'.*RT[^0-9]*([0-9]+).*'),' / '), RE... |
| KELOMPOK_NASABAH | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KELOMPOK_NASABAH | Expression.KELOMPOK_NASABAH = UPPER(I_KELOMPOK_NASABAH); Standardizer.KELOMPOK_NASABAH <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:d3f1qecMEfGUKnQSDE78yQ; mapplet:mpl_kelompok_nasabah |
| RISK_PROFILE | string(255) | nvarchar2(255) | REPL_CORE_BANKING.RISK_PROFILE | Expression.RISK_PROFILE = UPPER(I_RISK_PROFILE); Standardizer.RISK_PROFILE <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nQzA0t5zEfGLEodm5eSBEw; mapplet:mpl_risk_profile |
| CONSENT_NASABAH | string(255) | nvarchar2(255) | REPL_CORE_BANKING.CONSENT_NASABAH | Expression2.CONSENT_NASABAH = CONSENT_NASABAH; Expression.CONSENT_NASABAH = UPPER(I_CONSENT_NASABAH) |
| UPDATE_TIME | date/time(29) | timestamp(29) | REPL_CORE_BANKING.UPDATE_TIME | Expression2.UPDATE_TIME = UPDATE_TIME |
| NO_ALTERNATE | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NO_ALTERNATE | Expression2.NO_ALTERNATE = NO_ALTERNATE; Expression.NO_ALTERNATE = UPPER(I_NO_ALTERNATE) |
| KODE_CABANG | string(255) | nvarchar2(255) | REPL_CORE_BANKING.KODE_CABANG | Expression2.KODE_CABANG = KODE_CABANG; Expression.KODE_CABANG = UPPER(I_KODE_CABANG) |
| TANGGAL_CIF | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TANGGAL_CIF | Expression2.TANGGAL_CIF = TANGGAL_CIF |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TANGGAL_LAHIR_PASANGAN | Expression2.TANGGAL_LAHIR_PASANGAN = TANGGAL_LAHIR_PASANGAN |
| JUMLAH_TANGGUNGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.JUMLAH_TANGGUNGAN | Expression.JUMLAH_TANGGUNGAN = JUMLAH_TANGGUNGAN; Expression.O_JUMLAH_TANGGUNGAN = REG_REPLACE(JUMLAH_TANGGUNGAN,'[^0-9]',''); mapplet:mpl_spcl_chr_numeric |
| CABANG_STAFF_BEKERJA | string(255) | nvarchar2(255) | REPL_CORE_BANKING.CABANG_STAFF_BEKERJA | Expression2.CABANG_STAFF_BEKERJA = CABANG_STAFF_BEKERJA; Expression.CABANG_STAFF_BEKERJA = UPPER(I_CABANG_STAFF_BEKERJA) |
| LAPORAN_KEUANGAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.LAPORAN_KEUANGAN | Expression2.LAPORAN_KEUANGAN = LAPORAN_KEUANGAN; Expression.LAPORAN_KEUANGAN = UPPER(I_LAPORAN_KEUANGAN) |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | timestamp(29) | REPL_CORE_BANKING.TGL_BERAKHIR_LEGALITAS | Expression2.TGL_BERAKHIR_LEGALITAS = TGL_BERAKHIR_LEGALITAS |
| PENDUDUK | string(255) | nvarchar2(255) | REPL_CORE_BANKING.PENDUDUK | Expression2.PENDUDUK = PENDUDUK; Expression.PENDUDUK = UPPER(I_PENDUDUK) |
| NIP_KARYAWAN | string(255) | nvarchar2(255) | REPL_CORE_BANKING.NIP_KARYAWAN | Expression2.NIP_KARYAWAN = NIP_KARYAWAN; Expression.NIP_KARYAWAN = UPPER(I_NIP_KARYAWAN) |
| STATUS_CIF_TERPAKAI | string(255) | nvarchar2(255) | REPL_CORE_BANKING.STATUS_CIF_TERPAKAI | Expression2.STATUS_CIF_TERPAKAI = STATUS_CIF_TERPAKAI; Expression.STATUS_CIF_TERPAKAI = UPPER(I_STATUS_CIF_TERPAKAI) |
| FLAG_PAJAK | string(255) | nvarchar2(255) | REPL_CORE_BANKING.FLAG_PAJAK | Expression2.FLAG_PAJAK = FLAG_PAJAK; Expression.FLAG_PAJAK = UPPER(I_FLAG_PAJAK) |
| PROCESSED_DATE | date/time(29) | timestamp(29) | (constant / system value) | Expression2.PROCESSED_DATE = SYSTIMESTAMP() |
| MAINCUS | string(255) | nvarchar2(255) | REPL_CORE_BANKING.CIF, REPL_CORE_BANKING.MAINCUS | Expression2.MAINCUS = MAINCUS; Expression.MAINCUS = IIF(ISNULL(I_MAINCUS), CIF, I_MAINCUS) |
| HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | nvarchar2(255) | REPL_CORE_BANKING.HUBUNGAN_NASABAH_DENGAN_BANK | Expression2.HUBUNGAN_NASABAH_DENGAN_BANK = HUBUNGAN_NASABAH_DENGAN_BANK; Standardizer.HUBUNGAN_NASABAH_DENGAN_BANK <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:gko-wecREfGUKnQSDE78yQ; mapplet:mpl_hubungan_nasabah |
| NAMA_PEMILIK | string(255) | varchar2(255) | REPL_CORE_BANKING.NAMA_PEMILIK | Expression2.NAMA_PEMILIK = NAMA_PEMILIK |
| NO_LEGAL_PEMILIK | string(255) | varchar2(255) | REPL_CORE_BANKING.NO_LEGAL_PEMILIK | Expression2.NO_LEGAL_PEMILIK = NO_LEGAL_PEMILIK |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-23 | Low | Pushdown optimisation is set on 10 of 285 mappings and not on the rest |
| F-27 | Low | SQL override aliases differ from source port names (positional match is OK, names misleading) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_CORE_BANKING | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
