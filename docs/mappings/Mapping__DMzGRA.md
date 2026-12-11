# Mapping `Mapping`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-Mapping__DMzGRA |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 9 |
| Target columns mapped | 5 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nExpression2["Expression2<br/>Expression"]
  nJoiner["Joiner<br/>Joiner"]
  nJoiner1["Joiner1<br/>Joiner"]
  nRead_CORE_JABATAN_PENGURUS[("Read_CORE_JABATAN_PENGURUS<br/>Source")]
  nRead_DS_CUST_MSTR_CLONE_PARTITION[("Read_DS_CUST_MSTR_CLONE_PARTITION<br/>Source")]
  nRead_HIST_CORE_BANKING[("Read_HIST_CORE_BANKING<br/>Source")]
  nWrite_HIST_CORE_BANKING_2[["Write_HIST_CORE_BANKING_2<br/>Target"]]
  nExpression --> nJoiner
  nExpression1 --> nJoiner1
  nExpression2 --> nWrite_HIST_CORE_BANKING_2
  nJoiner --> nExpression1
  nJoiner1 --> nExpression2
  nRead_CORE_JABATAN_PENGURUS --> nJoiner1
  nRead_DS_CUST_MSTR_CLONE_PARTITION --> nExpression
  nRead_HIST_CORE_BANKING --> nJoiner
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DS_CUST_MSTR_CLONE_PARTITION | Source | `DS_CUST_MSTR_CLONE_PARTITION` @ Stg_Connection, 68 ports; filter `"DS_CUST_MSTR_CLONE_PARTITION"."LEGAL_EXP_DATE" IS NOT NULL` |
| Expression | Expression | 3 output expressions |
| Read_HIST_CORE_BANKING | Source | `HIST_CORE_BANKING` @ Stg_Connection, 105 ports |
| Joiner | Joiner | join `CIF = CUSTOMER_CODE` (join type is not present in the export; default = Normal) |
| Expression1 | Expression | 0 output expressions |
| Write_HIST_CORE_BANKING_2 | Target | `HIST_CORE_BANKING_2` @ Stg_Connection; load=Normal; truncate |
| Read_CORE_JABATAN_PENGURUS | Source | `CORE_JABATAN_PENGURUS` @ Stg_Connection, 2 ports |
| Joiner1 | Joiner | join `CIF = CIF1` (join type is not present in the export; default = Normal) |
| Expression2 | Expression | 5 output expressions |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | NO_HP_PENGURUS | string(255) | `IIF(CUST_TYPE='C',SMS_1,NULL)` |
| Expression | TGL_BERAKHIR_LEGALITAS | date/time(29) | `IIF(IS_DATE(LEGAL_EXP_DATE,'YYYYMMDD'),TO_DATE(LEGAL_EXP_DATE,'YYYYMMDD'),NULL)` |
| Expression | TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | `NULL` |
| Expression2 | CIF | string(255) | `CIF` |
| Expression2 | NO_HP_PENGURUS | string(255) | `NO_HP_PENGURUS` |
| Expression2 | TGL_BERAKHIR_LEGALITAS | date/time(29) | `TGL_BERAKHIR_LEGALITAS` |
| Expression2 | TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | `TGL_EXPIRED_ID_YYYYMMDD` |
| Expression2 | JABATAN_PENGURUS | string(255) | `JABATAN_PENGURUS` |

## Target `HIST_CORE_BANKING_2`

DB columns: 105, mapped: 5, primary key: **none defined**

**Unmapped DB columns:** PRIORITY, NO_TLP_HP, ALAMAT, DESA_KELURAHAN, KECAMATAN, PROVINSI, KABUPATEN, KODE_POS, NEGARA, SUMBER_DANA, JUMLAH_SUMBER_DANA, NAMA_IBU_KANDUNG, TEMPAT_LAHIR, TGL_LAHIR, JENIS_KELAMIN, NAMA_LENGKAP, JENIS_PEKERJAAN, NPWP, STATUS_PERKAWINAN, PENDIDIKAN, NOMOR_IDENTITAS, JENIS_IDENTITAS, WARGA_NEGARA, GOL_NASABAH_LBUS, NAMA_INSTANSI, ALAMAT_PERUSAHAAN, TANGGAL_LAHIR_BO, NO_IDENTITAS_BO, HUBUNGAN_NASABAH_SISWA_EXA, JENIS_IDENTITAS_BO, TEMPAT_LAHIR_BO, PEKERJAAN_BO, NAMA_WALI, ALAMAT_SESUAI_DOMISILI_BO, KEWARGANEGARAAN_BO, SUMBER_DANA_BO, NO_TELP_SELULER_BO, ALAMAT_TEMPAT_KERJA_BO, NO_TLP_TEMPAT_KERJA_BO, JENIS_KELAMIN_BO, STATUS_PERNIKAHAN_BO, NOMOR_IDENTITAS_PASANGAN, NAMA_PASANGAN, NAMA_IDENTITAS, NO_AKTA, TGL_AKTA, NO_SIUP_NO_LEGALITAS, TGL_TERBIT_SIUP_LEGALITAS, NO_TELP_KANTOR, BIDANG_USAHA_BD, BENTUK_BADAN_USAHA, NAMA_PENGURUS, NOMOR_IDENTITAS_PENGURUS, JENIS_KELAMIN_PENGURUS, ALAMAT_PENGURUS, KOTA_PENGURUS, TEMPAT_LAHIR_PENGURUS, TGL_LAHIR_PENGURUS, NEGARA_PENGURUS, KEWARGANEGARAAN_PENGURUS, JENIS_IDENTITAS_PENGURUS, NPWP_PENGURUS, JENIS_PEKERJAAN_PENGURUS, PROVINSI_PENGURUS, KECAMATAN_PENGURUS, KELURAHAN_PENGURUS, KODE_POS_PENGURUS, TEMPAT_PENDIRIAN, ACCOUNT_OFFICER, NEGARA_1, NO_TELP_1, TIPE_NASABAH, EMAIL, BIDANG_USAHA, STATUS_PEKERJAAN, TGL_EXPIRED_ID, NAMA_PERUSAHAAN_1, GOLONGAN_NASABAH_SID, BAHASA_YANG_DIGUNAKAN, AGAMA, RT_RW, KELOMPOK_NASABAH, RISK_PROFILE, CONSENT_NASABAH, NO_ALTERNATE, KODE_CABANG, TANGGAL_CIF, TANGGAL_LAHIR_PASANGAN, JUMLAH_TANGGUNGAN, CABANG_STAFF_BEKERJA, LAPORAN_KEUANGAN, PENDUDUK, NIP_KARYAWAN, STATUS_CIF_TERPAKAI, FLAG_PAJAK, UPDATE_TIME, PROCESSED_DATE, HUBUNGAN_NASABAH_DENGAN_BANK, NAMA_PEMILIK, NO_LEGAL_PEMILIK

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | nvarchar2(255) | HIST_CORE_BANKING.CIF | Expression2.CIF = CIF; JOIN Joiner1: CIF = CIF1; JOIN Joiner: CIF = CUSTOMER_CODE |
| NO_HP_PENGURUS | string(255) | nvarchar2(255) | DS_CUST_MSTR_CLONE_PARTITION.CUST_TYPE, DS_CUST_MSTR_CLONE_PARTITION.SMS_1 | JOIN Joiner1: CIF = CIF1; JOIN Joiner: CIF = CUSTOMER_CODE; Expression.NO_HP_PENGURUS = IIF(CUST_TYPE='C',SMS_1,NULL) |
| TGL_BERAKHIR_LEGALITAS | date/time(29) | timestamp(29) | DS_CUST_MSTR_CLONE_PARTITION.LEGAL_EXP_DATE | JOIN Joiner1: CIF = CIF1; JOIN Joiner: CIF = CUSTOMER_CODE; Expression.TGL_BERAKHIR_LEGALITAS = IIF(IS_DATE(LEGAL_EXP_DATE,'YYYYMMDD'),TO_DATE(LEGAL_EXP_DATE,'YYYYMMDD'),NULL) |
| TGL_EXPIRED_ID_YYYYMMDD | date/time(29) | timestamp(29) | (constant / system value) | JOIN Joiner1: CIF = CIF1; JOIN Joiner: CIF = CUSTOMER_CODE; Expression.TGL_EXPIRED_ID_YYYYMMDD = NULL |
| JABATAN_PENGURUS | string(255) | nvarchar2(255) | CORE_JABATAN_PENGURUS.JABATAN_PENGURUS | Expression2.JABATAN_PENGURUS = JABATAN_PENGURUS; JOIN Joiner1: CIF = CIF1 |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-27 | Low | SQL override aliases differ from source port names (positional match is OK, names misleading) |
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-Mapping__DMzGRA | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
