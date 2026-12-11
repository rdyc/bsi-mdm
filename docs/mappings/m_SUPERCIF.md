# Mapping `m_SUPERCIF`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_SUPERCIF |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Layer | L3 Cleansing (REPL_* -> STG_*) |
| Run by workflow(s) | wf_data_cleansing, wf_recover_supercif |
| Transformations | 12 |
| Target columns mapped | 17 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nCopyOf_mpl_alamat_new(["CopyOf_mpl_alamat_new<br/>Mapplet"])
  nExpression["Expression<br/>Expression"]
  nRead_REPL_SUPERCIF[("Read_REPL_SUPERCIF<br/>Source")]
  nWrite_STG_SUPERCIF[["Write_STG_SUPERCIF<br/>Target"]]
  nmpl_gender_standalone(["mpl_gender_standalone<br/>Mapplet"])
  nmpl_kewarganegaraan_standalone(["mpl_kewarganegaraan_standalone<br/>Mapplet"])
  nmpl_nama_ibu_kandung(["mpl_nama_ibu_kandung<br/>Mapplet"])
  nmpl_nama_identitas_standalone(["mpl_nama_identitas_standalone<br/>Mapplet"])
  nmpl_nama_no_title_standalone(["mpl_nama_no_title_standalone<br/>Mapplet"])
  nmpl_nomor_identitas_standalone(["mpl_nomor_identitas_standalone<br/>Mapplet"])
  nmpl_spcl_chr_standalone(["mpl_spcl_chr_standalone<br/>Mapplet"])
  nmpl_tipe_nasabah_standalone(["mpl_tipe_nasabah_standalone<br/>Mapplet"])
  nCopyOf_mpl_alamat_new --> nExpression
  nExpression --> nWrite_STG_SUPERCIF
  nRead_REPL_SUPERCIF --> nCopyOf_mpl_alamat_new
  nRead_REPL_SUPERCIF --> nExpression
  nRead_REPL_SUPERCIF --> nmpl_gender_standalone
  nRead_REPL_SUPERCIF --> nmpl_kewarganegaraan_standalone
  nRead_REPL_SUPERCIF --> nmpl_nama_ibu_kandung
  nRead_REPL_SUPERCIF --> nmpl_nama_identitas_standalone
  nRead_REPL_SUPERCIF --> nmpl_nama_no_title_standalone
  nRead_REPL_SUPERCIF --> nmpl_nomor_identitas_standalone
  nRead_REPL_SUPERCIF --> nmpl_spcl_chr_standalone
  nRead_REPL_SUPERCIF --> nmpl_tipe_nasabah_standalone
  nmpl_gender_standalone --> nExpression
  nmpl_kewarganegaraan_standalone --> nExpression
  nmpl_nama_ibu_kandung --> nExpression
  nmpl_nama_identitas_standalone --> nExpression
  nmpl_nama_no_title_standalone --> nExpression
  nmpl_nomor_identitas_standalone --> nExpression
  nmpl_spcl_chr_standalone --> nExpression
  nmpl_tipe_nasabah_standalone --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_REPL_SUPERCIF | Source | `REPL_SUPERCIF` @ Stg_Connection, 16 ports |
| mpl_kewarganegaraan_standalone | Mapplet | mapplet `mpl_kewarganegaraan_standalone` |
| mpl_nama_no_title_standalone | Mapplet | mapplet `mpl_nama_no_title_standalone` |
| mpl_nomor_identitas_standalone | Mapplet | mapplet `mpl_nomor_identitas_standalone` |
| mpl_spcl_chr_standalone | Mapplet | mapplet `mpl_spcl_chr_standalone` |
| mpl_tipe_nasabah_standalone | Mapplet | mapplet `mpl_tipe_nasabah_standalone` |
| mpl_gender_standalone | Mapplet | mapplet `mpl_gender_standalone` |
| Expression | Expression | 9 output expressions |
| mpl_nama_identitas_standalone | Mapplet | mapplet `mpl_nama_identitas_standalone` |
| mpl_nama_ibu_kandung | Mapplet | mapplet `mpl_nama_ibu_kandung` |
| Write_STG_SUPERCIF | Target | `STG_SUPERCIF` @ Stg_Connection; load=Normal; truncate |
| CopyOf_mpl_alamat_new | Mapplet | mapplet `CopyOf_mpl_alamat_new` |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | NOMOR_IDENTITAS | string(255) | `NOMOR_IDENTITAS` |
| Expression | NAMA_IDENTITAS | string(255) | `NAMA_IDENTITAS` |
| Expression | JENIS_KELAMIN | string(255) | `JENIS_KELAMIN` |
| Expression | TEMPAT_LAHIR | string(255) | `TEMPAT_LAHIR` |
| Expression | NAMA_IBU_KANDUNG_NO_TITLE | string(255) | `NAMA_IBU_KANDUNG_NO_TITLE` |
| Expression | WARGA_NEGARA | string(255) | `WARGA_NEGARA` |
| Expression | TIPE_NASABAH | string(10) | `TIPE_NASABAH` |
| Expression | ALAMAT | string(255) | `ALAMAT` |
| Expression | NAMA_IBU_KANDUNG | string(50) | `NAMA_IBU_KANDUNG` |

## Target `STG_SUPERCIF`

DB columns: 17, mapped: 17, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF_ID | string(300) | nvarchar2(300) | REPL_SUPERCIF.CIF_ID |  |
| SUPERCIF | string(255) | nvarchar2(255) | REPL_SUPERCIF.SUPERCIF |  |
| CIF | string(255) | nvarchar2(255) | REPL_SUPERCIF.CIF |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | REPL_SUPERCIF.NOMOR_IDENTITAS | Expression.NOMOR_IDENTITAS = NOMOR_IDENTITAS; Expression.O_NOMOR_IDENTITAS = REG_REPLACE(NOMOR_IDENTITAS,'[^0-9]',''); mapplet:mpl_nomor_identitas_standalone |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | REPL_SUPERCIF.NAMA_IDENTITAS | Expression.NAMA_IDENTITAS = NAMA_IDENTITAS; Expression.OUTPUT_NAMA_IDENTITAS = REG_REPLACE(REPLACESTR(1,REG_REPLACE(UPPER(NAMA_IDENTITAS),'[!@#$%&*()?/""]',''), '�', ''), CHR(39), ''); mapplet:mpl_nama_identitas_standalone |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | REPL_SUPERCIF.JENIS_KELAMIN | Standardizer.O_JENIS_KELAMIN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN = UPPER(JENIS_KELAMIN); mapplet:mpl_gender_standalone |
| TGL_LAHIR | date/time(29) | timestamp(29) | REPL_SUPERCIF.TGL_LAHIR |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | REPL_SUPERCIF.TEMPAT_LAHIR | Expression.TEMPAT_LAHIR = TEMPAT_LAHIR; Expression.O_TEMPAT_LAHIR = REPLACESTR(1,REG_REPLACE(UPPER(TEMPAT_LAHIR),'[!@#$%&*()_?/]',''), 'CIF TIDAK DIGUNAKAN', ''); mapplet:mpl_spcl_chr_standalone |
| NAMA_IBU_KANDUNG_NO_TITLE | string(255) | nvarchar2(255) | REPL_SUPERCIF.NAMA_IBU_KANDUNG | Standardizer.OUT_NAMA_IBU_NO_TITLE <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLXqQbVzEfG7z-AauAse1A,Remove Reference Table Matches; Expression.NAMA_IBU_KANDUNG_NO_TITLE = IIF(ISNULL(NAMA_IBU_KANDUNG) OR LTRIM(NAMA_IBU_KANDUNG) = ... |
| WARGA_NEGARA | string(255) | nvarchar2(255) | REPL_SUPERCIF.WARGA_NEGARA | Standardizer.OUT_WARGA_NEGARA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; Expression.OUT_WARGA_NEGARA = IIF(UPPER(WARGA_NEGARA) = 'ID', 'ID', UPPER(WARGA_NEGARA)); mapplet:mpl_kewarganegaraan_standalone |
| TIPE_NASABAH | string(10) | nvarchar2(10) | REPL_SUPERCIF.TIPE_NASABAH | Expression.TIPE_NASABAH = TIPE_NASABAH; Expression.O_TIPE_NASABAH = UPPER(Tipe_Nasabah); mapplet:mpl_tipe_nasabah_standalone |
| IS_FINANCING | string(2) | nvarchar2(2) | REPL_SUPERCIF.IS_FINANCING |  |
| ALAMAT | string(255) | nvarchar2(255) | REPL_SUPERCIF.ALAMAT | Standardizer.NEW_ALAMAT <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.NEW_ALAMAT = RTRIM(LTRIM(UPPER(REG_REPLACE(ALAMAT, '[\r\n\t!@#$%^*?<>"]', '')))); mapplet:CopyOf_mpl_alamat_new |
| DATE_OF_FINANCING | date/time(29) | timestamp(29) | REPL_SUPERCIF.DATE_OF_FINANCING |  |
| DATE_OPEN_DEPOSITO | date/time(29) | timestamp(29) | REPL_SUPERCIF.DATE_OPEN_DEPOSITO |  |
| DATE_OPEN_CIF | date/time(29) | timestamp(29) | REPL_SUPERCIF.DATE_OPEN_CIF |  |
| NAMA_IBU_KANDUNG | string(50) | nvarchar2(50) | REPL_SUPERCIF.NAMA_IBU_KANDUNG | Expression.NAMA_IBU_KANDUNG = NAMA_IBU_KANDUNG; Expression.OUT_NAMA_IBU_KANDUNG = RTRIM(LTRIM(REG_REPLACE(UPPER(NAMA_IBU_KANDUNG),'[\r\n\t\!@#$%&*()?/]',' '))); mapplet:mpl_nama_ibu_kandung |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-12 | Medium | Source precision larger than target column precision (possible truncation) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_SUPERCIF | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
