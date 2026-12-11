# Mapping `m_cust_all_nvl_asscend_lagi`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_cust_all_nvl_asscend_lagi |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 16 |
| Target columns mapped | 114 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_CUSTOMER_ALL_BKP[("Read_CUSTOMER_ALL_BKP<br/>Source")]
  nWrite_CUSTOMER_ALL[["Write_CUSTOMER_ALL<br/>Target"]]
  nmpl_agama(["mpl_agama<br/>Mapplet"])
  nmpl_alamat_last(["mpl_alamat_last<br/>Mapplet"])
  nmpl_consent_nasabah(["mpl_consent_nasabah<br/>Mapplet"])
  nmpl_hubungan_nasabah(["mpl_hubungan_nasabah<br/>Mapplet"])
  nmpl_jabatan_pengurus(["mpl_jabatan_pengurus<br/>Mapplet"])
  nmpl_jenis_identitas(["mpl_jenis_identitas<br/>Mapplet"])
  nmpl_kelompok_nasabah(["mpl_kelompok_nasabah<br/>Mapplet"])
  nmpl_marital_status(["mpl_marital_status<br/>Mapplet"])
  nmpl_nama_pengurus(["mpl_nama_pengurus<br/>Mapplet"])
  nmpl_negara(["mpl_negara<br/>Mapplet"])
  nmpl_pendidikan(["mpl_pendidikan<br/>Mapplet"])
  nmpl_risk_profile(["mpl_risk_profile<br/>Mapplet"])
  nmpl_status_pekerjaan(["mpl_status_pekerjaan<br/>Mapplet"])
  nExpression --> nWrite_CUSTOMER_ALL
  nRead_CUSTOMER_ALL_BKP --> nExpression
  nRead_CUSTOMER_ALL_BKP --> nWrite_CUSTOMER_ALL
  nRead_CUSTOMER_ALL_BKP --> nmpl_agama
  nRead_CUSTOMER_ALL_BKP --> nmpl_alamat_last
  nRead_CUSTOMER_ALL_BKP --> nmpl_consent_nasabah
  nRead_CUSTOMER_ALL_BKP --> nmpl_hubungan_nasabah
  nRead_CUSTOMER_ALL_BKP --> nmpl_jabatan_pengurus
  nRead_CUSTOMER_ALL_BKP --> nmpl_jenis_identitas
  nRead_CUSTOMER_ALL_BKP --> nmpl_kelompok_nasabah
  nRead_CUSTOMER_ALL_BKP --> nmpl_marital_status
  nRead_CUSTOMER_ALL_BKP --> nmpl_nama_pengurus
  nRead_CUSTOMER_ALL_BKP --> nmpl_negara
  nRead_CUSTOMER_ALL_BKP --> nmpl_pendidikan
  nRead_CUSTOMER_ALL_BKP --> nmpl_risk_profile
  nRead_CUSTOMER_ALL_BKP --> nmpl_status_pekerjaan
  nmpl_agama --> nExpression
  nmpl_alamat_last --> nExpression
  nmpl_consent_nasabah --> nExpression
  nmpl_hubungan_nasabah --> nExpression
  nmpl_jabatan_pengurus --> nExpression
  nmpl_jenis_identitas --> nExpression
  nmpl_kelompok_nasabah --> nExpression
  nmpl_marital_status --> nExpression
  nmpl_nama_pengurus --> nExpression
  nmpl_negara --> nExpression
  nmpl_pendidikan --> nExpression
  nmpl_risk_profile --> nExpression
  nmpl_status_pekerjaan --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_CUSTOMER_ALL_BKP | Source | `CUSTOMER_ALL_BKP1` @ Stg_Connection, 115 ports; **SQL override** (SEMI); filter `SRC_SYSTEM NOT IN ('ASSCEND','FCOS','LOAN','DEPOSITO','TABUNGAN DAN GIRO','SUPERCIF')` |
| Write_CUSTOMER_ALL | Target | `CUSTOMER_ALL` @ Stg_Connection; load=Normal |
| Expression | Expression | 23 output expressions |
| mpl_pendidikan | Mapplet | mapplet `mpl_pendidikan` |
| mpl_risk_profile | Mapplet | mapplet `mpl_risk_profile` |
| mpl_agama | Mapplet | mapplet `mpl_agama` |
| mpl_marital_status | Mapplet | mapplet `mpl_marital_status` |
| mpl_consent_nasabah | Mapplet | mapplet `mpl_consent_nasabah` |
| mpl_alamat_last | Mapplet | mapplet `mpl_alamat_last` |
| mpl_jenis_identitas | Mapplet | mapplet `mpl_jenis_identitas` |
| mpl_status_pekerjaan | Mapplet | mapplet `mpl_status_pekerjaan` |
| mpl_jabatan_pengurus | Mapplet | mapplet `mpl_jabatan_pengurus` |
| mpl_nama_pengurus | Mapplet | mapplet `mpl_nama_pengurus` |
| mpl_kelompok_nasabah | Mapplet | mapplet `mpl_kelompok_nasabah` |
| mpl_hubungan_nasabah | Mapplet | mapplet `mpl_hubungan_nasabah` |
| mpl_negara | Mapplet | mapplet `mpl_negara` |

## Source SQL overrides

**Read_CUSTOMER_ALL_BKP** (`CUSTOMER_ALL_BKP1` @ Stg_Connection)

```sql
SELECT LAST_UPDATE_DATE,ROWID_OBJECT,CIF,PRIORITY,NO_TLP_HP,ALAMAT,DESA_KELURAHAN,KECAMATAN,PROVINSI,KABUPATEN,KODE_POS,NEGARA,SUMBER_DANA,JUMLAH_SUMBER_DANA,NAMA_IBU_KANDUNG,TEMPAT_LAHIR,TGL_LAHIR,JENIS_KELAMIN,JENIS_PEKERJAAN,NPWP,STATUS_PERKAWINAN,PENDIDIKAN,NOMOR_IDENTITAS,JENIS_IDENTITAS,WARGA_NEGARA,GOL_NASABAH_LBUS,NAMA_INSTANSI,ALAMAT_PERUSAHAAN,TANGGAL_LAHIR_BO,NO_IDENTITAS_BO,HUBUNGAN_NASABAH_SISWA_EXA,JENIS_IDENTITAS_BO,TEMPAT_LAHIR_BO,PEKERJAAN_BO,NAMA_WALI,ALAMAT_SESUAI_DOMISILI_BO,TGL_EXPIRED_ID_YYYYMMDD,KEWARGANEGARAAN_BO,SUMBER_DANA_BO,NO_TELP_SELULER_BO,ALAMAT_TEMPAT_KERJA_BO,NO_TLP_TEMPAT_KERJA_BO,JENIS_KELAMIN_BO,STATUS_PERNIKAHAN_BO,NOMOR_IDENTITAS_PASANGAN,NAMA_PASANGAN,NAMA_IDENTITAS,NAMA_LENGKAP,NO_AKTA,TGL_AKTA,NO_SIUP_NO_LEGALITAS,TGL_TERBIT_SIUP_LEGALITAS,NO_TELP_KANTOR,BIDANG_USAHA_BD,BENTUK_BADAN_USAHA,NAMA_PENGURUS,NOMOR_IDENTITAS_PENGURUS,JENIS_KELAMIN_PENGURUS,ALAMAT_PENGURUS,KOTA_PENGURUS,TEMPAT_LAHIR_PENGURUS,TGL_LAHIR_PENGURUS,NEGARA_PENGURUS,KEWARGANEGARAAN_PENGURUS,JENIS_IDENTITAS_PENGURUS,NO_HP_PENGURUS,NPWP_PENGURUS,JABATAN_PENGURUS,JENIS_PEKERJAAN_PENGURUS,PROVINSI_PENGURUS,KECAMATAN_PENGURUS,KELURAHAN_PENGURUS,KODE_POS_PENGURUS,TEMPAT_PENDIRIAN,ACCOUNT_OFFICER,NEGARA_1,NO_TELP_1,TIPE_NASABAH,EMAIL,BIDANG_USAHA,STATUS_PEKERJAAN,TGL_EXPIRED_ID,NAMA_PERUSAHAAN_1,GOLONGAN_NASABAH_SID,BAHASA_YANG_DIGUNAKAN,AGAMA,RT_RW,KELOMPOK_NASABAH,RISK_PROFILE,CONSENT_NASABAH,PROCESSED_DATE,NO_ALTERNATE,KODE_CABANG,TANGGAL_CIF,TANGGAL_LAHIR_PASANGAN,JUMLAH_TANGGUNGAN,CABANG_STAFF_BEKERJA,LAPORAN_KEUANGAN,TGL_BERAKHIR_LEGALITAS,PENDUDUK,NIP_KARYAWAN,STATUS_CIF_TERPAKAI,FLAG_PAJAK, 'ASSCEND' AS SRC_SYSTEM ,NAMA_IBU_KANDUNG_NO_TITLE,CIF_ID,IS_FINANCING,DATE_OF_FINANCING,DATE_OPEN_DEPOSITO,DATE_OPEN_CIF,NAMA_PASANGAN_NO_TITLE,MAINCUS,HUBUNGAN_NASABAH_DENGAN_BANK,NAMA_PEMILIK,NO_LEGAL_PEMILIK FROM CUSTOMER_ALL_BAK A WHERE (SRC_SYSTEM = 'FCOS ASSCEND')
AND EXISTS (SELECT 1 FROM HIST_HC_ASSCEND ZZ WHERE ZZ.CIF = A.CIF)
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | O_MAINCUS | string(255) | `IIF(SRC_SYSTEM='CORE BANKING', IIF(ISNULL(MAINCUS),CIF,MAINCUS),MAINCUS)` |
| Expression | O_LAST_UPDATE_DATE | date/time(29) | `ADD_TO_DATE(LAST_UPDATE_DATE, 'SS', 1)` |
| Expression | PENDIDIKAN | string(255) | `PENDIDIKAN` |
| Expression | RISK_PROFILE | string(255) | `RISK_PROFILE` |
| Expression | AGAMA | string(255) | `AGAMA` |
| Expression | STATUS_PERKAWINAN | string(50) | `STATUS_PERKAWINAN` |
| Expression | STATUS_PERNIKAHAN_BO | string(50) | `STATUS_PERNIKAHAN_BO` |
| Expression | CONSENT_NASABAH | string(255) | `CONSENT_NASABAH` |
| Expression | PROVINSI | string(255) | `PROVINSI` |
| Expression | KABUPATEN | string(255) | `KABUPATEN` |
| Expression | JENIS_IDENTITAS | string(255) | `JENIS_IDENTITAS` |
| Expression | JENIS_IDENTITAS_BO | string(255) | `JENIS_IDENTITAS_BO` |
| Expression | JENIS_IDENTITAS_PENGURUS | string(255) | `JENIS_IDENTITAS_PENGURUS` |
| Expression | STATUS_PEKERJAAN | string(255) | `STATUS_PEKERJAAN` |
| Expression | JABATAN_PENGURUS | string(255) | `JABATAN_PENGURUS` |
| Expression | NAMA_PENGURUS | string(255) | `NAMA_PENGURUS` |
| Expression | KELOMPOK_NASABAH | string(255) | `KELOMPOK_NASABAH` |
| Expression | HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | `HUBUNGAN_NASABAH_DENGAN_BANK` |
| Expression | NEGARA | string(255) | `NEGARA` |
| Expression | NEGARA_1 | string(255) | `NEGARA_1` |
| Expression | WARGA_NEGARA | string(255) | `WARGA_NEGARA` |
| Expression | KEWARGANEGARAAN_BO | string(255) | `KEWARGANEGARAAN_BO` |
| Expression | NEGARA_PENGURUS | string(255) | `NEGARA_PENGURUS` |

## Target `CUSTOMER_ALL`

DB columns: 115, mapped: 114, primary key: **none defined**

**Unmapped DB columns:** ROWID_OBJECT (NOT NULL)

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.CIF |  |
| PRIORITY | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.PRIORITY |  |
| NO_TLP_HP | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_TLP_HP |  |
| ALAMAT | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.ALAMAT |  |
| DESA_KELURAHAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KECAMATAN |  |
| KODE_POS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KODE_POS |  |
| SUMBER_DANA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_KELAMIN |  |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_PEKERJAAN |  |
| NPWP | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NPWP |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NOMOR_IDENTITAS |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.HUBUNGAN_NASABAH_SISWA_EXA |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TGL_EXPIRED_ID_YYYYMMDD |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_KELAMIN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_IDENTITAS |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_LENGKAP |  |
| NO_AKTA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_AKTA |  |
| TGL_AKTA | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.BENTUK_BADAN_USAHA |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TGL_LAHIR_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KEWARGANEGARAAN_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NPWP_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.ACCOUNT_OFFICER |  |
| NO_TELP_1 | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.TIPE_NASABAH |  |
| EMAIL | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.EMAIL |  |
| BIDANG_USAHA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.BIDANG_USAHA |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.BAHASA_YANG_DIGUNAKAN |  |
| RT_RW | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.RT_RW |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | CUSTOMER_ALL_BKP1.PROCESSED_DATE |  |
| NO_ALTERNATE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | CUSTOMER_ALL_BKP1.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.FLAG_PAJAK |  |
| SRC_SYSTEM | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.SRC_SYSTEM |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_IBU_KANDUNG_NO_TITLE |  |
| CIF_ID | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.CIF_ID |  |
| IS_FINANCING | string(2) | varchar2(2) | CUSTOMER_ALL_BKP1.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.DATE_OF_FINANCING |  |
| DATE_OPEN_DEPOSITO | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.DATE_OPEN_DEPOSITO |  |
| DATE_OPEN_CIF | date/time(29) | date(19) | CUSTOMER_ALL_BKP1.DATE_OPEN_CIF |  |
| NAMA_PASANGAN_NO_TITLE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_PASANGAN_NO_TITLE |  |
| NAMA_PEMILIK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_PEMILIK |  |
| NO_LEGAL_PEMILIK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NO_LEGAL_PEMILIK |  |
| MAINCUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.CIF, CUSTOMER_ALL_BKP1.MAINCUS, CUSTOMER_ALL_BKP1.SRC_SYSTEM | Expression.O_MAINCUS = IIF(SRC_SYSTEM='CORE BANKING', IIF(ISNULL(MAINCUS),CIF,MAINCUS),MAINCUS) |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | CUSTOMER_ALL_BKP1.LAST_UPDATE_DATE | Expression.O_LAST_UPDATE_DATE = ADD_TO_DATE(LAST_UPDATE_DATE, 'SS', 1) |
| PENDIDIKAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.PENDIDIKAN | Expression.PENDIDIKAN = PENDIDIKAN; Standardizer.PENDIDIKAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:dbPC99zxEfGxNtXVNZ9-wA; mapplet:mpl_pendidikan |
| RISK_PROFILE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.RISK_PROFILE | Expression.RISK_PROFILE = RISK_PROFILE; Standardizer.RISK_PROFILE <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nQzA0t5zEfGLEodm5eSBEw; mapplet:mpl_risk_profile |
| AGAMA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.AGAMA | Expression.AGAMA = AGAMA; Standardizer.AGAMA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:Rjmewd5_EfGZ5bS-IGAxtQ; mapplet:mpl_agama |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_KELAMIN, CUSTOMER_ALL_BKP1.STATUS_PERKAWINAN | Standardizer.OUT_STATUS_PERKAWINAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.OUT_STATUS_PERKAWINAN = IIF( UPPER(STATUS_PERKAWINAN) = 'DUDA/JANDA', IIF(JENIS_KELAMIN = 'FEMALE', 'WIDOWED', IIF(JE... |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_KELAMIN_BO, CUSTOMER_ALL_BKP1.STATUS_PERNIKAHAN_BO | Standardizer.OUT_STATUS_PERNIKAHAN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.OUT_STATUS_PERNIKAHAN_BO = IIF( UPPER(STATUS_PERNIKAHAN_BO) = 'DUDA/JANDA', IIF(JENIS_KELAMIN_BO = 'FEMALE', 'WIDO... |
| CONSENT_NASABAH | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.CONSENT_NASABAH, CUSTOMER_ALL_BKP1.SRC_SYSTEM | Expression.CONSENT_NASABAH = CONSENT_NASABAH; Expression.O_CONSENT_NASABAH = IIF(SRC_SYSTEM = 'EXA', NULL,IIF(IN(CONSENT_NASABAH,'MEMBERIKAN DAN/ATAU MENYEBARL','MENERIMA INFORMASI PROGRAM/PR'),REG_REPLACE(REG_REPLACE(CONSENT_NASABAH, 'MEMBERIKAN DAN/ATAU MENY... |
| PROVINSI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KODE_POS, CUSTOMER_ALL_BKP1.PROVINSI, LKP:Reference_Alamat_Indonesia.Field2 | LOOKUP Lookup_Reference_Alamat_Gabungan [Reference_Alamat_Indonesia] on Field1 = KODE_POS1; Expression.KODE_POS = KODE_POS; mapplet:mpl_alamat_last |
| KABUPATEN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KABUPATEN, CUSTOMER_ALL_BKP1.KODE_POS, LKP:Reference_Alamat_Indonesia.Field3 | LOOKUP Lookup_Reference_Alamat_Gabungan [Reference_Alamat_Indonesia] on Field1 = KODE_POS1; Expression.KODE_POS = KODE_POS; mapplet:mpl_alamat_last |
| JENIS_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_IDENTITAS | Expression.JENIS_IDENTITAS = JENIS_IDENTITAS; Standardizer.JENIS_IDENTITAS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_IDENTITAS_PENGURUS | Expression.JENIS_IDENTITAS_PENGURUS = JENIS_IDENTITAS_PENGURUS; Standardizer.JENIS_IDENTITAS_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JENIS_IDENTITAS_BO | Expression.JENIS_IDENTITAS_BO = JENIS_IDENTITAS_BO; Standardizer.JENIS_IDENTITAS_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA; mapplet:mpl_jenis_identitas |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.STATUS_PEKERJAAN | Expression.STATUS_PEKERJAAN = STATUS_PEKERJAAN; Standardizer.STATUS_PEKERJAAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:_KY-tOI6EfGw5fUKc8RPoA; mapplet:mpl_status_pekerjaan |
| JABATAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.JABATAN_PENGURUS | Expression.JABATAN_PENGURUS = JABATAN_PENGURUS; Standardizer.JABATAN_PENGURUS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:pkw28-JbEfGg1dkDVAkH7Q; mapplet:mpl_jabatan_pengurus |
| NAMA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NAMA_PENGURUS | Expression.NAMA_PENGURUS = NAMA_PENGURUS; Expression.O_NAMA_PENGURUS = REPLACESTR(1,REG_REPLACE(UPPER(NAMA_PENGURUS),'[\r\n\t\!@#$%&*()?/""]',''), '�', ''); mapplet:mpl_nama_pengurus |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KELOMPOK_NASABAH | Expression.KELOMPOK_NASABAH = KELOMPOK_NASABAH; Standardizer.KELOMPOK_NASABAH <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:d3f1qecMEfGUKnQSDE78yQ; mapplet:mpl_kelompok_nasabah |
| HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.HUBUNGAN_NASABAH_DENGAN_BANK | Expression.HUBUNGAN_NASABAH_DENGAN_BANK = HUBUNGAN_NASABAH_DENGAN_BANK; Standardizer.HUBUNGAN_NASABAH_DENGAN_BANK <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:gko-wecREfGUKnQSDE78yQ; mapplet:mpl_hubungan_nasabah |
| NEGARA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NEGARA | Expression.NEGARA = NEGARA; Standardizer.NEGARA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q; mapplet:mpl_negara |
| NEGARA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NEGARA_PENGURUS | Expression.NEGARA_PENGURUS = NEGARA_PENGURUS; Standardizer.NEGARA_PENGURUS <- Standardizer5 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q; mapplet:mpl_negara |
| NEGARA_1 | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.NEGARA_1 | Expression.NEGARA_1 = NEGARA_1; Standardizer.NEGARA_1 <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q; mapplet:mpl_negara |
| WARGA_NEGARA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.WARGA_NEGARA | Expression.WARGA_NEGARA = WARGA_NEGARA; Standardizer.WARGA_NEGARA <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q; mapplet:mpl_negara |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP1.KEWARGANEGARAAN_BO | Expression.KEWARGANEGARAAN_BO = KEWARGANEGARAAN_BO; Standardizer.KEWARGANEGARAAN_BO <- Standardizer4 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q; mapplet:mpl_negara |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-10 | Medium | NOT NULL ROWID_OBJECT is not mapped in 79 targets (94 mapping/target pairs) |
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_cust_all_nvl_asscend_lagi | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
