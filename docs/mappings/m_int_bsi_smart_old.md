# Mapping `m_int_bsi_smart_old`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_bsi_smart_old |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S15_BSI_Smart |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | **none** |
| Transformations | 7 |
| Target columns mapped | 107 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19001028142432000 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_customer[("Read_customer<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_BSI_SMART[["Write_REPL_BSI_SMART<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nWrite_REPL_BSI_SMART
  nExpression1 --> nUpdate_Strategy
  nRead_customer --> nAggregator
  nRead_customer --> nExpression
  nRead_customer --> nWrite_REPL_BSI_SMART
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_customer | Source | 'customer' @ BSI_SMART, 101 ports; **SQL override** (SEMI) |
| Write_REPL_BSI_SMART | Target | 'REPL_BSI_SMART' @ Stg_Connection; load=Normal; truncate; preSQL 'CALL SP_REPL_SURROUNDING_STATUS ('wf_source_bsi_smart','m_int_bsi_smart', 'IN PR...' |
| Expression | Expression | 1 output expressions |
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | 'TABLE_REFRESH_CONTROL' @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | 'IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)' |

## Source SQL overrides

**Read_customer** (`customer` @ BSI_SMART)

```sql
SELECT 
 CUSTOMER_CIF AS CIF
 , 'N' AS PRIORITY
 , CUSTOMER_PHONE AS NO_TLP_HP
 , CUSTOMER_ADDRESS_DETAIL AS ALAMAT
 , A.CUSTOMER_ADDRESS_SUBDISTRICT_ID AS DESA_KELURAHAN
 , A.CUSTOMER_ADDRESS_DISTRICT_ID AS KECAMATAN
-- , (SELECT B.PROVINCE_NAME FROM REGION_PROVINCE B WHERE B.SYIAR_PROVINCE_ID = A.CUSTOMER_ADDRESS_PROVINCE_ID LIMIT 1) AS PROVINSI
-- , (SELECT B.CITY_NAME FROM REGION_CITY B WHERE B.SYIAR_CITY_ID = A.CUSTOMER_ADDRESS_CITY_ID LIMIT 1) AS KABUPATEN
, B.PROVINCE_NAME AS PROVINSI
, C.CITY_NAME AS KABUPATEN
 , CUSTOMER_ADDRESS_POSTAL_CODE AS KODE_POS
 , 'ID' AS NEGARA
 , CASE 
 WHEN CUSTOMER_SOURCE_OF_FUND = '1' THEN 'GAJI (PER BULAN)'
 WHEN CUSTOMER_SOURCE_OF_FUND = '2' THEN 'WARISAN/HIBAH/HADIAH (PER BULAN)'
 WHEN CUSTOMER_SOURCE_OF_FUND = '3' THEN 'USAHA SAMPINGAN (PER BULAN)'
 WHEN CUSTOMER_SOURCE_OF_FUND = '4' THEN 'OMZET USAHA (PER BULAN)'
 WHEN CUSTOMER_SOURCE_OF_FUND = '5' THEN 'USAHA GROUP PERUSAHAAN (PER BULAN)'
 WHEN CUSTOMER_SOURCE_OF_FUND = '6' THEN 'USAHA ANAK PERUSAHAAN (PER BULAN)'
 WHEN CUSTOMER_SOURCE_OF_FUND = '7' THEN 'LAINNYA'
 ELSE CUSTOMER_SOURCE_OF_FUND
 END AS SUMBER_DANA 
 , CASE 
 WHEN CUSTOMER_RANGE_OF_FUND = '1' THEN 'S/D 5 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '2' THEN '> 5 JUTA - 10 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '3' THEN '> 10 JUTA - 25 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '4' THEN '> 25 JUTA - 50 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '5' THEN '> 50 JUTA - 100 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '6' THEN '> 100 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '7' THEN 'S.D 50 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '8' THEN '> 50 JUTA - 250 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '9' THEN '> 250 JUTA - 500 JUTA'
 WHEN CUSTOMER_RANGE_OF_FUND = '10' THEN '> 500 JUTA - 1 MILYAR'
 WHEN CUSTOMER_RANGE_OF_FUND = '11' THEN '> RP. 1 MILYAR - 2,5 MILYAR'
 WHEN CUSTOMER_RANGE_OF_FUND = '12' THEN '> 2,5 MILYAR'
 ELSE CUSTOMER_RANGE_OF_FUND
 END AS JUMLAH_SUMBER_DANA 
 , CUSTOMER_MOTHER_NAME AS NAMA_IBU_KANDUNG
 , CUSTOMER_BIRTH_PLACE AS TEMPAT_LAHIR
 , CASE
WHEN CUSTOMER_BIRTH_DATE IS NULL
OR BTRIM(CUSTOMER_BIRTH_DATE::TEXT) 
IN ('', '-', '0000-00-00', '00/00/0000', '00000000')
OR CUSTOMER_BIRTH_DATE::TEXT LIKE '%0000%'
THEN NULL::DATE
ELSE CUSTOMER_BIRTH_DATE::DATE
END AS TGL_LAHIR
-- , CUSTOMER_BIRTH_DATE::DATE AS TGL_LAHIR
 --, NULL AS TGL_LAHIR
 , CASE 
 WHEN CUSTOMER_GENDER = 'L' THEN 'LAKI-LAKI' 
 WHEN CUSTOMER_GENDER = 'P' THEN 'PEREMPUAN' 
 ELSE NULL 
 END AS JENIS_KELAMIN
 , CUSTOMER_NAME AS NAMA_LENGKAP
 , CASE 
 WHEN CUSTOMER_JOBCODE = '0001' THEN 'ACCOUNTING / FINANCIAL (AKUNTING/KEUANGAN)'
 WHEN CUSTOMER_JOBCODE = '0002' THEN 'CUSTOMER SERVICE'
 WHEN CUSTOMER_JOBCODE = '0003' THEN 'ENGINEERING'
 WHEN CUSTOMER_JOBCODE = '0004' THEN 'EKSEKUTIF (PJBT PERUSAHAAN SWASTA/ASING)'
 WHEN CUSTOMER_JOBCODE = '0005' THEN 'GENERAL ADMINISTRATION (ADMINISTRASI UMUM)'
 WHEN CUSTOMER_JOBCODE = '0006' THEN 'KOMPUTER'
 WHEN CUSTOMER_JOBCODE = '0007' THEN 'CONSULTANT (KONSULTAN)'
 WHEN CUSTOMER_JOBCODE = '0008' THEN 'MARKETING'
 WHEN CUSTOMER_JOBCODE = '0009' THEN 'PENDIDIK SWASTA (GURU/DOSEN/TUTOR)'
 WHEN CUSTOMER_JOBCODE = '0010' THEN 'GOVERNMENT (PEMERINTAHAN)'
 WHEN CUSTOMER_JOBCODE = '0011' THEN 'MILITARY (MILITER)'
 WHEN CUSTOMER_JOBCODE = '0012' THEN 'PENSIUNAN UMUM'
 WHEN CUSTOMER_JOBCODE = '0013' THEN 'STUDENT/COLLEGE (PELAJAR/MAHASISWA)'
 WHEN CUSTOMER_JOBCODE = '0014' THEN 'ENTERPRENEUR (PENGUSAHA/DAGANG BESAR)'
 WHEN CUSTOMER_JOBCODE = '0015' THEN 'LAIN-LAIN'
 WHEN CUSTOMER_JOBCODE = '0016' THEN 'HAKIM'
 WHEN CUSTOMER_JOBCODE = '0017' THEN 'NOTARIS/PPAT'
 WHEN CUSTOMER_JOBCODE = '0018' THEN 'ACCOUNTANT/AUDITOR'
 WHEN CUSTOMER_JOBCODE = '0019' THEN 'KONSULTAN MANAJEMEN/PAJAK/KEUANGAN'
 WHEN CUSTOMER_JOBCODE = '0020' THEN 'DEALER/BROKER/PIALANG'
 WHEN CUSTOMER_JOBCODE = '0021' THEN 'IBU RUMAH TANGGA'
 WHEN CUSTOMER_JOBCODE = '0022' THEN 'BUMN'
 WHEN CUSTOMER_JOBCODE = '0023' THEN 'PEGAWAI BANK'
 WHEN CUSTOMER_JOBCODE = '0024' THEN 'PEGAWAI ASURANSI'
 WHEN CUSTOMER_JOBCODE = '0025' THEN 'PENGACARA'
 WHEN CUSTOMER_JOBCODE = '0026' THEN 'PEGAWAI SWASTA ASING'
 WHEN CUSTOMER_JOBCODE = '0027' THEN 'ANGGOTA DEWAN MPR/DPR/DPD/DPRD/DPRK'
 WHEN CUSTOMER_JOBCODE = '0028' THEN 'ANGGOTA POLRI PERWIRA'
 WHEN CUSTOMER_JOBCODE = '0029' THEN 'ANGGOTA MILITER (TNI AD/AU/AL) PERWIRA'
 WHEN CUSTOMER_JOBCODE = '0030' THEN 'PENGURUS/PARTISIPAN PARTAI POLITIK'
 WHEN CUSTOMER_JOBCODE = '0031' THEN 'PEGAWAI LEMBAGA NEGARA NON DEPARTEMEN'
 WHEN CUSTOMER_JOBCODE = '0032' THEN 'PEJABAT (NEGARA/PEMERINTAH/LEMBAGA NEGARA)'
 WHEN CUSTOMER_JOBCODE = '0033' THEN 'PEGAWAI PEMERINTAH TERKAIT LAYANAN PUBLIK'
 WHEN CUSTOMER_JOBCODE = '0034' THEN 'ORANG TANPA PEKERJAAN (PENGANGGURAN)'
 WHEN CUSTOMER_JOBCODE = '0035' THEN 'PEGAWAI SWASTA NASIONAL (PNS)'
 WHEN CUSTOMER_JOBCODE = '0036' THEN 'JASA / PROFESIONAL'
 WHEN CUSTOMER_JOBCODE = '0037' THEN 'ACCOUNT OFFICER'
 WHEN CUSTOMER_JOBCODE = '0038' THEN 'AGENCY OFFICER'
 WHEN CUSTOMER_JOBCODE = '0039' THEN 'ANALYST OFFICER'
 WHEN CUSTOMER_JOBCODE = '0040' THEN 'APPRAISAL OFFICER'
 WHEN CUSTOMER_JOBCODE = '0041' THEN 'AREA SALES MANAGER'
 WHEN CUSTOMER_JOBCODE = '0042' THEN 'AREA SUPERVISOR'
 WHEN CUSTOMER_JOBCODE = '0043' THEN 'ASSIST. ANALIS OFFICER'
 WHEN CUSTOMER_JOBCODE = '0044' THEN 'AUDITOR'
 WHEN CUSTOMER_JOBCODE = '0045' THEN 'BACK OFFICE'
 WHEN CUSTOMER_JOBCODE = '0046' THEN 'BACK OFFICE OFFICER'
 WHEN CUSTOMER_JOBCODE = '0047' THEN 'BUSINESS DEVELOPMENT OFFICER'
 WHEN CUSTOMER_JOBCODE = '0048' THEN 'CFBC MANAGER'
 WHEN CUSTOMER_JOBCODE = '0049' THEN 'CREDIT RISK OFFICER'
 WHEN CUSTOMER_JOBCODE = '0050' THEN 'CUSTOMER SERVICE'
 WHEN CUSTOMER_JOBCODE = '0051' THEN 'CUSTOMER SERVICE OFFICER'
 WHEN CUSTOMER_JOBCODE = '0052' THEN 'D & C OFFICER'
 WHEN CUSTOMER_JOBCODE = '0053' THEN 'DIREKTUR LAZ'
 WHEN CUSTOMER_JOBCODE = '0054' THEN 'DOMESTIC & CLEARING'
 WHEN CUSTOMER_JOBCODE = '0055' THEN 'EKSPEDISI'
 WHEN CUSTOMER_JOBCODE = '0056' THEN '
-- ... truncated in this page, full text in the workbook
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | 'SYSTIMESTAMP()' |
| Expression1 | ID | string(10) | ''15'' |
| Expression1 | SRC_SYSTEM | string(255) | ''BSI Smart'' |
| Expression1 | TABLE_NAME | string(255) | ''CUSTOMER'' |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | 'LAST_UPDATE_DATE' |
| Expression1 | PROCESS_DATE | date/time(29) | 'SYSTIMESTAMP()' |

## Target `REPL_BSI_SMART`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | customer.cif |  |
| PRIORITY | string(255) | varchar2(255) | customer.priority |  |
| NO_TLP_HP | string(255) | varchar2(255) | customer.no_tlp_hp |  |
| ALAMAT | string(255) | varchar2(255) | customer.alamat |  |
| DESA_KELURAHAN | string(255) | varchar2(255) | customer.desa_kelurahan |  |
| KECAMATAN | string(255) | varchar2(255) | customer.kecamatan |  |
| PROVINSI | string(255) | varchar2(255) | customer.provinsi |  |
| KABUPATEN | string(255) | varchar2(255) | customer.kabupaten |  |
| KODE_POS | string(255) | varchar2(255) | customer.kode_pos |  |
| NEGARA | string(255) | varchar2(255) | customer.negara |  |
| SUMBER_DANA | string(255) | varchar2(255) | customer.sumber_dana |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | customer.jumlah_sumber_dana |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | customer.nama_ibu_kandung |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | customer.tempat_lahir |  |
| JENIS_KELAMIN | string(255) | varchar2(255) | customer.jenis_kelamin |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | customer.nama_lengkap |  |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | customer.jenis_pekerjaan |  |
| NPWP | string(255) | varchar2(255) | customer.npwp |  |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | customer.status_perkawinan |  |
| PENDIDIKAN | string(255) | varchar2(255) | customer.pendidikan |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | customer.nomor_identitas |  |
| JENIS_IDENTITAS | string(255) | varchar2(255) | customer.jenis_identitas |  |
| WARGA_NEGARA | string(255) | varchar2(255) | customer.warga_negara |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | customer.gol_nasabah_lbus |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | customer.nama_instansi |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | customer.alamat_perusahaan |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | customer.tanggal_lahir_bo |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | customer.no_identitas_bo |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | customer.hubungan_nasabah_siswa_exa |  |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | customer.jenis_identitas_bo |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | customer.tempat_lahir_bo |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | customer.pekerjaan_bo |  |
| NAMA_WALI | string(255) | varchar2(255) | customer.nama_wali |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | customer.alamat_sesuai_domisili_bo |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | customer.tgl_expired_id_yyyymmdd |  |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | customer.kewarganegaraan_bo |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | customer.sumber_dana_bo |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | customer.no_telp_seluler_bo |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | customer.alamat_tempat_kerja_bo |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | customer.no_tlp_tempat_kerja_bo |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | customer.jenis_kelamin_bo |  |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | customer.status_pernikahan_bo |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | customer.nomor_identitas_pasangan |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | customer.nama_pasangan |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | customer.nama_identitas |  |
| NO_AKTA | string(255) | varchar2(255) | customer.no_akta |  |
| TGL_AKTA | date/time(29) | date(19) | customer.tgl_akta |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | customer.no_siup_no_legalitas |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | customer.tgl_terbit_siup_legalitas |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | customer.no_telp_kantor |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | customer.bidang_usaha_bd |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | customer.bentuk_badan_usaha |  |
| NAMA_PENGURUS | string(255) | varchar2(255) | customer.nama_pengurus |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | customer.nomor_identitas_pengurus |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | customer.jenis_kelamin_pengurus |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | customer.alamat_pengurus |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | customer.kota_pengurus |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | customer.tempat_lahir_pengurus |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | customer.tgl_lahir_pengurus |  |
| NEGARA_PENGURUS | string(255) | varchar2(255) | customer.negara_pengurus |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | customer.kewarganegaraan_pengurus |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | customer.jenis_identitas_pengurus |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | customer.no_hp_pengurus |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | customer.npwp_pengurus |  |
| JABATAN_PENGURUS | string(255) | varchar2(255) | customer.jabatan_pengurus |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | customer.jenis_pekerjaan_pengurus |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | customer.provinsi_pengurus |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | customer.kecamatan_pengurus |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | customer.kelurahan_pengurus |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | customer.kode_pos_pengurus |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | customer.tempat_pendirian |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | customer.account_officer |  |
| NEGARA_1 | string(255) | varchar2(255) | customer.negara_1 |  |
| NO_TELP_1 | string(255) | varchar2(255) | customer.no_telp_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | customer.tipe_nasabah |  |
| EMAIL | string(255) | varchar2(255) | customer.email |  |
| BIDANG_USAHA | string(255) | varchar2(255) | customer.bidang_usaha |  |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | customer.status_pekerjaan |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | customer.tgl_expired_id |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | customer.nama_perusahaan_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | customer.golongan_nasabah_sid |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | customer.bahasa_yang_digunakan |  |
| AGAMA | string(255) | varchar2(255) | customer.agama |  |
| RT_RW | string(255) | varchar2(255) | customer.rt_rw |  |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | customer.kelompok_nasabah |  |
| RISK_PROFILE | string(255) | varchar2(255) | customer.risk_profile |  |
| CONSENT_NASABAH | string(255) | varchar2(255) | customer.consent_nasabah |  |
| NO_ALTERNATE | string(255) | varchar2(255) | customer.no_alternate |  |
| KODE_CABANG | string(255) | varchar2(255) | customer.kode_cabang |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | customer.tanggal_cif |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | customer.tanggal_lahir_pasangan |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | customer.jumlah_tanggungan |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | customer.cabang_staff_bekerja |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | customer.laporan_keuangan |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | customer.tgl_berakhir_legalitas |  |
| PENDUDUK | string(255) | varchar2(255) | customer.penduduk |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | customer.nip_karyawan |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | customer.status_cif_terpakai |  |
| FLAG_PAJAK | string(255) | varchar2(255) | customer.flag_pajak |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| TGL_LAHIR | date/time(29) | date(19) | customer.tgl_lahir |  |
| UPDATE_TIME | date/time(29) | date(19) | customer.update_time |  |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '15' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'BSI Smart' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'CUSTOMER' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | customer.update_time | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.max_update_time = max(update_time) |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-03 | High | SQL override column order differs from source port order (values bound to the wrong port) |
| F-11 | Medium | Source precision larger than target column precision (possible truncation) |
| F-12 | Medium | String assigned to DATE column without an explicit TO_DATE (implicit conversion) |
| F-28 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_int_bsi_smart_old | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
