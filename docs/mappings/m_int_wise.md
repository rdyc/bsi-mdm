# Mapping `m_int_wise`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_wise |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S13_Wise |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | wf_recover, wf_source_wise |
| Transformations | 11 |
| Target columns mapped | 102 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_JENIS_KELAMIN["Lookup_JENIS_KELAMIN<br/>Lookup"]
  nLookup_JENIS_PEKERJAAN_GRIYA["Lookup_JENIS_PEKERJAAN_GRIYA<br/>Lookup"]
  nLookup_JENIS_PEKERJAAN_MITRAGUNA["Lookup_JENIS_PEKERJAAN_MITRAGUNA<br/>Lookup"]
  nLookup_JENIS_PEKERJAAN_PENSIUN["Lookup_JENIS_PEKERJAAN_PENSIUN<br/>Lookup"]
  nLookup_TBL_KABUPATEN["Lookup_TBL_KABUPATEN<br/>Lookup"]
  nLookup_TBL_KECAMATAN["Lookup_TBL_KECAMATAN<br/>Lookup"]
  nLookup_TBL_KELURAHAN["Lookup_TBL_KELURAHAN<br/>Lookup"]
  nLookup_TBL_PROVINSI["Lookup_TBL_PROVINSI<br/>Lookup"]
  nRead_V_REPL_WISE_CLONE[("Read_V_REPL_WISE_CLONE<br/>Source")]
  nWrite_REPL_WISE[["Write_REPL_WISE<br/>Target"]]
  nExpression --> nWrite_REPL_WISE
  nLookup_JENIS_KELAMIN --> nWrite_REPL_WISE
  nLookup_JENIS_PEKERJAAN_GRIYA --> nExpression
  nLookup_JENIS_PEKERJAAN_MITRAGUNA --> nExpression
  nLookup_JENIS_PEKERJAAN_PENSIUN --> nExpression
  nLookup_TBL_KABUPATEN --> nWrite_REPL_WISE
  nLookup_TBL_KECAMATAN --> nWrite_REPL_WISE
  nLookup_TBL_KELURAHAN --> nWrite_REPL_WISE
  nLookup_TBL_PROVINSI --> nWrite_REPL_WISE
  nRead_V_REPL_WISE_CLONE --> nExpression
  nRead_V_REPL_WISE_CLONE --> nLookup_JENIS_KELAMIN
  nRead_V_REPL_WISE_CLONE --> nLookup_JENIS_PEKERJAAN_GRIYA
  nRead_V_REPL_WISE_CLONE --> nLookup_JENIS_PEKERJAAN_MITRAGUNA
  nRead_V_REPL_WISE_CLONE --> nLookup_JENIS_PEKERJAAN_PENSIUN
  nRead_V_REPL_WISE_CLONE --> nLookup_TBL_KABUPATEN
  nRead_V_REPL_WISE_CLONE --> nLookup_TBL_KECAMATAN
  nRead_V_REPL_WISE_CLONE --> nLookup_TBL_KELURAHAN
  nRead_V_REPL_WISE_CLONE --> nLookup_TBL_PROVINSI
  nRead_V_REPL_WISE_CLONE --> nWrite_REPL_WISE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |
| Read_V_REPL_WISE_CLONE | Source | `V_REPL_WISE_CLONE` @ Stg_Connection, 102 ports |
| Lookup_TBL_KELURAHAN | Lookup | `TBL_KELURAHAN` @ WISE_GRIYA; cond `ID_KELURAHAN = DESA_KELURAHAN`; multi-match=returnAny; persistent cache=false |
| Write_REPL_WISE | Target | `REPL_WISE` @ Stg_Connection; load=Normal; truncate; preSQL `CALL SP_REPL_SURROUNDING_STATUS ('wf_source_wise','m_int_wise', 'IN PROGRESS');` |
| Lookup_TBL_KECAMATAN | Lookup | `TBL_KECAMATAN` @ WISE_GRIYA; cond `KODE_KECAMATAN = KECAMATAN`; multi-match=returnAny; persistent cache=false |
| Lookup_TBL_PROVINSI | Lookup | `TBL_PROVINSI` @ WISE_GRIYA; cond `KODE_PROVINSI = PROVINSI`; multi-match=returnAny; persistent cache=false |
| Lookup_TBL_KABUPATEN | Lookup | `TBL_KABUPATEN` @ WISE_GRIYA; cond `KODE_KABUPATEN = KABUPATEN`; multi-match=returnAny; persistent cache=false |
| Lookup_JENIS_KELAMIN | Lookup | `TBL_LOOKUP` @ WISE_GRIYA; cond `LOOKUP_VALUE = JENIS_KELAMIN`; multi-match=returnAny; persistent cache=false |
| Lookup_JENIS_PEKERJAAN_MITRAGUNA | Lookup | `TBL_LOOKUP` @ WISE_GRIYA; cond `LOOKUP_VALUE = JENIS_PEKERJAAN`; multi-match=returnAny; persistent cache=false |
| Lookup_JENIS_PEKERJAAN_GRIYA | Lookup | `TBL_LOOKUP` @ WISE_GRIYA; cond `LOOKUP_VALUE = JENIS_PEKERJAAN`; multi-match=returnAny; persistent cache=false |
| Lookup_JENIS_PEKERJAAN_PENSIUN | Lookup | `TBL_LOOKUP` @ WISE_GRIYA; cond `LOOKUP_VALUE = JENIS_PEKERJAAN`; multi-match=returnAny; persistent cache=false |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression | O_JENIS_PEKERJAAN | string(255) | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    IN(JENIS_PRODUK, 'MITRAGUNA', 'BSM MITRAGUNA'),
    LOOKUP_LABEL_MITRAGUNA,
    IIF(
        IN(JENIS_PRODUK, 'BSM GRIYA', 'GRIYA'),
        LOOKUP_LABEL_GRIYA,
        IIF(
            IN(JENIS_PRODUK, 'BSM PENSIUN', 'PENSIUN'),
            LOOKUP_LABEL_PENSIUN,
            JENIS_PEKERJAAN
        )
    )
)
```


## Target `REPL_WISE`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | V_REPL_WISE_CLONE.CIF |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| PRIORITY | string(255) | varchar2(255) | V_REPL_WISE_CLONE.PRIORITY |  |
| NO_TLP_HP | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_TLP_HP |  |
| ALAMAT | string(255) | varchar2(255) | V_REPL_WISE_CLONE.ALAMAT |  |
| KODE_POS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KODE_POS |  |
| NEGARA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NEGARA |  |
| SUMBER_DANA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | V_REPL_WISE_CLONE.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | V_REPL_WISE_CLONE.TGL_LAHIR |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_LENGKAP |  |
| NPWP | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NPWP |  |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | V_REPL_WISE_CLONE.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | V_REPL_WISE_CLONE.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | V_REPL_WISE_CLONE.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_IDENTITAS |  |
| NO_AKTA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_AKTA |  |
| TGL_AKTA | date/time(29) | date(19) | V_REPL_WISE_CLONE.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | V_REPL_WISE_CLONE.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | V_REPL_WISE_CLONE.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | V_REPL_WISE_CLONE.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | V_REPL_WISE_CLONE.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NEGARA_1 |  |
| NO_TELP_1 | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | V_REPL_WISE_CLONE.TIPE_NASABAH |  |
| EMAIL | string(255) | varchar2(255) | V_REPL_WISE_CLONE.EMAIL |  |
| BIDANG_USAHA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | V_REPL_WISE_CLONE.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | V_REPL_WISE_CLONE.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.AGAMA |  |
| RT_RW | string(255) | varchar2(255) | V_REPL_WISE_CLONE.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | varchar2(255) | V_REPL_WISE_CLONE.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | varchar2(255) | V_REPL_WISE_CLONE.CONSENT_NASABAH |  |
| UPDATE_TIME | date/time(29) | date(19) | V_REPL_WISE_CLONE.UPDATE_TIME |  |
| NO_ALTERNATE | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | varchar2(255) | V_REPL_WISE_CLONE.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | V_REPL_WISE_CLONE.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | V_REPL_WISE_CLONE.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | V_REPL_WISE_CLONE.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | V_REPL_WISE_CLONE.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | varchar2(255) | V_REPL_WISE_CLONE.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | V_REPL_WISE_CLONE.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | V_REPL_WISE_CLONE.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | varchar2(255) | V_REPL_WISE_CLONE.FLAG_PAJAK |  |
| KECAMATAN | string(255) | varchar2(255) | LKP:TBL_KECAMATAN.NAMA_KECAMATAN, V_REPL_WISE_CLONE.KECAMATAN | LOOKUP Lookup_TBL_KECAMATAN [TBL_KECAMATAN] on KODE_KECAMATAN = KECAMATAN |
| DESA_KELURAHAN | string(255) | varchar2(255) | LKP:TBL_KELURAHAN.NAMA_KELURAHAN, V_REPL_WISE_CLONE.DESA_KELURAHAN | LOOKUP Lookup_TBL_KELURAHAN [TBL_KELURAHAN] on ID_KELURAHAN = DESA_KELURAHAN |
| PROVINSI | string(255) | varchar2(255) | LKP:TBL_PROVINSI.NAMA_PROVINSI, V_REPL_WISE_CLONE.PROVINSI | LOOKUP Lookup_TBL_PROVINSI [TBL_PROVINSI] on KODE_PROVINSI = PROVINSI |
| KABUPATEN | string(255) | varchar2(255) | LKP:TBL_KABUPATEN.NAMA_KABUPATEN, V_REPL_WISE_CLONE.KABUPATEN | LOOKUP Lookup_TBL_KABUPATEN [TBL_KABUPATEN] on KODE_KABUPATEN = KABUPATEN |
| JENIS_KELAMIN | string(255) | varchar2(255) | LKP:TBL_LOOKUP.LOOKUP_LABEL, V_REPL_WISE_CLONE.JENIS_KELAMIN | LOOKUP Lookup_JENIS_KELAMIN [TBL_LOOKUP] on LOOKUP_VALUE = JENIS_KELAMIN |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | LKP:TBL_LOOKUP.LOOKUP_LABEL, V_REPL_WISE_CLONE.JENIS_PEKERJAAN, V_REPL_WISE_CLONE.JENIS_PRODUK | LOOKUP Lookup_JENIS_PEKERJAAN_PENSIUN [TBL_LOOKUP] on LOOKUP_VALUE = JENIS_PEKERJAAN; LOOKUP Lookup_JENIS_PEKERJAAN_GRIYA [TBL_LOOKUP] on LOOKUP_VALUE = JENIS_PEKERJAAN; LOOKUP Lookup_JENIS_PEKERJAAN_MITRAGUNA [TBL_LOOKUP] on LOOKUP_VALUE = JENIS_PEKERJAAN |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-12 | Medium | Source precision larger than target column precision (possible truncation) |
| F-13 | Medium | String assigned to DATE column without an explicit TO_DATE (implicit conversion) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_int_wise | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
