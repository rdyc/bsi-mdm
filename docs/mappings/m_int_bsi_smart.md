# Mapping `m_int_bsi_smart`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_bsi_smart |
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
| Run by workflow(s) | wf_source_bsi_smart |
| Transformations | 7 |
| Target columns mapped | 107 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19001028142432 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_CUSTOMER_BSI_SMART[("Read_CUSTOMER_BSI_SMART<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_BSI_SMART[["Write_REPL_BSI_SMART<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nWrite_REPL_BSI_SMART
  nExpression1 --> nUpdate_Strategy
  nRead_CUSTOMER_BSI_SMART --> nAggregator
  nRead_CUSTOMER_BSI_SMART --> nExpression
  nRead_CUSTOMER_BSI_SMART --> nWrite_REPL_BSI_SMART
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_REPL_BSI_SMART | Target | 'REPL_BSI_SMART' @ Stg_Connection; load=Normal; truncate; preSQL 'CALL SP_REPL_SURROUNDING_STATUS ('wf_source_bsi_smart','m_int_bsi_smart', 'IN PR...' |
| Expression | Expression | 1 output expressions |
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | 'TABLE_REFRESH_CONTROL' @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | 'IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)' |
| Read_CUSTOMER_BSI_SMART | Source | 'CUSTOMER_BSI_SMART' @ Stg_Connection, 101 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_CUSTOMER_BSI_SMART** (`CUSTOMER_BSI_SMART` @ Stg_Connection)

```sql
SELECT 
 A."customer_cif" CIF
, 'N' AS "priority"
, A."customer_phone" AS "no_tlp_hp"
, A."customer_address_detail" AS "alamat"
, A."customer_address_subdistrict_id" AS "desa_kelurahan"
, A."customer_address_district_id" AS "kecamatan"
, B."province_name" AS "provinsi"
, C."city_name" AS "kabupaten"
, A."customer_address_postal_code" AS "kode_pos"
, 'ID' AS "negara"
, CASE 
 WHEN A."customer_source_of_fund" = '1' THEN 'GAJI (PER BULAN)'
 WHEN A."customer_source_of_fund" = '2' THEN 'WARISAN/HIBAH/HADIAH (PER BULAN)'
 WHEN A."customer_source_of_fund" = '3' THEN 'USAHA SAMPINGAN (PER BULAN)'
 WHEN A."customer_source_of_fund" = '4' THEN 'OMZET USAHA (PER BULAN)'
 WHEN A."customer_source_of_fund" = '5' THEN 'USAHA GROUP PERUSAHAAN (PER BULAN)'
 WHEN A."customer_source_of_fund" = '6' THEN 'USAHA ANAK PERUSAHAAN (PER BULAN)'
 WHEN A."customer_source_of_fund" = '7' THEN 'LAINNYA'
 ELSE to_char(A."customer_source_of_fund") 
 END AS "sumber_dana" 
, CASE 
 WHEN A."customer_range_of_fund" = '1' THEN 'S/D 5 JUTA'
 WHEN A."customer_range_of_fund" = '2' THEN '> 5 JUTA - 10 JUTA'
 WHEN A."customer_range_of_fund" = '3' THEN '> 10 JUTA - 25 JUTA'
 WHEN A."customer_range_of_fund" = '4' THEN '> 25 JUTA - 50 JUTA'
 WHEN A."customer_range_of_fund" = '5' THEN '> 50 JUTA - 100 JUTA'
 WHEN A."customer_range_of_fund" = '6' THEN '> 100 JUTA'
 WHEN A."customer_range_of_fund" = '7' THEN 'S.D 50 JUTA'
 WHEN A."customer_range_of_fund" = '8' THEN '> 50 JUTA - 250 JUTA'
 WHEN A."customer_range_of_fund" = '9' THEN '> 250 JUTA - 500 JUTA'
 WHEN A."customer_range_of_fund" = '10' THEN '> 500 JUTA - 1 MILYAR'
 WHEN A."customer_range_of_fund" = '11' THEN '> RP. 1 MILYAR - 2,5 MILYAR'
 WHEN A."customer_range_of_fund" = '12' THEN '> 2,5 MILYAR'
 ELSE to_char(A."customer_range_of_fund")
 END AS "jumlah_sumber_dana" 
, A."customer_mother_name" AS "nama_ibu_kandung"
, A."customer_birth_place" AS "tempat_lahir"
, A."customer_birth_date" AS "tgl_lahir"
, CASE 
 WHEN A."customer_gender" = 'L' THEN 'LAKI-LAKI' 
 WHEN A."customer_gender" = 'P' THEN 'PEREMPUAN' 
 ELSE to_char(A."customer_gender") 
 END AS "jenis_kelamin"
, A."customer_name" AS "nama_lengkap"
, CASE 
 WHEN A."customer_jobcode" = '0001' THEN 'ACCOUNTING / FINANCIAL (AKUNTING/KEUANGAN)'
 WHEN A."customer_jobcode" = '0002' THEN 'CUSTOMER SERVICE'
 WHEN A."customer_jobcode" = '0003' THEN 'ENGINEERING'
 WHEN A."customer_jobcode" = '0004' THEN 'EKSEKUTIF (PJBT PERUSAHAAN SWASTA/ASING)'
 WHEN A."customer_jobcode" = '0005' THEN 'GENERAL ADMINISTRATION (ADMINISTRASI UMUM)'
 WHEN A."customer_jobcode" = '0006' THEN 'KOMPUTER'
 WHEN A."customer_jobcode" = '0007' THEN 'CONSULTANT (KONSULTAN)'
 WHEN A."customer_jobcode" = '0008' THEN 'MARKETING'
 WHEN A."customer_jobcode" = '0009' THEN 'PENDIDIK SWASTA (GURU/DOSEN/TUTOR)'
 WHEN A."customer_jobcode" = '0010' THEN 'GOVERNMENT (PEMERINTAHAN)'
 WHEN A."customer_jobcode" = '0011' THEN 'MILITARY (MILITER)'
 WHEN A."customer_jobcode" = '0012' THEN 'PENSIUNAN UMUM'
 WHEN A."customer_jobcode" = '0013' THEN 'STUDENT/COLLEGE (PELAJAR/MAHASISWA)'
 WHEN A."customer_jobcode" = '0014' THEN 'ENTERPRENEUR (PENGUSAHA/DAGANG BESAR)'
 WHEN A."customer_jobcode" = '0015' THEN 'LAIN-LAIN'
 WHEN A."customer_jobcode" = '0016' THEN 'HAKIM'
 WHEN A."customer_jobcode" = '0017' THEN 'NOTARIS/PPAT'
 WHEN A."customer_jobcode" = '0018' THEN 'ACCOUNTANT/AUDITOR'
 WHEN A."customer_jobcode" = '0019' THEN 'KONSULTAN MANAJEMEN/PAJAK/KEUANGAN'
 WHEN A."customer_jobcode" = '0020' THEN 'DEALER/BROKER/PIALANG'
 WHEN A."customer_jobcode" = '0021' THEN 'IBU RUMAH TANGGA'
 WHEN A."customer_jobcode" = '0022' THEN 'BUMN'
 WHEN A."customer_jobcode" = '0023' THEN 'PEGAWAI BANK'
 WHEN A."customer_jobcode" = '0024' THEN 'PEGAWAI ASURANSI'
 WHEN A."customer_jobcode" = '0025' THEN 'PENGACARA'
 WHEN A."customer_jobcode" = '0026' THEN 'PEGAWAI SWASTA ASING'
 WHEN A."customer_jobcode" = '0027' THEN 'ANGGOTA DEWAN MPR/DPR/DPD/DPRD/DPRK'
 WHEN A."customer_jobcode" = '0028' THEN 'ANGGOTA POLRI PERWIRA'
 WHEN A."customer_jobcode" = '0029' THEN 'ANGGOTA MILITER (TNI AD/AU/AL) PERWIRA'
 WHEN A."customer_jobcode" = '0030' THEN 'PENGURUS/PARTISIPAN PARTAI POLITIK'
 WHEN A."customer_jobcode" = '0031' THEN 'PEGAWAI LEMBAGA NEGARA NON DEPARTEMEN'
 WHEN A."customer_jobcode" = '0032' THEN 'PEJABAT (NEGARA/PEMERINTAH/LEMBAGA NEGARA)'
 WHEN A."customer_jobcode" = '0033' THEN 'PEGAWAI PEMERINTAH TERKAIT LAYANAN PUBLIK'
 WHEN A."customer_jobcode" = '0034' THEN 'ORANG TANPA PEKERJAAN (PENGANGGURAN)'
 WHEN A."customer_jobcode" = '0035' THEN 'PEGAWAI SWASTA NASIONAL (PNS)'
 WHEN A."customer_jobcode" = '0036' THEN 'JASA / PROFESIONAL'
 WHEN A."customer_jobcode" = '0037' THEN 'ACCOUNT OFFICER'
 WHEN A."customer_jobcode" = '0038' THEN 'AGENCY OFFICER'
 WHEN A."customer_jobcode" = '0039' THEN 'ANALYST OFFICER'
 WHEN A."customer_jobcode" = '0040' THEN 'APPRAISAL OFFICER'
 WHEN A."customer_jobcode" = '0041' THEN 'AREA SALES MANAGER'
 WHEN A."customer_jobcode" = '0042' THEN 'AREA SUPERVISOR'
 WHEN A."customer_jobcode" = '0043' THEN 'ASSIST. ANALIS OFFICER'
 WHEN A."customer_jobcode" = '0044' THEN 'AUDITOR'
 WHEN A."customer_jobcode" = '0045' THEN 'BACK OFFICE'
 WHEN A."customer_jobcode" = '0046' THEN 'BACK OFFICE OFFICER'
 WHEN A."customer_jobcode" = '0047' THEN 'BUSINESS DEVELOPMENT OFFICER'
 WHEN A."customer_jobcode" = '0048' THEN 'CFBC MANAGER'
 WHEN A."customer_jobcode" = '0049' THEN 'CREDIT RISK OFFICER'
 WHEN A."customer_jobcode" = '0050' THEN 'CUSTOMER SERVICE'
 WHEN A."customer_jobcode" = '0051' THEN 'CUSTOMER SERVICE OFFICER'
 WHEN A."customer_jobcode" = '0052' THEN 'D & C OFFICER'
 WHEN A."customer_jobcode" = '0053' THEN 'DIREKTUR LAZ'
 WHEN A."customer_jobcode" = '0054' THEN 'DOMESTIC & CLEARING'
 WHEN A."customer_jobcode" = '0055' THEN 'EKSPEDISI'
 WHEN A."customer_jobcode" = '0056' THEN 'EXECUTIVE SECRETARY OFFICER'
 WHEN A."customer_jobcode" = '0057' THEN 'FOREX OFFICER'
 WHEN A."customer_jobcode" =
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
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| PRIORITY | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.priority |  |
| NEGARA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.negara |  |
| SUMBER_DANA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.sumber_dana |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jumlah_sumber_dana |  |
| TGL_LAHIR | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tgl_lahir |  |
| JENIS_KELAMIN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_kelamin |  |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_pekerjaan |  |
| NPWP | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.npwp |  |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.status_perkawinan |  |
| PENDIDIKAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.pendidikan |  |
| JENIS_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_identitas |  |
| WARGA_NEGARA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.warga_negara |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.gol_nasabah_lbus |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nama_instansi |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.alamat_perusahaan |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tanggal_lahir_bo |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_identitas_bo |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.hubungan_nasabah_siswa_exa |  |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_identitas_bo |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.tempat_lahir_bo |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.pekerjaan_bo |  |
| NAMA_WALI | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nama_wali |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.alamat_sesuai_domisili_bo |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tgl_expired_id_yyyymmdd |  |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kewarganegaraan_bo |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.sumber_dana_bo |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_telp_seluler_bo |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.alamat_tempat_kerja_bo |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_tlp_tempat_kerja_bo |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_kelamin_bo |  |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.status_pernikahan_bo |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nomor_identitas_pasangan |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nama_pasangan |  |
| NO_AKTA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_akta |  |
| TGL_AKTA | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tgl_akta |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_siup_no_legalitas |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tgl_terbit_siup_legalitas |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_telp_kantor |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.bidang_usaha_bd |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.bentuk_badan_usaha |  |
| NAMA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nama_pengurus |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nomor_identitas_pengurus |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_kelamin_pengurus |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.alamat_pengurus |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kota_pengurus |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.tempat_lahir_pengurus |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tgl_lahir_pengurus |  |
| NEGARA_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.negara_pengurus |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kewarganegaraan_pengurus |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_identitas_pengurus |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.npwp_pengurus |  |
| JABATAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jabatan_pengurus |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jenis_pekerjaan_pengurus |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.provinsi_pengurus |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kecamatan_pengurus |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kelurahan_pengurus |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kode_pos_pengurus |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.tempat_pendirian |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.account_officer |  |
| NEGARA_1 | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.negara_1 |  |
| NO_TELP_1 | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_telp_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.tipe_nasabah |  |
| BIDANG_USAHA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.bidang_usaha |  |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.status_pekerjaan |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tgl_expired_id |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nama_perusahaan_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.golongan_nasabah_sid |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.bahasa_yang_digunakan |  |
| AGAMA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.agama |  |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kelompok_nasabah |  |
| RISK_PROFILE | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.risk_profile |  |
| NO_ALTERNATE | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.no_alternate |  |
| KODE_CABANG | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.kode_cabang |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | CUSTOMER_BSI_SMART.tanggal_cif |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tanggal_lahir_pasangan |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.jumlah_tanggungan |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.cabang_staff_bekerja |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.laporan_keuangan |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | CUSTOMER_BSI_SMART.tgl_berakhir_legalitas |  |
| PENDUDUK | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.penduduk |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.nip_karyawan |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.status_cif_terpakai |  |
| FLAG_PAJAK | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.flag_pajak |  |
| CIF | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_cif |  |
| NO_TLP_HP | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_phone |  |
| ALAMAT | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_address_detail |  |
| DESA_KELURAHAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_address_subdistrict_id |  |
| KECAMATAN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_address_district_id |  |
| PROVINSI | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.province_name |  |
| KABUPATEN | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.city_name |  |
| KODE_POS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_address_postal_code |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_mother_name |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_birth_place |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_name |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_number_id |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_name1 |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_phone1 |  |
| EMAIL | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_email |  |
| RT_RW | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.customer_address_detail1 |  |
| CONSENT_NASABAH | string(255) | varchar2(255) | CUSTOMER_BSI_SMART.accept_pdp |  |
| UPDATE_TIME | date/time(29) | date(19) | CUSTOMER_BSI_SMART.updated_at |  |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '15' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'BSI Smart' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'CUSTOMER' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | CUSTOMER_BSI_SMART.updated_at | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.max_update_time = max(update_time) |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-11 | Medium | Source precision larger than target column precision (possible truncation) |
| F-23 | Low | SQL override aliases differ from source port names (positional match is OK, names misleading) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_int_bsi_smart | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
