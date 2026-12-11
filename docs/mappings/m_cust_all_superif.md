# Mapping `m_cust_all_superif`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_cust_all_superif |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | X Other |
| Run by workflow(s) | wf_recover_supercif |
| Transformations | 5 |
| Target columns mapped | 114 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression_SUPERCIF["Expression_SUPERCIF<br/>Expression"]
  nRead_STG_SUPERCIF[("Read_STG_SUPERCIF<br/>Source")]
  nUnion["Union<br/>Union"]
  nWrite_CUSTOMER_ALL[["Write_CUSTOMER_ALL<br/>Target"]]
  nExpression --> nWrite_CUSTOMER_ALL
  nExpression_SUPERCIF --> nUnion
  nRead_STG_SUPERCIF --> nExpression_SUPERCIF
  nUnion --> nExpression
  nUnion --> nWrite_CUSTOMER_ALL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Union | Union | 1 input groups + output |
| Write_CUSTOMER_ALL | Target | `CUSTOMER_ALL` @ Stg_Connection; load=None; preSQL `ALTER INDEX CUSTOMER_ALL_CIF_IDX UNUSABLE; ALTER INDEX CUSTOMER_ALL_SRC_SYSTEM_I...`; postSQL `ALTER INDEX CUSTOMER_ALL_CIF_IDX REBUILD NOLOGGING; ALTER INDEX CUSTOMER_ALL_SRC...` |
| Expression | Expression | 114 output expressions |
| Expression_SUPERCIF | Expression | 3 output expressions |
| Read_STG_SUPERCIF | Source | `STG_SUPERCIF` @ Stg_Connection, 17 ports |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | CIF_ID | string(300) | `CONCAT(CIF,SOURCE_SYSTEM)` |
| Expression | CIF | string(255) | `CIF` |
| Expression | PRIORITY | string(255) | `PRIORITY` |
| Expression | NO_TLP_HP | string(255) | `NO_TLP_HP` |
| Expression | ALAMAT | string(255) | `ALAMAT` |
| Expression | DESA_KELURAHAN | string(255) | `DESA_KELURAHAN` |
| Expression | KECAMATAN | string(255) | `KECAMATAN` |
| Expression | PROVINSI | string(255) | `PROVINSI` |
| Expression | KABUPATEN | string(255) | `KABUPATEN` |
| Expression | KODE_POS | string(255) | `KODE_POS` |
| Expression | NEGARA | string(255) | `NEGARA` |
| Expression | SUMBER_DANA | string(255) | `SUMBER_DANA` |
| Expression | JUMLAH_SUMBER_DANA | string(255) | `JUMLAH_SUMBER_DANA` |
| Expression | NAMA_IBU_KANDUNG | string(255) | `NAMA_IBU_KANDUNG` |
| Expression | TEMPAT_LAHIR | string(255) | `TEMPAT_LAHIR` |
| Expression | TGL_LAHIR | date/time(29) | `TGL_LAHIR` |
| Expression | JENIS_KELAMIN | string(255) | `JENIS_KELAMIN` |
| Expression | JENIS_PEKERJAAN | string(255) | `JENIS_PEKERJAAN` |
| Expression | NPWP | string(255) | `NPWP` |
| Expression | STATUS_PERKAWINAN | string(255) | `STATUS_PERKAWINAN` |
| Expression | PENDIDIKAN | string(255) | `PENDIDIKAN` |
| Expression | NOMOR_IDENTITAS | string(255) | `NOMOR_IDENTITAS` |
| Expression | JENIS_IDENTITAS | string(255) | `JENIS_IDENTITAS` |
| Expression | WARGA_NEGARA | string(255) | `WARGA_NEGARA` |
| Expression | GOL_NASABAH_LBUS | string(255) | `GOL_NASABAH_LBUS` |
| Expression | NAMA_INSTANSI | string(255) | `NAMA_INSTANSI` |
| Expression | ALAMAT_PERUSAHAAN | string(255) | `ALAMAT_PERUSAHAAN` |
| Expression | TANGGAL_LAHIR_BO | date/time(29) | `TANGGAL_LAHIR_BO` |
| Expression | NO_IDENTITAS_BO | string(255) | `NO_IDENTITAS_BO` |
| Expression | HUBUNGAN_NASABAH_SISWA_EXA | string(255) | `HUBUNGAN_NASABAH_SISWA_EXA` |
| Expression | JENIS_IDENTITAS_BO | string(255) | `JENIS_IDENTITAS_BO` |
| Expression | TEMPAT_LAHIR_BO | string(255) | `TEMPAT_LAHIR_BO` |
| Expression | PEKERJAAN_BO | string(255) | `PEKERJAAN_BO` |
| Expression | NAMA_WALI | string(255) | `NAMA_WALI` |
| Expression | ALAMAT_SESUAI_DOMISILI_BO | string(255) | `ALAMAT_SESUAI_DOMISILI_BO` |
| Expression | TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | `TGL_EXPIRED_ID_YYYYMMDD` |
| Expression | KEWARGANEGARAAN_BO | string(255) | `KEWARGANEGARAAN_BO` |
| Expression | SUMBER_DANA_BO | string(255) | `SUMBER_DANA_BO` |
| Expression | NO_TELP_SELULER_BO | string(255) | `NO_TELP_SELULER_BO` |
| Expression | ALAMAT_TEMPAT_KERJA_BO | string(255) | `ALAMAT_TEMPAT_KERJA_BO` |
| Expression | NO_TLP_TEMPAT_KERJA_BO | string(255) | `NO_TLP_TEMPAT_KERJA_BO` |
| Expression | JENIS_KELAMIN_BO | string(255) | `JENIS_KELAMIN_BO` |
| Expression | STATUS_PERNIKAHAN_BO | string(255) | `STATUS_PERNIKAHAN_BO` |
| Expression | NOMOR_IDENTITAS_PASANGAN | string(255) | `NOMOR_IDENTITAS_PASANGAN` |
| Expression | NAMA_PASANGAN | string(255) | `NAMA_PASANGAN` |
| Expression | GELAR_DEPAN | string(255) | `GELAR_DEPAN` |
| Expression | NAMA_IDENTITAS | string(255) | `NAMA_IDENTITAS` |
| Expression | NAMA_LENGKAP | string(255) | `NAMA_LENGKAP` |
| Expression | GELAR_BELAKANG | string(255) | `GELAR_BELAKANG` |
| Expression | NO_AKTA | string(255) | `NO_AKTA` |
| Expression | TGL_AKTA | date/time(29) | `TGL_AKTA` |
| Expression | NO_SIUP_NO_LEGALITAS | string(255) | `NO_SIUP_NO_LEGALITAS` |
| Expression | TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | `TGL_TERBIT_SIUP_LEGALITAS` |
| Expression | NO_TELP_KANTOR | string(255) | `NO_TELP_KANTOR` |
| Expression | BIDANG_USAHA_BD | string(255) | `BIDANG_USAHA_BD` |
| Expression | BENTUK_BADAN_USAHA | string(255) | `BENTUK_BADAN_USAHA` |
| Expression | NAMA_PENGURUS | string(255) | `NAMA_PENGURUS` |
| Expression | NOMOR_IDENTITAS_PENGURUS | string(255) | `NOMOR_IDENTITAS_PENGURUS` |
| Expression | JENIS_KELAMIN_PENGURUS | string(255) | `JENIS_KELAMIN_PENGURUS` |
| Expression | ALAMAT_PENGURUS | string(255) | `ALAMAT_PENGURUS` |
| Expression | KOTA_PENGURUS | string(255) | `KOTA_PENGURUS` |
| Expression | TEMPAT_LAHIR_PENGURUS | string(255) | `TEMPAT_LAHIR_PENGURUS` |
| Expression | TGL_LAHIR_PENGURUS | date/time(29) | `TGL_LAHIR_PENGURUS` |
| Expression | NEGARA_PENGURUS | string(255) | `NEGARA_PENGURUS` |
| Expression | KEWARGANEGARAAN_PENGURUS | string(255) | `KEWARGANEGARAAN_PENGURUS` |
| Expression | JENIS_IDENTITAS_PENGURUS | string(255) | `JENIS_IDENTITAS_PENGURUS` |
| Expression | NO_HP_PENGURUS | string(255) | `NO_HP_PENGURUS` |
| Expression | NPWP_PENGURUS | string(255) | `NPWP_PENGURUS` |
| Expression | JABATAN_PENGURUS | string(255) | `JABATAN_PENGURUS` |
| Expression | JENIS_PEKERJAAN_PENGURUS | string(255) | `JENIS_PEKERJAAN_PENGURUS` |
| Expression | PROVINSI_PENGURUS | string(255) | `PROVINSI_PENGURUS` |
| Expression | KECAMATAN_PENGURUS | string(255) | `KECAMATAN_PENGURUS` |
| Expression | KELURAHAN_PENGURUS | string(255) | `KELURAHAN_PENGURUS` |
| Expression | KODE_POS_PENGURUS | string(255) | `KODE_POS_PENGURUS` |
| Expression | TEMPAT_PENDIRIAN | string(255) | `TEMPAT_PENDIRIAN` |
| Expression | ACCOUNT_OFFICER | string(255) | `ACCOUNT_OFFICER` |
| Expression | NEGARA_1 | string(255) | `NEGARA_1` |
| Expression | NO_TELP_1 | string(255) | `NO_TELP_1` |
| Expression | TIPE_NASABAH | string(255) | `TIPE_NASABAH` |
| Expression | EMAIL | string(255) | `EMAIL` |
| Expression | BIDANG_USAHA | string(255) | `BIDANG_USAHA` |
| Expression | STATUS_PEKERJAAN | string(255) | `STATUS_PEKERJAAN` |
| Expression | TGL_EXPIRED_ID | date/time(29) | `TGL_EXPIRED_ID` |
| Expression | NAMA_PERUSAHAAN_1 | string(255) | `NAMA_PERUSAHAAN_1` |
| Expression | GOLONGAN_NASABAH_SID | string(255) | `GOLONGAN_NASABAH_SID` |
| Expression | BAHASA_YANG_DIGUNAKAN | string(255) | `BAHASA_YANG_DIGUNAKAN` |
| Expression | AGAMA | string(255) | `AGAMA` |
| Expression | RT_RW | string(255) | `RT_RW` |
| Expression | KELOMPOK_NASABAH | string(255) | `KELOMPOK_NASABAH` |
| Expression | RISK_PROFILE | string(255) | `RISK_PROFILE` |
| Expression | CONSENT_NASABAH | string(255) | `CONSENT_NASABAH` |
| Expression | UPDATE_TIME | date/time(29) | `UPDATE_TIME` |
| Expression | NO_ALTERNATE | string(255) | `NO_ALTERNATE` |
| Expression | KODE_CABANG | string(255) | `KODE_CABANG` |
| Expression | TANGGAL_CIF | date/time(29) | `TANGGAL_CIF` |
| Expression | TANGGAL_LAHIR_PASANGAN | date/time(29) | `TANGGAL_LAHIR_PASANGAN` |
| Expression | JUMLAH_TANGGUNGAN | string(255) | `JUMLAH_TANGGUNGAN` |
| Expression | CABANG_STAFF_BEKERJA | string(255) | `CABANG_STAFF_BEKERJA` |
| Expression | LAPORAN_KEUANGAN | string(255) | `LAPORAN_KEUANGAN` |
| Expression | TGL_BERAKHIR_LEGALITAS | date/time(29) | `TGL_BERAKHIR_LEGALITAS` |
| Expression | PENDUDUK | string(255) | `PENDUDUK` |
| Expression | NIP_KARYAWAN | string(255) | `NIP_KARYAWAN` |
| Expression | STATUS_CIF_TERPAKAI | string(255) | `STATUS_CIF_TERPAKAI` |
| Expression | FLAG_PAJAK | string(255) | `FLAG_PAJAK` |
| Expression | NAMA_IBU_KANDUNG_NO_TITLE | string(255) | `NAMA_IBU_KANDUNG_NO_TITLE` |
| Expression | NAMA_PASANGAN_NO_TITLE | string(255) | `NAMA_PASANGAN_NO_TITLE` |
| Expression | SOURCE_SYSTEM | string(100) | `SOURCE_SYSTEM` |
| Expression | IS_FINANCING | string(2) | `IS_FINANCING` |
| Expression | DATE_OF_FINANCING | date/time(29) | `DATE_OF_FINANCING` |
| Expression | DATE_OPEN_DEPOSITO | date/time(29) | `DATE_OPEN_DEPOSITO` |
| Expression | DATE_OPEN_CIF | date/time(29) | `DATE_OPEN_CIF` |
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression | O_IS_FINANCING | string(10) | see **E1** below |
| Expression | MAINCUS | string(255) | `MAINCUS` |
| Expression_SUPERCIF | UPDATE_TIME | date/time(29) | `SYSTIMESTAMP()` |
| Expression_SUPERCIF | SOURCE_SYSTEM | string(10) | `'SUPERCIF'` |
| Expression_SUPERCIF | MAINCUS | string(255) | `CIF` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    IN(SOURCE_SYSTEM, 'SUPERCIF', 'LOAN'),
    IS_FINANCING,
    IIF(
        IN(
            SOURCE_SYSTEM,
            'BSI_SMART',
            'BYOND',
            'EXA',
            'CORE BANKING',
            'DEPOSITO'
        ),
        'N',
        'Y'
    )
)
```


## Target `CUSTOMER_ALL`

DB columns: 115, mapped: 114, primary key: **none defined**

**Unmapped DB columns:** ROWID_OBJECT (NOT NULL)

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF_ID | string(255) | varchar2(255) | STG_SUPERCIF.CIF, STG_SUPERCIF.SUPERCIF | Expression.CIF = CIF; Expression.SOURCE_SYSTEM = SOURCE_SYSTEM; Expression_SUPERCIF.SOURCE_SYSTEM = 'SUPERCIF' |
| CIF | string(255) | varchar2(255) | STG_SUPERCIF.CIF | Expression.CIF = CIF |
| PRIORITY | string(255) | varchar2(255) | (constant / system value) | Expression.PRIORITY = PRIORITY |
| NO_TLP_HP | string(255) | varchar2(255) | (constant / system value) | Expression.NO_TLP_HP = NO_TLP_HP |
| ALAMAT | string(255) | varchar2(255) | STG_SUPERCIF.ALAMAT | Expression.ALAMAT = ALAMAT |
| DESA_KELURAHAN | string(255) | varchar2(255) | (constant / system value) | Expression.DESA_KELURAHAN = DESA_KELURAHAN |
| KECAMATAN | string(255) | varchar2(255) | (constant / system value) | Expression.KECAMATAN = KECAMATAN |
| PROVINSI | string(255) | varchar2(255) | (constant / system value) | Expression.PROVINSI = PROVINSI |
| KABUPATEN | string(255) | varchar2(255) | (constant / system value) | Expression.KABUPATEN = KABUPATEN |
| KODE_POS | string(255) | varchar2(255) | (constant / system value) | Expression.KODE_POS = KODE_POS |
| NEGARA | string(255) | varchar2(255) | (constant / system value) | Expression.NEGARA = NEGARA |
| SUMBER_DANA | string(255) | varchar2(255) | (constant / system value) | Expression.SUMBER_DANA = SUMBER_DANA |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | (constant / system value) | Expression.JUMLAH_SUMBER_DANA = JUMLAH_SUMBER_DANA |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | STG_SUPERCIF.NAMA_IBU_KANDUNG | Expression.NAMA_IBU_KANDUNG = NAMA_IBU_KANDUNG |
| TEMPAT_LAHIR | string(255) | varchar2(255) | STG_SUPERCIF.TEMPAT_LAHIR | Expression.TEMPAT_LAHIR = TEMPAT_LAHIR |
| TGL_LAHIR | date/time(29) | date(19) | STG_SUPERCIF.TGL_LAHIR | Expression.TGL_LAHIR = TGL_LAHIR |
| JENIS_KELAMIN | string(255) | varchar2(255) | STG_SUPERCIF.JENIS_KELAMIN | Expression.JENIS_KELAMIN = JENIS_KELAMIN |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | (constant / system value) | Expression.JENIS_PEKERJAAN = JENIS_PEKERJAAN |
| NPWP | string(255) | varchar2(255) | (constant / system value) | Expression.NPWP = NPWP |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | (constant / system value) | Expression.STATUS_PERKAWINAN = STATUS_PERKAWINAN |
| PENDIDIKAN | string(255) | varchar2(255) | (constant / system value) | Expression.PENDIDIKAN = PENDIDIKAN |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | STG_SUPERCIF.NOMOR_IDENTITAS | Expression.NOMOR_IDENTITAS = NOMOR_IDENTITAS |
| JENIS_IDENTITAS | string(255) | varchar2(255) | (constant / system value) | Expression.JENIS_IDENTITAS = JENIS_IDENTITAS |
| WARGA_NEGARA | string(255) | varchar2(255) | STG_SUPERCIF.WARGA_NEGARA | Expression.WARGA_NEGARA = WARGA_NEGARA |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | (constant / system value) | Expression.GOL_NASABAH_LBUS = GOL_NASABAH_LBUS |
| NAMA_INSTANSI | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_INSTANSI = NAMA_INSTANSI |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | (constant / system value) | Expression.ALAMAT_PERUSAHAAN = ALAMAT_PERUSAHAAN |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | (constant / system value) | Expression.TANGGAL_LAHIR_BO = TANGGAL_LAHIR_BO |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | (constant / system value) | Expression.NO_IDENTITAS_BO = NO_IDENTITAS_BO |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | (constant / system value) | Expression.HUBUNGAN_NASABAH_SISWA_EXA = HUBUNGAN_NASABAH_SISWA_EXA |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | (constant / system value) | Expression.JENIS_IDENTITAS_BO = JENIS_IDENTITAS_BO |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | (constant / system value) | Expression.TEMPAT_LAHIR_BO = TEMPAT_LAHIR_BO |
| PEKERJAAN_BO | string(255) | varchar2(255) | (constant / system value) | Expression.PEKERJAAN_BO = PEKERJAAN_BO |
| NAMA_WALI | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_WALI = NAMA_WALI |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | (constant / system value) | Expression.ALAMAT_SESUAI_DOMISILI_BO = ALAMAT_SESUAI_DOMISILI_BO |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | (constant / system value) | Expression.TGL_EXPIRED_ID_YYYYMMDD = TGL_EXPIRED_ID_YYYYMMDD |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | (constant / system value) | Expression.KEWARGANEGARAAN_BO = KEWARGANEGARAAN_BO |
| SUMBER_DANA_BO | string(255) | varchar2(255) | (constant / system value) | Expression.SUMBER_DANA_BO = SUMBER_DANA_BO |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | (constant / system value) | Expression.NO_TELP_SELULER_BO = NO_TELP_SELULER_BO |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | (constant / system value) | Expression.ALAMAT_TEMPAT_KERJA_BO = ALAMAT_TEMPAT_KERJA_BO |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | (constant / system value) | Expression.NO_TLP_TEMPAT_KERJA_BO = NO_TLP_TEMPAT_KERJA_BO |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | (constant / system value) | Expression.JENIS_KELAMIN_BO = JENIS_KELAMIN_BO |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | (constant / system value) | Expression.STATUS_PERNIKAHAN_BO = STATUS_PERNIKAHAN_BO |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | (constant / system value) | Expression.NOMOR_IDENTITAS_PASANGAN = NOMOR_IDENTITAS_PASANGAN |
| NAMA_PASANGAN | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_PASANGAN = NAMA_PASANGAN |
| NAMA_IDENTITAS | string(255) | varchar2(255) | STG_SUPERCIF.NAMA_IDENTITAS | Expression.NAMA_IDENTITAS = NAMA_IDENTITAS |
| NAMA_LENGKAP | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_LENGKAP = NAMA_LENGKAP |
| NO_AKTA | string(255) | varchar2(255) | (constant / system value) | Expression.NO_AKTA = NO_AKTA |
| TGL_AKTA | date/time(29) | date(19) | (constant / system value) | Expression.TGL_AKTA = TGL_AKTA |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | (constant / system value) | Expression.NO_SIUP_NO_LEGALITAS = NO_SIUP_NO_LEGALITAS |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | (constant / system value) | Expression.TGL_TERBIT_SIUP_LEGALITAS = TGL_TERBIT_SIUP_LEGALITAS |
| NO_TELP_KANTOR | string(255) | varchar2(255) | (constant / system value) | Expression.NO_TELP_KANTOR = NO_TELP_KANTOR |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | (constant / system value) | Expression.BIDANG_USAHA_BD = BIDANG_USAHA_BD |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | (constant / system value) | Expression.BENTUK_BADAN_USAHA = BENTUK_BADAN_USAHA |
| NAMA_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_PENGURUS = NAMA_PENGURUS |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.NOMOR_IDENTITAS_PENGURUS = NOMOR_IDENTITAS_PENGURUS |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.JENIS_KELAMIN_PENGURUS = JENIS_KELAMIN_PENGURUS |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.ALAMAT_PENGURUS = ALAMAT_PENGURUS |
| KOTA_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.KOTA_PENGURUS = KOTA_PENGURUS |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.TEMPAT_LAHIR_PENGURUS = TEMPAT_LAHIR_PENGURUS |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | (constant / system value) | Expression.TGL_LAHIR_PENGURUS = TGL_LAHIR_PENGURUS |
| NEGARA_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.NEGARA_PENGURUS = NEGARA_PENGURUS |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.KEWARGANEGARAAN_PENGURUS = KEWARGANEGARAAN_PENGURUS |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.JENIS_IDENTITAS_PENGURUS = JENIS_IDENTITAS_PENGURUS |
| NO_HP_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.NO_HP_PENGURUS = NO_HP_PENGURUS |
| NPWP_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.NPWP_PENGURUS = NPWP_PENGURUS |
| JABATAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.JABATAN_PENGURUS = JABATAN_PENGURUS |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.JENIS_PEKERJAAN_PENGURUS = JENIS_PEKERJAAN_PENGURUS |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.PROVINSI_PENGURUS = PROVINSI_PENGURUS |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.KECAMATAN_PENGURUS = KECAMATAN_PENGURUS |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.KELURAHAN_PENGURUS = KELURAHAN_PENGURUS |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | (constant / system value) | Expression.KODE_POS_PENGURUS = KODE_POS_PENGURUS |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | (constant / system value) | Expression.TEMPAT_PENDIRIAN = TEMPAT_PENDIRIAN |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | (constant / system value) | Expression.ACCOUNT_OFFICER = ACCOUNT_OFFICER |
| NEGARA_1 | string(255) | varchar2(255) | (constant / system value) | Expression.NEGARA_1 = NEGARA_1 |
| NO_TELP_1 | string(255) | varchar2(255) | (constant / system value) | Expression.NO_TELP_1 = NO_TELP_1 |
| TIPE_NASABAH | string(255) | varchar2(255) | STG_SUPERCIF.TIPE_NASABAH | Expression.TIPE_NASABAH = TIPE_NASABAH |
| EMAIL | string(255) | varchar2(255) | (constant / system value) | Expression.EMAIL = EMAIL |
| BIDANG_USAHA | string(255) | varchar2(255) | (constant / system value) | Expression.BIDANG_USAHA = BIDANG_USAHA |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | (constant / system value) | Expression.STATUS_PEKERJAAN = STATUS_PEKERJAAN |
| TGL_EXPIRED_ID | date/time(29) | date(19) | (constant / system value) | Expression.TGL_EXPIRED_ID = TGL_EXPIRED_ID |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_PERUSAHAAN_1 = NAMA_PERUSAHAAN_1 |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | (constant / system value) | Expression.GOLONGAN_NASABAH_SID = GOLONGAN_NASABAH_SID |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | (constant / system value) | Expression.BAHASA_YANG_DIGUNAKAN = BAHASA_YANG_DIGUNAKAN |
| AGAMA | string(255) | varchar2(255) | (constant / system value) | Expression.AGAMA = AGAMA |
| RT_RW | string(255) | varchar2(255) | (constant / system value) | Expression.RT_RW = RT_RW |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | (constant / system value) | Expression.KELOMPOK_NASABAH = KELOMPOK_NASABAH |
| RISK_PROFILE | string(255) | varchar2(255) | (constant / system value) | Expression.RISK_PROFILE = RISK_PROFILE |
| CONSENT_NASABAH | string(255) | varchar2(255) | (constant / system value) | Expression.CONSENT_NASABAH = CONSENT_NASABAH |
| NO_ALTERNATE | string(255) | varchar2(255) | (constant / system value) | Expression.NO_ALTERNATE = NO_ALTERNATE |
| KODE_CABANG | string(255) | varchar2(255) | (constant / system value) | Expression.KODE_CABANG = KODE_CABANG |
| TANGGAL_CIF | date/time(29) | timestamp(26) | STG_SUPERCIF.DATE_OPEN_CIF | Expression.TANGGAL_CIF = TANGGAL_CIF |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | (constant / system value) | Expression.TANGGAL_LAHIR_PASANGAN = TANGGAL_LAHIR_PASANGAN |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | (constant / system value) | Expression.JUMLAH_TANGGUNGAN = JUMLAH_TANGGUNGAN |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | (constant / system value) | Expression.CABANG_STAFF_BEKERJA = CABANG_STAFF_BEKERJA |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | (constant / system value) | Expression.LAPORAN_KEUANGAN = LAPORAN_KEUANGAN |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | (constant / system value) | Expression.TGL_BERAKHIR_LEGALITAS = TGL_BERAKHIR_LEGALITAS |
| PENDUDUK | string(255) | varchar2(255) | (constant / system value) | Expression.PENDUDUK = PENDUDUK |
| NIP_KARYAWAN | string(255) | varchar2(255) | (constant / system value) | Expression.NIP_KARYAWAN = NIP_KARYAWAN |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | (constant / system value) | Expression.STATUS_CIF_TERPAKAI = STATUS_CIF_TERPAKAI |
| FLAG_PAJAK | string(255) | varchar2(255) | (constant / system value) | Expression.FLAG_PAJAK = FLAG_PAJAK |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_IBU_KANDUNG_NO_TITLE = NAMA_IBU_KANDUNG_NO_TITLE |
| NAMA_PASANGAN_NO_TITLE | string(255) | varchar2(255) | (constant / system value) | Expression.NAMA_PASANGAN_NO_TITLE = NAMA_PASANGAN_NO_TITLE |
| DATE_OF_FINANCING | date/time(29) | date(19) | STG_SUPERCIF.DATE_OF_FINANCING | Expression.DATE_OF_FINANCING = DATE_OF_FINANCING |
| DATE_OPEN_DEPOSITO | date/time(29) | date(19) | STG_SUPERCIF.DATE_OPEN_DEPOSITO | Expression.DATE_OPEN_DEPOSITO = DATE_OPEN_DEPOSITO |
| DATE_OPEN_CIF | date/time(29) | date(19) | (constant / system value) | Expression.DATE_OPEN_CIF = DATE_OPEN_CIF |
| SRC_SYSTEM | string(255) | varchar2(255) | STG_SUPERCIF.SUPERCIF | Expression.SOURCE_SYSTEM = SOURCE_SYSTEM; Expression_SUPERCIF.SOURCE_SYSTEM = 'SUPERCIF' |
| IS_FINANCING | string(2) | varchar2(2) | STG_SUPERCIF.IS_FINANCING, STG_SUPERCIF.SUPERCIF | Expression.SOURCE_SYSTEM = SOURCE_SYSTEM; Expression_SUPERCIF.SOURCE_SYSTEM = 'SUPERCIF'; Expression.IS_FINANCING = IS_FINANCING |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.UPDATE_TIME = UPDATE_TIME; Expression_SUPERCIF.UPDATE_TIME = SYSTIMESTAMP() |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| HUBUNGAN_NASABAH_DENGAN_BANK | string(255) | varchar2(255) | **(none)** |  |
| NAMA_PEMILIK | string(255) | varchar2(255) | **(none)** |  |
| NO_LEGAL_PEMILIK | string(255) | varchar2(255) | **(none)** |  |
| MAINCUS | string(255) | varchar2(255) | STG_SUPERCIF.CIF | Expression.MAINCUS = MAINCUS; Expression_SUPERCIF.MAINCUS = CIF |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-08 | Medium | CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE has no source |
| F-10 | Medium | NOT NULL ROWID_OBJECT is not mapped in 79 targets (94 mapping/target pairs) |
| F-12 | Medium | Source precision larger than target column precision (possible truncation) |
| F-23 | Low | Pushdown optimisation is set on 10 of 285 mappings and not on the rest |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_cust_all_superif | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
