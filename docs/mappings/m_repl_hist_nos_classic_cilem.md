# Mapping `m_repl_hist_nos_classic_cilem`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_repl_hist_nos_classic_cilem |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S02_NOS_Cicil_Emas |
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
  nRead_REPL_NOS_CILEM[("Read_REPL_NOS_CILEM<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_HIST_NOS_CILEM[["Write_HIST_NOS_CILEM<br/>Target"]]
  nExpression --> nUpdate_Strategy
  nRead_REPL_NOS_CILEM --> nExpression
  nRead_REPL_NOS_CILEM --> nUpdate_Strategy
  nUpdate_Strategy --> nWrite_HIST_NOS_CILEM
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_REPL_NOS_CILEM | Source | `REPL_NOS_CILEM` @ Stg_Connection, 102 ports; **SQL override** (SEMI) |
| Write_HIST_NOS_CILEM | Target | `HIST_NOS_CILEM` @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert; preSQL `CALL SP_NOS_CILEM_INT();` |
| Update_Strategy | UpdateStrategy | `IIF(ISNULL(CIF), DD_INSERT, DD_UPDATE)` |
| Expression | Expression | 1 output expressions |

## Source SQL overrides

**Read_REPL_NOS_CILEM** (`REPL_NOS_CILEM` @ Stg_Connection)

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
 FROM REPL_NOS_CILEM t
) x
WHERE rn = 1
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |

## Target `HIST_NOS_CILEM`

DB columns: 102, mapped: 102, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | varchar2(255) | REPL_NOS_CILEM.CIF |  |
| PRIORITY | string(255) | varchar2(255) | REPL_NOS_CILEM.PRIORITY |  |
| NO_TLP_HP | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_TLP_HP |  |
| ALAMAT | string(255) | varchar2(255) | REPL_NOS_CILEM.ALAMAT |  |
| DESA_KELURAHAN | string(255) | varchar2(255) | REPL_NOS_CILEM.DESA_KELURAHAN |  |
| KECAMATAN | string(255) | varchar2(255) | REPL_NOS_CILEM.KECAMATAN |  |
| PROVINSI | string(255) | varchar2(255) | REPL_NOS_CILEM.PROVINSI |  |
| KABUPATEN | string(255) | varchar2(255) | REPL_NOS_CILEM.KABUPATEN |  |
| KODE_POS | string(255) | varchar2(255) | REPL_NOS_CILEM.KODE_POS |  |
| NEGARA | string(255) | varchar2(255) | REPL_NOS_CILEM.NEGARA |  |
| SUMBER_DANA | string(255) | varchar2(255) | REPL_NOS_CILEM.SUMBER_DANA |  |
| JUMLAH_SUMBER_DANA | string(255) | varchar2(255) | REPL_NOS_CILEM.JUMLAH_SUMBER_DANA |  |
| NAMA_IBU_KANDUNG | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_IBU_KANDUNG |  |
| TEMPAT_LAHIR | string(255) | varchar2(255) | REPL_NOS_CILEM.TEMPAT_LAHIR |  |
| TGL_LAHIR | date/time(29) | date(19) | REPL_NOS_CILEM.TGL_LAHIR |  |
| JENIS_KELAMIN | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_KELAMIN |  |
| NAMA_LENGKAP | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_LENGKAP |  |
| JENIS_PEKERJAAN | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_PEKERJAAN |  |
| NPWP | string(255) | varchar2(255) | REPL_NOS_CILEM.NPWP |  |
| STATUS_PERKAWINAN | string(255) | varchar2(255) | REPL_NOS_CILEM.STATUS_PERKAWINAN |  |
| PENDIDIKAN | string(255) | varchar2(255) | REPL_NOS_CILEM.PENDIDIKAN |  |
| NOMOR_IDENTITAS | string(255) | varchar2(255) | REPL_NOS_CILEM.NOMOR_IDENTITAS |  |
| JENIS_IDENTITAS | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_IDENTITAS |  |
| WARGA_NEGARA | string(255) | varchar2(255) | REPL_NOS_CILEM.WARGA_NEGARA |  |
| GOL_NASABAH_LBUS | string(255) | varchar2(255) | REPL_NOS_CILEM.GOL_NASABAH_LBUS |  |
| NAMA_INSTANSI | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_INSTANSI |  |
| ALAMAT_PERUSAHAAN | string(255) | varchar2(255) | REPL_NOS_CILEM.ALAMAT_PERUSAHAAN |  |
| TANGGAL_LAHIR_BO | date/time(29) | date(19) | REPL_NOS_CILEM.TANGGAL_LAHIR_BO |  |
| NO_IDENTITAS_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_IDENTITAS_BO |  |
| HUBUNGAN_NASABAH_SISWA_EXA | string(255) | varchar2(255) | REPL_NOS_CILEM.HUBUNGAN_NASABAH_SISWA_EXA |  |
| JENIS_IDENTITAS_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_IDENTITAS_BO |  |
| TEMPAT_LAHIR_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.TEMPAT_LAHIR_BO |  |
| PEKERJAAN_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.PEKERJAAN_BO |  |
| NAMA_WALI | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_WALI |  |
| ALAMAT_SESUAI_DOMISILI_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.ALAMAT_SESUAI_DOMISILI_BO |  |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | date(19) | REPL_NOS_CILEM.TGL_EXPIRED_ID_YYYYMMDD |  |
| KEWARGANEGARAAN_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.KEWARGANEGARAAN_BO |  |
| SUMBER_DANA_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.SUMBER_DANA_BO |  |
| NO_TELP_SELULER_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_TELP_SELULER_BO |  |
| ALAMAT_TEMPAT_KERJA_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.ALAMAT_TEMPAT_KERJA_BO |  |
| NO_TLP_TEMPAT_KERJA_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_TLP_TEMPAT_KERJA_BO |  |
| JENIS_KELAMIN_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_KELAMIN_BO |  |
| STATUS_PERNIKAHAN_BO | string(255) | varchar2(255) | REPL_NOS_CILEM.STATUS_PERNIKAHAN_BO |  |
| NOMOR_IDENTITAS_PASANGAN | string(255) | varchar2(255) | REPL_NOS_CILEM.NOMOR_IDENTITAS_PASANGAN |  |
| NAMA_PASANGAN | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_PASANGAN |  |
| NAMA_IDENTITAS | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_IDENTITAS |  |
| NO_AKTA | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_AKTA |  |
| TGL_AKTA | date/time(29) | date(19) | REPL_NOS_CILEM.TGL_AKTA |  |
| NO_SIUP_NO_LEGALITAS | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_SIUP_NO_LEGALITAS |  |
| TGL_TERBIT_SIUP_LEGALITAS | date/time(29) | date(19) | REPL_NOS_CILEM.TGL_TERBIT_SIUP_LEGALITAS |  |
| NO_TELP_KANTOR | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_TELP_KANTOR |  |
| BIDANG_USAHA_BD | string(255) | varchar2(255) | REPL_NOS_CILEM.BIDANG_USAHA_BD |  |
| BENTUK_BADAN_USAHA | string(255) | varchar2(255) | REPL_NOS_CILEM.BENTUK_BADAN_USAHA |  |
| NAMA_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_PENGURUS |  |
| NOMOR_IDENTITAS_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.NOMOR_IDENTITAS_PENGURUS |  |
| JENIS_KELAMIN_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_KELAMIN_PENGURUS |  |
| ALAMAT_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.ALAMAT_PENGURUS |  |
| KOTA_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.KOTA_PENGURUS |  |
| TEMPAT_LAHIR_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.TEMPAT_LAHIR_PENGURUS |  |
| TGL_LAHIR_PENGURUS | date/time(29) | date(19) | REPL_NOS_CILEM.TGL_LAHIR_PENGURUS |  |
| NEGARA_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.NEGARA_PENGURUS |  |
| KEWARGANEGARAAN_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.KEWARGANEGARAAN_PENGURUS |  |
| JENIS_IDENTITAS_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_IDENTITAS_PENGURUS |  |
| NO_HP_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_HP_PENGURUS |  |
| NPWP_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.NPWP_PENGURUS |  |
| JABATAN_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.JABATAN_PENGURUS |  |
| JENIS_PEKERJAAN_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.JENIS_PEKERJAAN_PENGURUS |  |
| PROVINSI_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.PROVINSI_PENGURUS |  |
| KECAMATAN_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.KECAMATAN_PENGURUS |  |
| KELURAHAN_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.KELURAHAN_PENGURUS |  |
| KODE_POS_PENGURUS | string(255) | varchar2(255) | REPL_NOS_CILEM.KODE_POS_PENGURUS |  |
| TEMPAT_PENDIRIAN | string(255) | varchar2(255) | REPL_NOS_CILEM.TEMPAT_PENDIRIAN |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | REPL_NOS_CILEM.ACCOUNT_OFFICER |  |
| NEGARA_1 | string(255) | varchar2(255) | REPL_NOS_CILEM.NEGARA_1 |  |
| NO_TELP_1 | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_TELP_1 |  |
| TIPE_NASABAH | string(255) | varchar2(255) | REPL_NOS_CILEM.TIPE_NASABAH |  |
| EMAIL | string(255) | varchar2(255) | REPL_NOS_CILEM.EMAIL |  |
| BIDANG_USAHA | string(255) | varchar2(255) | REPL_NOS_CILEM.BIDANG_USAHA |  |
| STATUS_PEKERJAAN | string(255) | varchar2(255) | REPL_NOS_CILEM.STATUS_PEKERJAAN |  |
| TGL_EXPIRED_ID | date/time(29) | date(19) | REPL_NOS_CILEM.TGL_EXPIRED_ID |  |
| NAMA_PERUSAHAAN_1 | string(255) | varchar2(255) | REPL_NOS_CILEM.NAMA_PERUSAHAAN_1 |  |
| GOLONGAN_NASABAH_SID | string(255) | varchar2(255) | REPL_NOS_CILEM.GOLONGAN_NASABAH_SID |  |
| BAHASA_YANG_DIGUNAKAN | string(255) | varchar2(255) | REPL_NOS_CILEM.BAHASA_YANG_DIGUNAKAN |  |
| AGAMA | string(255) | varchar2(255) | REPL_NOS_CILEM.AGAMA |  |
| RT_RW | string(255) | varchar2(255) | REPL_NOS_CILEM.RT_RW |  |
| KELOMPOK_NASABAH | string(255) | varchar2(255) | REPL_NOS_CILEM.KELOMPOK_NASABAH |  |
| RISK_PROFILE | string(255) | varchar2(255) | REPL_NOS_CILEM.RISK_PROFILE |  |
| CONSENT_NASABAH | string(255) | varchar2(255) | REPL_NOS_CILEM.CONSENT_NASABAH |  |
| NO_ALTERNATE | string(255) | varchar2(255) | REPL_NOS_CILEM.NO_ALTERNATE |  |
| KODE_CABANG | string(255) | varchar2(255) | REPL_NOS_CILEM.KODE_CABANG |  |
| TANGGAL_CIF | date/time(29) | timestamp(26) | REPL_NOS_CILEM.TANGGAL_CIF |  |
| TANGGAL_LAHIR_PASANGAN | date/time(29) | date(19) | REPL_NOS_CILEM.TANGGAL_LAHIR_PASANGAN |  |
| JUMLAH_TANGGUNGAN | string(255) | varchar2(255) | REPL_NOS_CILEM.JUMLAH_TANGGUNGAN |  |
| CABANG_STAFF_BEKERJA | string(255) | varchar2(255) | REPL_NOS_CILEM.CABANG_STAFF_BEKERJA |  |
| LAPORAN_KEUANGAN | string(255) | varchar2(255) | REPL_NOS_CILEM.LAPORAN_KEUANGAN |  |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | date(19) | REPL_NOS_CILEM.TGL_BERAKHIR_LEGALITAS |  |
| PENDUDUK | string(255) | varchar2(255) | REPL_NOS_CILEM.PENDUDUK |  |
| NIP_KARYAWAN | string(255) | varchar2(255) | REPL_NOS_CILEM.NIP_KARYAWAN |  |
| STATUS_CIF_TERPAKAI | string(255) | varchar2(255) | REPL_NOS_CILEM.STATUS_CIF_TERPAKAI |  |
| FLAG_PAJAK | string(255) | varchar2(255) | REPL_NOS_CILEM.FLAG_PAJAK |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| UPDATE_TIME | date/time(29) | date(19) | REPL_NOS_CILEM.UPDATE_TIME |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-15 | Medium | Update-else-insert targets have no primary key defined in the table definition |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_repl_hist_nos_classic_cilem | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
