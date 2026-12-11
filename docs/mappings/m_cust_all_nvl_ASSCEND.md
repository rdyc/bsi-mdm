# Mapping `m_cust_all_nvl_ASSCEND`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_cust_all_nvl_ASSCEND |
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
| Transformations | 8 |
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
  nmpl_consent_nasabah(["mpl_consent_nasabah<br/>Mapplet"])
  nmpl_marital_status(["mpl_marital_status<br/>Mapplet"])
  nmpl_pendidikan(["mpl_pendidikan<br/>Mapplet"])
  nmpl_risk_profile(["mpl_risk_profile<br/>Mapplet"])
  nExpression --> nWrite_CUSTOMER_ALL
  nRead_CUSTOMER_ALL_BKP --> nExpression
  nRead_CUSTOMER_ALL_BKP --> nWrite_CUSTOMER_ALL
  nRead_CUSTOMER_ALL_BKP --> nmpl_agama
  nRead_CUSTOMER_ALL_BKP --> nmpl_consent_nasabah
  nRead_CUSTOMER_ALL_BKP --> nmpl_marital_status
  nRead_CUSTOMER_ALL_BKP --> nmpl_pendidikan
  nRead_CUSTOMER_ALL_BKP --> nmpl_risk_profile
  nmpl_agama --> nExpression
  nmpl_consent_nasabah --> nExpression
  nmpl_marital_status --> nExpression
  nmpl_pendidikan --> nExpression
  nmpl_risk_profile --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_CUSTOMER_ALL_BKP | Source | `CUSTOMER_ALL_BKP` @ Stg_Connection, 115 ports; **SQL override** (FULL); filter `SRC_SYSTEM = 'FCOS ASSCEND'` |
| Write_CUSTOMER_ALL | Target | `CUSTOMER_ALL` @ Stg_Connection; load=Normal |
| Expression | Expression | 8 output expressions |
| mpl_pendidikan | Mapplet | mapplet `mpl_pendidikan` |
| mpl_risk_profile | Mapplet | mapplet `mpl_risk_profile` |
| mpl_agama | Mapplet | mapplet `mpl_agama` |
| mpl_marital_status | Mapplet | mapplet `mpl_marital_status` |
| mpl_consent_nasabah | Mapplet | mapplet `mpl_consent_nasabah` |

## Source SQL overrides

**Read_CUSTOMER_ALL_BKP** (`CUSTOMER_ALL_BKP` @ Stg_Connection)

```sql
SELECT LAST_UPDATE_DATE,ROWID_OBJECT,CIF,PRIORITY,NO_TLP_HP,ALAMAT,DESA_KELURAHAN,KECAMATAN,PROVINSI,KABUPATEN,KODE_POS,NEGARA,SUMBER_DANA,JUMLAH_SUMBER_DANA,NAMA_IBU_KANDUNG,TEMPAT_LAHIR,TGL_LAHIR,JENIS_KELAMIN,JENIS_PEKERJAAN,NPWP,STATUS_PERKAWINAN,PENDIDIKAN,NOMOR_IDENTITAS,JENIS_IDENTITAS,WARGA_NEGARA,GOL_NASABAH_LBUS,NAMA_INSTANSI,ALAMAT_PERUSAHAAN,TANGGAL_LAHIR_BO,NO_IDENTITAS_BO,HUBUNGAN_NASABAH_SISWA_EXA,JENIS_IDENTITAS_BO,TEMPAT_LAHIR_BO,PEKERJAAN_BO,NAMA_WALI,ALAMAT_SESUAI_DOMISILI_BO,TGL_EXPIRED_ID_YYYYMMDD,KEWARGANEGARAAN_BO,SUMBER_DANA_BO,NO_TELP_SELULER_BO,ALAMAT_TEMPAT_KERJA_BO,NO_TLP_TEMPAT_KERJA_BO,JENIS_KELAMIN_BO,STATUS_PERNIKAHAN_BO,NOMOR_IDENTITAS_PASANGAN,NAMA_PASANGAN,NAMA_IDENTITAS,NAMA_LENGKAP,NO_AKTA,TGL_AKTA,NO_SIUP_NO_LEGALITAS,TGL_TERBIT_SIUP_LEGALITAS,NO_TELP_KANTOR,BIDANG_USAHA_BD,BENTUK_BADAN_USAHA,NAMA_PENGURUS,NOMOR_IDENTITAS_PENGURUS,JENIS_KELAMIN_PENGURUS,ALAMAT_PENGURUS,KOTA_PENGURUS,TEMPAT_LAHIR_PENGURUS,TGL_LAHIR_PENGURUS,NEGARA_PENGURUS,KEWARGANEGARAAN_PENGURUS,JENIS_IDENTITAS_PENGURUS,NO_HP_PENGURUS,NPWP_PENGURUS,JABATAN_PENGURUS,JENIS_PEKERJAAN_PENGURUS,PROVINSI_PENGURUS,KECAMATAN_PENGURUS,KELURAHAN_PENGURUS,KODE_POS_PENGURUS,TEMPAT_PENDIRIAN,ACCOUNT_OFFICER,NEGARA_1,NO_TELP_1,TIPE_NASABAH,EMAIL,BIDANG_USAHA,STATUS_PEKERJAAN,TGL_EXPIRED_ID,NAMA_PERUSAHAAN_1,GOLONGAN_NASABAH_SID,BAHASA_YANG_DIGUNAKAN,AGAMA,RT_RW,KELOMPOK_NASABAH,RISK_PROFILE,CONSENT_NASABAH,PROCESSED_DATE,NO_ALTERNATE,KODE_CABANG,TANGGAL_CIF,TANGGAL_LAHIR_PASANGAN,JUMLAH_TANGGUNGAN,CABANG_STAFF_BEKERJA,LAPORAN_KEUANGAN,TGL_BERAKHIR_LEGALITAS,PENDUDUK,NIP_KARYAWAN,STATUS_CIF_TERPAKAI,FLAG_PAJAK, 'ASSCEND' AS SRC_SYSTEM ,NAMA_IBU_KANDUNG_NO_TITLE,CIF_ID,IS_FINANCING,DATE_OF_FINANCING,DATE_OPEN_DEPOSITO,DATE_OPEN_CIF,NAMA_PASANGAN_NO_TITLE,MAINCUS,HUBUNGAN_NASABAH_DENGAN_BANK,NAMA_PEMILIK,NO_LEGAL_PEMILIK FROM CUSTOMER_ALL_BKP A WHERE (SRC_SYSTEM = 'FCOS ASSCEND')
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

## Target `CUSTOMER_ALL`

DB columns: 115, mapped: 114, primary key: **none defined**

**Unmapped DB columns:** ROWID_OBJECT (NOT NULL)

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.CIF |  |
| PRIORITY | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.PRIORITY |  |
| NO_TLP_HP | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_TLP_HP |  |
| ALAMAT | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.ALAMAT |  |
| DESA_KELURAHAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KECAMATAN |  |
| PROVINSI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.PROVINSI |  |
| KABUPATEN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KABUPATEN |  |
| KODE_POS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KODE_POS |  |
| NEGARA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NEGARA |  |
| SUMBER_DANA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_KELAMIN |  |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_PEKERJAAN |  |
| NPWP | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NPWP |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_KELAMIN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_IDENTITAS |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_LENGKAP |  |
| NO_AKTA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_AKTA |  |
| TGL_AKTA | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NEGARA_1 |  |
| NO_TELP_1 | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.TIPE_NASABAH |  |
| EMAIL | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.EMAIL |  |
| BIDANG_USAHA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.BAHASA_YANG_DIGUNAKAN |  |
| RT_RW | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KELOMPOK_NASABAH |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | CUSTOMER_ALL_BKP.PROCESSED_DATE |  |
| NO_ALTERNATE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | CUSTOMER_ALL_BKP.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | CUSTOMER_ALL_BKP.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.FLAG_PAJAK |  |
| SRC_SYSTEM | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.SRC_SYSTEM |  |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_IBU_KANDUNG_NO_TITLE |  |
| CIF_ID | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.CIF_ID |  |
| IS_FINANCING | string(2) | varchar2(2) | CUSTOMER_ALL_BKP.IS_FINANCING |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | CUSTOMER_ALL_BKP.DATE_OF_FINANCING |  |
| DATE_OPEN_DEPOSITO | date/time(29) | date(19) | CUSTOMER_ALL_BKP.DATE_OPEN_DEPOSITO |  |
| DATE_OPEN_CIF | date/time(29) | date(19) | CUSTOMER_ALL_BKP.DATE_OPEN_CIF |  |
| NAMA_PASANGAN_NO_TITLE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_PASANGAN_NO_TITLE |  |
| HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.HUBUNGAN_NASABAH_DENGAN_BANK |  |
| NAMA_PEMILIK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NAMA_PEMILIK |  |
| NO_LEGAL_PEMILIK | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.NO_LEGAL_PEMILIK |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | CUSTOMER_ALL_BKP.LAST_UPDATE_DATE | Expression.O_LAST_UPDATE_DATE = ADD_TO_DATE(LAST_UPDATE_DATE, 'SS', 1) |
| MAINCUS | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.MAINCUS |  |
| PENDIDIKAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.PENDIDIKAN | Expression.PENDIDIKAN = PENDIDIKAN; Standardizer.PENDIDIKAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:dbPC99zxEfGxNtXVNZ9-wA; mapplet:mpl_pendidikan |
| RISK_PROFILE | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.RISK_PROFILE | Expression.RISK_PROFILE = RISK_PROFILE; Standardizer.RISK_PROFILE <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nQzA0t5zEfGLEodm5eSBEw; mapplet:mpl_risk_profile |
| AGAMA | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.AGAMA | Expression.AGAMA = AGAMA; Standardizer.AGAMA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:Rjmewd5_EfGZ5bS-IGAxtQ; mapplet:mpl_agama |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_KELAMIN, CUSTOMER_ALL_BKP.STATUS_PERKAWINAN | Standardizer.OUT_STATUS_PERKAWINAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.OUT_STATUS_PERKAWINAN = IIF( UPPER(STATUS_PERKAWINAN) = 'DUDA/JANDA', IIF(JENIS_KELAMIN = 'FEMALE', 'WIDOWED', IIF(JE... |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.JENIS_KELAMIN_BO, CUSTOMER_ALL_BKP.STATUS_PERNIKAHAN_BO | Standardizer.OUT_STATUS_PERNIKAHAN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.OUT_STATUS_PERNIKAHAN_BO = IIF( UPPER(STATUS_PERNIKAHAN_BO) = 'DUDA/JANDA', IIF(JENIS_KELAMIN_BO = 'FEMALE', 'WIDO... |
| CONSENT_NASABAH | string(255) | varchar2(255) | CUSTOMER_ALL_BKP.CONSENT_NASABAH, CUSTOMER_ALL_BKP.SRC_SYSTEM | Expression.CONSENT_NASABAH = CONSENT_NASABAH; Expression.O_CONSENT_NASABAH = IIF(SRC_SYSTEM = 'EXA', NULL,IIF(IN(CONSENT_NASABAH,'MEMBERIKAN DAN/ATAU MENYEBARL','MENERIMA INFORMASI PROGRAM/PR'),REG_REPLACE(REG_REPLACE(CONSENT_NASABAH, 'MEMBERIKAN DAN/ATAU MENY... |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-10 | Medium | NOT NULL ROWID_OBJECT is not mapped in 79 targets (94 mapping/target pairs) |
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_cust_all_nvl_ASSCEND | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
