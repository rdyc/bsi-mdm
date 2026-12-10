# Mapping `m_repl_hist_bsi_smart`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_repl_hist_bsi_smart |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S15_BSI_Smart |
| Layer | L2 History (REPL_* -> HIST_*) |
| Run by workflow(s) | wf_hist_surrounding |
| Transformations | 4 |
| Target columns mapped | 102 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_REPL_BSI_SMART[("Read_REPL_BSI_SMART<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_HIST_BSI_SMART[["Write_HIST_BSI_SMART<br/>Target"]]
  nExpression --> nUpdate_Strategy
  nRead_REPL_BSI_SMART --> nExpression
  nRead_REPL_BSI_SMART --> nUpdate_Strategy
  nUpdate_Strategy --> nWrite_HIST_BSI_SMART
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_REPL_BSI_SMART | Source | 'REPL_BSI_SMART' @ Stg_Connection, 102 ports; **SQL override** (SEMI) |
| Write_HIST_BSI_SMART | Target | 'HIST_BSI_SMART' @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert; preSQL 'CALL SP_BSI_SMART_INT();' |
| Update_Strategy | UpdateStrategy | 'IIF(ISNULL(CIF), DD_INSERT, DD_UPDATE)' |
| Expression | Expression | 1 output expressions |

## Source SQL overrides

**Read_REPL_BSI_SMART** (`REPL_BSI_SMART` @ Stg_Connection)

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
 UPDATE_TIME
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
 t.UPDATE_TIME,
 ROW_NUMBER() OVER (PARTITION BY t.cif ORDER BY t.update_time DESC) rn
 FROM REPL_BSI_SMART t
) x
WHERE rn = 1
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | 'SYSTIMESTAMP()' |

## Target `HIST_BSI_SMART`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | REPL_BSI_SMART.CIF |  |
| PRIORITY | string(255) | varchar2(255) | REPL_BSI_SMART.PRIORITY |  |
| NO_TLP_HP | string(255) | varchar2(255) | REPL_BSI_SMART.NO_TLP_HP |  |
| ALAMAT | string(255) | varchar2(255) | REPL_BSI_SMART.ALAMAT |  |
| DESA_KELURAHAN | string(255) | varchar2(255) | REPL_BSI_SMART.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | varchar2(255) | REPL_BSI_SMART.KECAMATAN |  |
| PROVINSI | string(255) | varchar2(255) | REPL_BSI_SMART.PROVINSI |  |
| KABUPATEN | string(255) | varchar2(255) | REPL_BSI_SMART.KABUPATEN |  |
| KODE_POS | string(255) | varchar2(255) | REPL_BSI_SMART.KODE_POS |  |
| NEGARA | string(255) | varchar2(255) | REPL_BSI_SMART.NEGARA |  |
| SUMBER_DANA | string(255) | varchar2(255) | REPL_BSI_SMART.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | REPL_BSI_SMART.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | REPL_BSI_SMART.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | REPL_BSI_SMART.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_KELAMIN |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_LENGKAP |  |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_PEKERJAAN |  |
| NPWP | string(255) | varchar2(255) | REPL_BSI_SMART.NPWP |  |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | REPL_BSI_SMART.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | varchar2(255) | REPL_BSI_SMART.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | REPL_BSI_SMART.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | varchar2(255) | REPL_BSI_SMART.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | REPL_BSI_SMART.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | REPL_BSI_SMART.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | REPL_BSI_SMART.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | REPL_BSI_SMART.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | REPL_BSI_SMART.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | REPL_BSI_SMART.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | REPL_BSI_SMART.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | REPL_BSI_SMART.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | REPL_BSI_SMART.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | REPL_BSI_SMART.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | REPL_BSI_SMART.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | REPL_BSI_SMART.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | REPL_BSI_SMART.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | REPL_BSI_SMART.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | REPL_BSI_SMART.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | REPL_BSI_SMART.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_IDENTITAS |  |
| NO_AKTA | string(255) | varchar2(255) | REPL_BSI_SMART.NO_AKTA |  |
| TGL_AKTA | date/time(29) | date(19) | REPL_BSI_SMART.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | REPL_BSI_SMART.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | REPL_BSI_SMART.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | REPL_BSI_SMART.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | REPL_BSI_SMART.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | REPL_BSI_SMART.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | REPL_BSI_SMART.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | REPL_BSI_SMART.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | REPL_BSI_SMART.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | REPL_BSI_SMART.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | varchar2(255) | REPL_BSI_SMART.NEGARA_1 |  |
| NO_TELP_1 | string(255) | varchar2(255) | REPL_BSI_SMART.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | REPL_BSI_SMART.TIPE_NASABAH |  |
| EMAIL | string(255) | varchar2(255) | REPL_BSI_SMART.EMAIL |  |
| BIDANG_USAHA | string(255) | varchar2(255) | REPL_BSI_SMART.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | REPL_BSI_SMART.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | REPL_BSI_SMART.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | REPL_BSI_SMART.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | REPL_BSI_SMART.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | REPL_BSI_SMART.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | varchar2(255) | REPL_BSI_SMART.AGAMA |  |
| RT_RW | string(255) | varchar2(255) | REPL_BSI_SMART.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | REPL_BSI_SMART.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | varchar2(255) | REPL_BSI_SMART.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | varchar2(255) | REPL_BSI_SMART.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | varchar2(255) | REPL_BSI_SMART.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | varchar2(255) | REPL_BSI_SMART.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | REPL_BSI_SMART.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | REPL_BSI_SMART.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | REPL_BSI_SMART.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | REPL_BSI_SMART.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | REPL_BSI_SMART.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | REPL_BSI_SMART.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | varchar2(255) | REPL_BSI_SMART.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | REPL_BSI_SMART.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | REPL_BSI_SMART.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | varchar2(255) | REPL_BSI_SMART.FLAG_PAJAK |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| UPDATE_TIME | date/time(29) | date(19) | REPL_BSI_SMART.UPDATE_TIME |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-14 | Medium | Update-else-insert targets have no primary key defined in the table definition |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_repl_hist_bsi_smart | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
