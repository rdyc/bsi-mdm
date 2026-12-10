# Mapping `CopyOf_m_int_hc_asscend`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-CopyOf_m_int_hc_asscend |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S09_HC_Asscend |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | **none** |
| Transformations | 9 |
| Target columns mapped | 107 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19450101132033 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression1["Expression1<br/>Expression"]
  nExpression2["Expression2<br/>Expression"]
  nFilter["Filter<br/>Filter"]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_HC_ASSCEND[["Write_REPL_HC_ASSCEND<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nmpl_fraction_time(["mpl_fraction_time<br/>Mapplet"])
  nAggregator --> nExpression1
  nExpression1 --> nUpdate_Strategy
  nExpression2 --> nFilter
  nExpression2 --> nmpl_fraction_time
  nFilter --> nWrite_REPL_HC_ASSCEND
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
  nmpl_fraction_time --> nAggregator
  nmpl_fraction_time --> nFilter
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | 'TABLE_REFRESH_CONTROL' @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | 'IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)' |
| Write_REPL_HC_ASSCEND | Target | 'REPL_HC_ASSCEND' @ Stg_Connection; load=Normal; truncate; preSQL 'CALL SP_REPL_SURROUNDING_STATUS ('wf_source_hc_asscend','m_int_hc_asscend', 'IN ...' |
| Read_SCMCUSTPHC | Source | 'SCMCUSTPHC1' @ HASANAH_CARD_ASCEND, 101 ports; **SQL override** (SEMI) |
| mpl_fraction_time | Mapplet | mapplet 'mpl_fraction_time' |
| Expression2 | Expression | 2 output expressions |
| Filter | Filter | 'o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS')' |

## Source SQL overrides

**Read_SCMCUSTPHC** (`SCMCUSTPHC1` @ HASANAH_CARD_ASCEND)

```sql
SELECT
 CASE 
 WHEN LENGTH(CUST_NBR) = 16 AND SUBSTR(CUST_NBR, 1, 8) = '00000000' THEN SUBSTR(CUST_NBR, 9,8) 
 ELSE CUST_NBR 
 END 
 AS CIF
 , NULL AS PRIORITY
 , CUST_PHONE AS NO_TELP_HP
 , SUBSTR(CUST_ADDR1 || CUST_ADDR2 || CUST_ADDR3 || CUST_ADDR4, 1, 255) AS ALAMAT
 , NULL AS DESA_KELURAHAN
 , NULL AS KECAMATAN
 , CUST_ADD_PROVINCE AS PROVINSI
 , CUST_ADD_CITY AS KABUPATEN
 , CUST_ADD_ZIPCODE AS KODE_POS
 , CUST_NATIONALITY AS NEGARA
 , NULL AS SUMBER_DANA
 , NULL AS JUMLAH_SUMBER_DANA
 , CUST_MOM_NAME AS NAMA_IBU_KANDUNG
 , CUST_PLACE_OF_BIRTH AS TEMPAT_LAHIR
 , CASE 
 WHEN CUST_DTE_BIRTH IS NOT NULL
 AND LENGTH(TRIM(CUST_DTE_BIRTH)) = 8
 AND LENGTH(TRIM(TRANSLATE(CUST_DTE_BIRTH, ' ', '0123456789'))) <> 0
 AND SUBSTR(CUST_DTE_BIRTH, 5, 2) BETWEEN '01' AND '12'
 AND SUBSTR(CUST_DTE_BIRTH, 7, 2) BETWEEN '01' AND '31' 
 THEN DATE(TIMESTAMP_FORMAT(CUST_DTE_BIRTH, 'YYYYMMDD'))
 ELSE NULL
 END AS TGL_LAHIR
 , CASE CUST_SEX WHEN 0 THEN 'MALE'
 WHEN 1 THEN 'FEMALE'
 WHEN 2 THEN 'UNKNOWN'
 END AS JENIS_KELAMIN 
 , CUST_LOCAL_NAME AS NAMA_LENGKAP
 , CUST_OCC_CODE AS JENIS_PEKERJAAN
 , CUST_TAX_NBR AS NPWP
 , CASE CUST_MARITAL_ST WHEN 0 THEN 'SINGLE'
 WHEN 1 THEN 'MARRIED'
 WHEN 2 THEN 'DIVORCED'
 WHEN 3 THEN 'WIDOWER'
 WHEN 4 THEN 'SEPARATED'
 WHEN 5 THEN 'SINGLEPARENT' END AS STATUS_PERKAWINAN
 , NULL AS PENDIDIKAN
 , CUST_ID_NBR AS NOMOR_IDENTITAS
 , NULL AS JENIS_IDENTITAS
 , CUST_NATIONALITY AS WARGA_NEGARA
 , NULL AS GOL_NASABAH_LBUS
 , CUST_EMP_NAME AS NAMA_INSTANSI
 , CUST_GEMP_ADDR1 || CUST_GEMP_ADDR2 AS ALAMAT_PERUSAHAAN
 , CAST(NULL AS DATE) AS TANGGAL_LAHIR_BO
 , NULL AS NO_IDENTITAS_BO
 , NULL AS HUBUNGAN_NASABAH_SISWA_EXA
 , NULL AS JENIS_IDENTITAS_BO
 , NULL AS TEMPAT_LAHIR_BO
 , NULL AS PEKERJAAN_BO
 , NULL AS NAMA_WALI
 , NULL AS ALAMAT_SESUAI_DOMISILI_BO
 , CAST(NULL AS DATE) AS TGL_EXPIRED_ID_YYYYMMDD
 , NULL AS KEWARGANEGARAAN_BO
 , NULL AS SUMBER_DANA_BO
 , NULL AS NO_TELP_SELULER_BO
 , NULL AS ALAMAT_TEMPAT_KERJA_BO
 , NULL AS NO_TLP_TEMPAT_KERJA_BO
 , NULL AS JENIS_KELAMIN_BO
 , NULL AS STATUS_PERNIKAHAN_BO
 , NULL AS NOMOR_IDENTITAS_PASANGAN
 , NULL AS NAMA_PASANGAN
 , CUST_LOCAL_NAME AS NAMA_IDENTITAS
 , NULL AS NO_AKTA
 , CAST(NULL AS DATE) AS TGL_AKTA
 , NULL AS NO_SIUP_NO_LEGALITAS
 , CAST(NULL AS DATE) AS TGL_TERBIT_SIUP_LEGALITAS
 , COALESCE(CUST_EMP_PHONE, CUST_CPHONE) AS NO_TELP_KANTOR
 , CASE CUST_CBUSINESS WHEN 'A' THEN 'Pertanian, perkebunan, peternakan'
 WHEN 'B' THEN 'Pertambangan'
 WHEN 'C' THEN 'Industri, pabrik, home industry, percetakan'
 WHEN 'D' THEN 'Minyak, gas, air, listrik'
 WHEN 'E' THEN 'Properti, kontraktor'
 WHEN 'F' THEN 'Perdagangan, exim, hotel, restoran'
 WHEN 'G' THEN 'Angkutan, informasi, telkom, Rumah sakit'
 WHEN 'H' THEN 'Perbankan, hiburan, asuransi, konsultan, travel (profit)'
 WHEN 'I' THEN 'Pemerintahan, jasa (non profit)'
 WHEN 'L' THEN 'Lainnya'
 WHEN 'O' THEN 'Ibu rumah tangga'
 END AS BIDANG_USAHA_BD
 , NULL AS BENTUK_BADAN_USAHA
 , NULL AS NAMA_PENGURUS
 , NULL AS NO_IDENTITAS_PENGURUS
 , NULL AS JENIS_KELAMIN_PENGURUS
 , NULL AS ALAMAT_PENGURUS
 , NULL AS KOTA_PENGURUS
 , NULL AS TEMPAT_LAHIR_PENGURUS
 , CAST(NULL AS DATE) AS TGL_LAHIR_PENGURUS
 , NULL AS NEGARA_PENGURUS
 , NULL AS KEWARGANEGARAAN_PENGURUS
 , NULL AS JENIS_IDENTITAS_PENGURUS
 , CUST_MOBILE_PHONE AS NO_HP
 , NULL AS NPWP_PENGURUS
 , NULL AS JABATAN_PENGURUS
 , NULL AS JENIS_PEKERJAAN_PENGURUS
 , NULL AS PROVINSI_PENGURUS
 , NULL AS KECAMATAN_PENGURUS
 , NULL AS KELURAHAN_PENGURUS
 , NULL AS KODE_POS_PENGURUS
 , NULL AS TEMPAT_PENDIRIAN
 , NULL AS ACCOUNT_OFFICER
 , NULL AS NEGARA_1
 , NULL AS NO_TELP_1
 , CASE 
 WHEN UPPER(CUST_TYPE) = 'OC' THEN 'R'
 ELSE CUST_TYPE
 END
 AS TIPE_NASABAH
 , CUST_EMAIL_ADDR AS EMAIL
 , NULL AS BIDANG_USAHA
 , NULL AS STATUS_PEKERJAAN
 , CAST(NULL AS DATE) AS TGL_EXPIRED_ID
 , NULL AS NAMA_PERUSAHAAN_1
 , NULL AS GOLONGAN_NASABAH_SID
 , NULL AS BAHASA_YANG_DIGUNAKAN
 , NULL AS AGAMA
 , NULL AS RT_RW
 , NULL AS KELOMPOK_NASABAH
 , NULL AS RISK_PROFILE
 , NULL AS CONSENT_NASABAH
 , CUST_DATE_MAINT AS UPDATE_SYSTEM 
 , CUST_NBR AS NO_ALTERNATE
 , CUST_BRANCH_NBR AS KODE_CABANG
 , CAST(NULL AS TIMESTAMP (6)) AS TANGGAL_CIF
 , CAST(NULL AS DATE) AS TANGGAL_LAHIR_PASANGAN
 , NULL AS JUMLAH_TANGGUNGAN
 , NULL AS CABANG_STAFF_BEKERJA
 , NULL AS LAPORAN_KEUANGAN
 , CAST(NULL AS DATE) AS TGL_BERAKHIR_LEGALITAS
 , NULL AS PENDUDUK
 , CUST_WORK_ID AS NIP_KARYAWAN
 , NULL AS STATUS_CIF_TERPAKAI
 , NULL AS FLAG_PAJAK
FROM
 STG.SCMCUSTPHC A
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression1 | ID | string(10) | ''9'' |
| Expression1 | SRC_SYSTEM | string(255) | ''Asscend'' |
| Expression1 | TABLE_NAME | string(255) | ''SCMCUSTPHC'' |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | 'LAST_UPDATE_DATE' |
| Expression1 | PROCESS_DATE | date/time(29) | 'SYSTIMESTAMP()' |
| Expression2 | o_cust_date_maint | string(255) | 'iif(is_number(CUST_DATE_MAINT)=1,CUST_DATE_MAINT,'0')' |
| Expression2 | PROCESSED_DATE | date/time(29) | 'SYSTIMESTAMP()' |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '9' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'Asscend' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'SCMCUSTPHC' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | (constant / system value) | Aggregator.max_update_time = max(update_time); Expression.o_date = ADD_TO_DATE(TO_DATE('1970-01-01 00:00:00','YYYY-MM-DD HH24:MI:SS'),'SS',Time_Int); mapplet:mpl_fraction_time |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

## Target `REPL_HC_ASSCEND`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| PRIORITY | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| ALAMAT | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| DESA_KELURAHAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KECAMATAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| SUMBER_DANA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TGL_LAHIR | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_KELAMIN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| PENDIDIKAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_IDENTITAS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| PEKERJAAN_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_WALI | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| SUMBER_DANA_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_PASANGAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_AKTA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TGL_AKTA | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_TELP_KANTOR | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KOTA_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NEGARA_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NPWP_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JABATAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NEGARA_1 | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_TELP_1 | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| BIDANG_USAHA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TGL_EXPIRED_ID | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| AGAMA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| RT_RW | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| RISK_PROFILE | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| CONSENT_NASABAH | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TANGGAL_CIF | date/time(29) | timestamp(26) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| PENDUDUK | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| FLAG_PAJAK | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| CIF | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_TLP_HP | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| PROVINSI | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KABUPATEN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KODE_POS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NEGARA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TEMPAT_LAHIR | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_LENGKAP | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NPWP | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| WARGA_NEGARA | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_INSTANSI | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NAMA_IDENTITAS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_HP_PENGURUS | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| TIPE_NASABAH | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| EMAIL | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| NO_ALTERNATE | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| KODE_CABANG | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| UPDATE_TIME | date/time(29) | date(19) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS'); Expression.o_date = ADD_TO_DATE(TO_DATE('1970-01-01 00:00:00','YYYY-MM-DD HH24:MI:SS'),'SS',Time_Int); mapplet:mpl_fraction_time |
| NIP_KARYAWAN | string(255) | varchar2(255) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS') |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | FILTER o_date>TO_DATE($P_UPDATED_AT,'YYYYMMDDHH24MISS'); Expression2.PROCESSED_DATE = SYSTIMESTAMP() |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-13 | Medium | Unconnected input ports feed downstream logic (always NULL) |
| F-28 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-CopyOf_m_int_hc_asscend | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
