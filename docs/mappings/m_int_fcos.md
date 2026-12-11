# Mapping `m_int_fcos`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_fcos |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S10_HC_Fcos |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | wf_source_fcos |
| Transformations | 7 |
| Target columns mapped | 107 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19450101132033 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_CUST[("Read_CUST<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_HC_FCOS[["Write_REPL_HC_FCOS<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nWrite_REPL_HC_FCOS
  nExpression1 --> nUpdate_Strategy
  nRead_CUST --> nAggregator
  nRead_CUST --> nExpression
  nRead_CUST --> nWrite_REPL_HC_FCOS
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Update_Strategy | UpdateStrategy | `IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)` |
| Read_CUST | Source | `CUST` @ HASANAH_CARD_FCOS, 101 ports; **SQL override** (SEMI) |
| Write_REPL_HC_FCOS | Target | `REPL_HC_FCOS` @ Stg_Connection; load=Normal; truncate; preSQL `CALL SP_REPL_SURROUNDING_STATUS ('wf_source_fcos','m_int_fcos', 'IN PROGRESS');` |
| Write_TABLE_REFRESH_CONTROL | Target | `TABLE_REFRESH_CONTROL` @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |

## Source SQL overrides

**Read_CUST** (`CUST` @ HASANAH_CARD_FCOS)

```sql
SELECT
 CASE 
 WHEN LEN(C.CU_CARDLINK_CIF) = 16 
 AND SUBSTRING(C.CU_CARDLINK_CIF, 1, 8) = '00000000' 
 THEN SUBSTRING(C.CU_CARDLINK_CIF, 9, 8) 
 ELSE C.CU_CARDLINK_CIF 
 END AS CIF

 , CAST(NULL AS NVARCHAR(255)) AS PRIORITY
 , C.CU_HP AS NO_TLP_HP
 , C.CU_HM_ADDR1 AS ALAMAT
 , C.CU_HM_KEL AS DESA_KELURAHAN
 , C.CU_HM_KEC AS KECAMATAN
 , CAST(NULL AS NVARCHAR(255)) AS PROVINSI 
 , C.CU_HM_KOTA AS KABUPATEN
 , C.CU_HM_KODEPOS AS KODE_POS
 , CAST(NULL AS NVARCHAR(255)) AS NEGARA 
 , CAST(NULL AS NVARCHAR(255)) AS SUMBER_DANA 
 , CAST(NULL AS NVARCHAR(255)) AS JUMLAH_SUMBER_DANA 
 , C.CU_IBUKANDUNG AS NAMA_IBU_KANDUNG
 , C.CU_POB AS TEMPAT_LAHIR

 /* TANGGAL LAHIR */
 , CASE 
WHEN 
 ISDATE(C.CU_DOB )=1 
THEN 
 CAST (C.CU_DOB AS DATE)
WHEN
 ISDATE(concat(SUBSTRING(C.CU_DOB ,5,4), SUBSTRING(C.CU_DOB ,3,2),SUBSTRING(C.CU_DOB ,1,2)) )=1 
THEN 
 CAST(concat(SUBSTRING(C.CU_DOB ,5,4), SUBSTRING(C.CU_DOB ,3,2),SUBSTRING(C.CU_DOB ,1,2)) AS DATE) 
ELSE 
 NULL
END AS TGL_LAHIR

 , (SELECT B.SEX_DESC 
 FROM RFSEX B 
 WHERE C.CU_SEX = B.SEX_CODE) AS JENIS_KELAMIN

 , C.CU_NAME AS NAMA_LENGKAP

 , (SELECT B.JOB_DESC 
 FROM RFJOB B 
 WHERE C.JOB_CODE = B.JOB_CODE) AS JENIS_PEKERJAAN

 , C.CU_NPWP AS NPWP

 , (SELECT B.MR_DESC 
 FROM RFMARITAL B 
 WHERE C.CU_MR_CODE = B.MR_CODE) AS STATUS_PERKAWINAN

 , (SELECT B.ED_DESC 
 FROM RFEDUCATION B 
 WHERE C.CU_ED_CODE = B.ED_CODE) AS PENDIDIKAN

 , C.CU_IDNO AS NOMOR_IDENTITAS
 , CAST(NULL AS NVARCHAR(255)) AS JENIS_IDENTITAS
 , C.NA_CODE AS WARGA_NEGARA 
 , CAST(NULL AS NVARCHAR(255)) AS GOL_NASABAH_LBUS
 , C.CU_OFFNAME AS NAMA_INSTANSI
 , C.CU_OFFADDR3 AS ALAMAT_PERUSAHAAN
 , CAST(NULL AS DATE) AS TANGGAL_LAHIR_BO
 , CAST(NULL AS NVARCHAR(255)) AS NO_IDENTITAS_BO
 , CAST(NULL AS NVARCHAR(255)) AS HUBUNGAN_NASABAH_SISWA_EXA
 , CAST(NULL AS NVARCHAR(255)) AS JENIS_IDENTITAS_BO
 , CAST(NULL AS NVARCHAR(255)) AS TEMPAT_LAHIR_BO
 , CAST(NULL AS NVARCHAR(255)) AS PEKERJAAN_BO
 , CAST(NULL AS NVARCHAR(255)) AS NAMA_WALI
 , CAST(NULL AS NVARCHAR(255)) AS ALAMAT_SESUAI_DOMISILI_BO
 , CAST(NULL AS DATE) AS TGL_EXPIRED_ID_YYYYMMDD
 , CAST(NULL AS NVARCHAR(255)) AS KEWARGANEGARAAN_BO
 , CAST(NULL AS NVARCHAR(255)) AS SUMBER_DANA_BO 
 , CAST(NULL AS NVARCHAR(255)) AS NO_TELP_SELULER_BO 
 , CAST(NULL AS NVARCHAR(255)) AS ALAMAT_TEMPAT_KERJA_BO 
 , CAST(NULL AS NVARCHAR(255)) AS NO_TLP_TEMPAT_KERJA_BO 
 , CAST(NULL AS NVARCHAR(255)) AS JENIS_KELAMIN_BO 
 , CAST(NULL AS NVARCHAR(255)) AS STATUS_PERNIKAHAN_BO 

 , (SELECT SPOUSE.CU_IDNO_SPOUSE 
 FROM CUST_SPOUSE SPOUSE
 WHERE C.CU_REF = SPOUSE.CU_REF) AS NOMOR_IDENTITAS_PASANGAN

 , (SELECT SPOUSE.CU_NAME_SPOUSE 
 FROM CUST_SPOUSE SPOUSE 
 WHERE C.CU_REF = SPOUSE.CU_REF) AS NAMA_PASANGAN

 , C.CU_NAME AS NAMA_IDENTITAS
 , CAST(NULL AS NVARCHAR(255)) AS NO_AKTA 
 , CAST(NULL AS DATE) AS TGL_AKTA 
 , CAST(NULL AS NVARCHAR(255)) AS NO_SIUP_NO_LEGALITAS 
 , CAST(NULL AS DATE) AS TGL_TERBIT_SIUP_LEGALITAS 

 , ISNULL(C.CU_OFFPHNAREA,'') + ISNULL(C.CU_OFFPHONE,'') AS NO_TELP_KANTOR 

 , (SELECT BU_DESC 
 FROM RFBIDANGUSAHA 
 WHERE BU_CODE = C.BU_CODE) AS BIDANG_USAHA_BD

 , CAST(NULL AS NVARCHAR(255)) AS BENTUK_BADAN_USAHA 
 , CAST(NULL AS NVARCHAR(255)) AS NAMA_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS NOMOR_IDENTITAS_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS JENIS_KELAMIN_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS ALAMAT_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS KOTA_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS TEMPAT_LAHIR_PENGURUS 
 , CAST(NULL AS DATE) AS TGL_LAHIR_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS NEGARA_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS KEWARGANEGARAAN_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS JENIS_IDENTITAS_PENGURUS 

 , C.CU_HP AS NO_HP_PENGURUS

 , CAST(NULL AS NVARCHAR(255)) AS NPWP_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS JABATAN_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS JENIS_PEKERJAAN_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS PROVINSI_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS KECAMATAN_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS KELURAHAN_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS KODE_POS_PENGURUS 
 , CAST(NULL AS NVARCHAR(255)) AS TEMPAT_PENDIRIAN 

 , A.IDSALES_1 AS ACCOUNT_OFFICER 

 , CAST(NULL AS NVARCHAR(255)) AS NEGARA_1 
 , CAST(NULL AS NVARCHAR(255)) AS NO_TELP_1 
 , CAST(NULL AS NVARCHAR(255)) AS TIPE_NASABAH 

 , C.CU_EMAIL AS EMAIL

 , CAST(NULL AS NVARCHAR(255)) AS BIDANG_USAHA
 , CAST(NULL AS NVARCHAR(255)) AS STATUS_PEKERJAAN 

 /* TANGGAL EXPIRED ID */
 , CASE 
WHEN 
 ISDATE(C.CU_KTP_EXPR )=1 
THEN 
 CAST (C.CU_KTP_EXPR AS DATE)
WHEN
 ISDATE(concat(SUBSTRING(C.CU_KTP_EXPR ,5,4), SUBSTRING(C.CU_KTP_EXPR ,3,2),SUBSTRING(C.CU_KTP_EXPR ,1,2)) )=1 
THEN 
 CAST(concat(SUBSTRING(C.CU_KTP_EXPR ,5,4), SUBSTRING(C.CU_KTP_EXPR ,3,2),SUBSTRING(C.CU_KTP_EXPR ,1,2)) AS DATE) 
ELSE 
 NULL
END AS TGL_EXPIRED_ID

 , CAST(NULL AS NVARCHAR(255)) AS NAMA_PERUSAHAAN_1 
 , CAST(NULL AS NVARCHAR(255)) AS GOLONGAN_NASABAH_SID 
 , CAST(NULL AS NVARCHAR(255)) AS BAHASA_YANG_DIGUNAKAN 

 , (SELECT B.RE_DESC 
 FROM RFRELIGION B 
 WHERE C.CU_RE_CODE = B.RE_CODE) AS AGAMA

 , CAST(NULL AS NVARCHAR(255)) AS RT_RW
 , CAST(NULL AS NVARCHAR(255)) AS KELOMPOK_NASABAH 

 , A.AML_RISKPROFILE AS RISK_PROFILE 

 , CAST(NULL AS NVARCHAR(255)) AS CONSENT_NASABAH 

 , COALESCE(AP_LASTTRDATE, AP_INPUTDATE) AS UPDATE_TIME

 , CAST(NULL AS NVARCHAR(255)) AS NO_ALTERNATE 
 , CAST(NULL AS NVARCHAR(255)) AS KODE_CABANG 
 , CAST(NULL AS DATE) AS TANGGAL_CIF 

 /* TANGGAL LAHIR PASANGAN */
 , CASE 
WHEN 
 ISDATE(
 (
 SELECT TOP 1 CU_DOB_SPOUSE 
 FROM CUST_SPOUSE 
 WHERE CU_REF = C.CU_REF
 ) 
 )=1 
THEN 
 CAST (
 (
 SELECT TOP 1 CU_DOB_SPOUSE 
 FROM CUST_SPOUSE 
 WHERE CU_REF = C.CU_REF
 )
 AS DATE)
WHEN
 ISDATE(concat(SUBSTRING(
 (
 SELECT TOP 1 CU_DOB_SPOUSE 
 FROM CUST_SPOUSE 
 WHERE CU_REF = C.CU_REF
 )
 ,5,4), 
 SUBST
-- ... truncated in this page, full text in the workbook
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression1 | ID | string(10) | `'10'` |
| Expression1 | SRC_SYSTEM | string(255) | `'FCOS'` |
| Expression1 | TABLE_NAME | string(255) | `'CUST'` |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | `LAST_UPDATE_DATE` |
| Expression1 | PROCESS_DATE | date/time(29) | `SYSTIMESTAMP()` |

## Target `REPL_HC_FCOS`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| CIF | string(255) | varchar2(255) | CUST.CIF |  |
| PRIORITY | string(255) | varchar2(255) | CUST.PRIORITY |  |
| NO_TLP_HP | string(255) | varchar2(255) | CUST.NO_TLP_HP |  |
| ALAMAT | string(255) | varchar2(255) | CUST.ALAMAT |  |
| DESA_KELURAHAN | string(255) | varchar2(255) | CUST.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | varchar2(255) | CUST.KECAMATAN |  |
| PROVINSI | string(255) | varchar2(255) | CUST.PROVINSI |  |
| KABUPATEN | string(255) | varchar2(255) | CUST.KABUPATEN |  |
| KODE_POS | string(255) | varchar2(255) | CUST.KODE_POS |  |
| NEGARA | string(255) | varchar2(255) | CUST.NEGARA |  |
| SUMBER_DANA | string(255) | varchar2(255) | CUST.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | CUST.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | CUST.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | CUST.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | CUST.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | varchar2(255) | CUST.JENIS_KELAMIN |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | CUST.NAMA_LENGKAP |  |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | CUST.JENIS_PEKERJAAN |  |
| NPWP | string(255) | varchar2(255) | CUST.NPWP |  |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | CUST.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | varchar2(255) | CUST.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | CUST.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | varchar2(255) | CUST.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | varchar2(255) | CUST.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | CUST.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | CUST.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | CUST.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | CUST.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | CUST.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | CUST.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | CUST.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | CUST.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | CUST.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | varchar2(255) | CUST.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | CUST.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | CUST.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | CUST.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | CUST.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | CUST.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUST.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUST.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | CUST.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | CUST.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | CUST.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | CUST.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | CUST.NAMA_IDENTITAS |  |
| NO_AKTA | string(255) | varchar2(255) | CUST.NO_AKTA |  |
| TGL_AKTA | date/time(29) | date(19) | CUST.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | CUST.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | CUST.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | CUST.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | CUST.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | CUST.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | varchar2(255) | CUST.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUST.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | CUST.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | CUST.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | CUST.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | CUST.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | CUST.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | varchar2(255) | CUST.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | CUST.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUST.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | CUST.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | CUST.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | varchar2(255) | CUST.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | CUST.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | CUST.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | CUST.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | CUST.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | CUST.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | CUST.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | CUST.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | varchar2(255) | CUST.NEGARA_1 |  |
| NO_TELP_1 | string(255) | varchar2(255) | CUST.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | CUST.TIPE_NASABAH |  |
| EMAIL | string(255) | varchar2(255) | CUST.EMAIL |  |
| BIDANG_USAHA | string(255) | varchar2(255) | CUST.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | CUST.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | CUST.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | CUST.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | CUST.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | CUST.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | varchar2(255) | CUST.AGAMA |  |
| RT_RW | string(255) | varchar2(255) | CUST.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | CUST.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | varchar2(255) | CUST.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | varchar2(255) | CUST.CONSENT_NASABAH |  |
| UPDATE_TIME | date/time(29) | date(19) | CUST.UPDATE_TIME |  |
| NO_ALTERNATE | string(255) | varchar2(255) | CUST.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | varchar2(255) | CUST.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | CUST.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | CUST.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | CUST.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | CUST.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | CUST.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | CUST.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | varchar2(255) | CUST.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | CUST.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | CUST.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | varchar2(255) | CUST.FLAG_PAJAK |  |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '10' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'FCOS' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'CUST' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | CUST.UPDATE_TIME | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.max_update_time = max(update_time) |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-25 | Low | Numeric/double port written to character column without explicit conversion |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_int_fcos | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
