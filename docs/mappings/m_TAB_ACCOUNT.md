# Mapping `m_TAB_ACCOUNT`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_TAB_ACCOUNT |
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
| Run by workflow(s) | wf_data_cleansing |
| Transformations | 11 |
| Target columns mapped | 18 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_REPL_TAB_ACCOUNT[("Read_REPL_TAB_ACCOUNT<br/>Source")]
  nWrite_STG_TAB_ACCOUNT[["Write_STG_TAB_ACCOUNT<br/>Target"]]
  nmpl_alamat_gabungan2(["mpl_alamat_gabungan2<br/>Mapplet"])
  nmpl_gender_standalone(["mpl_gender_standalone<br/>Mapplet"])
  nmpl_kewarganegaraan_standalone(["mpl_kewarganegaraan_standalone<br/>Mapplet"])
  nmpl_nama_ibu_kandung(["mpl_nama_ibu_kandung<br/>Mapplet"])
  nmpl_nama_identitas_standalone(["mpl_nama_identitas_standalone<br/>Mapplet"])
  nmpl_nomor_identitas_standalone(["mpl_nomor_identitas_standalone<br/>Mapplet"])
  nmpl_spcl_chr_standalone(["mpl_spcl_chr_standalone<br/>Mapplet"])
  nmpl_tipe_nasabah_standalone(["mpl_tipe_nasabah_standalone<br/>Mapplet"])
  nExpression --> nWrite_STG_TAB_ACCOUNT
  nRead_REPL_TAB_ACCOUNT --> nExpression
  nRead_REPL_TAB_ACCOUNT --> nmpl_alamat_gabungan2
  nRead_REPL_TAB_ACCOUNT --> nmpl_gender_standalone
  nRead_REPL_TAB_ACCOUNT --> nmpl_kewarganegaraan_standalone
  nRead_REPL_TAB_ACCOUNT --> nmpl_nama_ibu_kandung
  nRead_REPL_TAB_ACCOUNT --> nmpl_nama_identitas_standalone
  nRead_REPL_TAB_ACCOUNT --> nmpl_nomor_identitas_standalone
  nRead_REPL_TAB_ACCOUNT --> nmpl_spcl_chr_standalone
  nRead_REPL_TAB_ACCOUNT --> nmpl_tipe_nasabah_standalone
  nmpl_alamat_gabungan2 --> nExpression
  nmpl_gender_standalone --> nExpression
  nmpl_kewarganegaraan_standalone --> nExpression
  nmpl_nama_ibu_kandung --> nExpression
  nmpl_nama_identitas_standalone --> nExpression
  nmpl_nomor_identitas_standalone --> nExpression
  nmpl_spcl_chr_standalone --> nExpression
  nmpl_tipe_nasabah_standalone --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_REPL_TAB_ACCOUNT | Source | `REPL_TAB_ACCOUNT` @ Stg_Connection, 18 ports |
| mpl_kewarganegaraan_standalone | Mapplet | mapplet `mpl_kewarganegaraan_standalone` |
| mpl_nomor_identitas_standalone | Mapplet | mapplet `mpl_nomor_identitas_standalone` |
| mpl_spcl_chr_standalone | Mapplet | mapplet `mpl_spcl_chr_standalone` |
| mpl_tipe_nasabah_standalone | Mapplet | mapplet `mpl_tipe_nasabah_standalone` |
| mpl_alamat_gabungan2 | Mapplet | mapplet `mpl_alamat_gabungan2` |
| mpl_gender_standalone | Mapplet | mapplet `mpl_gender_standalone` |
| Expression | Expression | 10 output expressions |
| mpl_nama_identitas_standalone | Mapplet | mapplet `mpl_nama_identitas_standalone` |
| mpl_nama_ibu_kandung | Mapplet | mapplet `mpl_nama_ibu_kandung` |
| Write_STG_TAB_ACCOUNT | Target | `STG_TAB_ACCOUNT` @ Stg_Connection; load=Normal; truncate |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | NOMOR_IDENTITAS | string(255) | `NOMOR_IDENTITAS` |
| Expression | NAMA_IDENTITAS | string(255) | `NAMA_IDENTITAS` |
| Expression | JENIS_KELAMIN | string(255) | `JENIS_KELAMIN` |
| Expression | TEMPAT_LAHIR | string(255) | `TEMPAT_LAHIR` |
| Expression | WARGA_NEGARA | string(255) | `WARGA_NEGARA` |
| Expression | TIPE_NASABAH | string(10) | `TIPE_NASABAH` |
| Expression | ALAMAT | string(255) | `ALAMAT` |
| Expression | NAMA_IBU_KANDUNG | string(50) | `NAMA_IBU_KANDUNG` |
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression | O_UPDATE_TIME | date/time(29) | `ADD_TO_DATE(UPDATE_TIME, 'SS', 1)` |

## Target `STG_TAB_ACCOUNT`

DB columns: 18, mapped: 18, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF_ID | string(300) | nvarchar2(300) | REPL_TAB_ACCOUNT.CIF_ID |  |
| SUPERCIF | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.SUPERCIF |  |
| CIF | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.CIF |  |
| NOMOR_IDENTITAS | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.NOMOR_IDENTITAS | Expression.NOMOR_IDENTITAS = NOMOR_IDENTITAS; Expression.O_NOMOR_IDENTITAS = REG_REPLACE(NOMOR_IDENTITAS,'[^0-9]',''); mapplet:mpl_nomor_identitas_standalone |
| NAMA_IDENTITAS | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.NAMA_IDENTITAS | Expression.NAMA_IDENTITAS = NAMA_IDENTITAS; Expression.OUTPUT_NAMA_IDENTITAS = REG_REPLACE(REPLACESTR(1,REG_REPLACE(UPPER(NAMA_IDENTITAS),'[!@#$%&*()?/""]',''), '�', ''), CHR(39), ''); mapplet:mpl_nama_identitas_standalone |
| JENIS_KELAMIN | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.JENIS_KELAMIN | Standardizer.O_JENIS_KELAMIN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN = UPPER(JENIS_KELAMIN); mapplet:mpl_gender_standalone |
| TGL_LAHIR | date/time(29) | timestamp(29) | REPL_TAB_ACCOUNT.TGL_LAHIR |  |
| TEMPAT_LAHIR | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.TEMPAT_LAHIR | Expression.TEMPAT_LAHIR = TEMPAT_LAHIR; Expression.O_TEMPAT_LAHIR = REPLACESTR(1,REG_REPLACE(UPPER(TEMPAT_LAHIR),'[!@#$%&*()_?/]',''), 'CIF TIDAK DIGUNAKAN', ''); mapplet:mpl_spcl_chr_standalone |
| WARGA_NEGARA | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.WARGA_NEGARA | Standardizer.OUT_WARGA_NEGARA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; Expression.OUT_WARGA_NEGARA = IIF(UPPER(WARGA_NEGARA) = 'ID', 'ID', UPPER(WARGA_NEGARA)); mapplet:mpl_kewarganegaraan_standalone |
| TIPE_NASABAH | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.TIPE_NASABAH | Expression.TIPE_NASABAH = TIPE_NASABAH; Expression.O_TIPE_NASABAH = UPPER(Tipe_Nasabah); mapplet:mpl_tipe_nasabah_standalone |
| IS_FINANCING | string(2) | nvarchar2(2) | REPL_TAB_ACCOUNT.IS_FINANCING |  |
| ALAMAT | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.ALAMAT | Standardizer.O_ALAMAT <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression.OUT_ALAMAT = UPPER(ALAMAT); mapplet:mpl_alamat_gabungan2 |
| DATE_OF_FINANCING | date/time(29) | timestamp(29) | REPL_TAB_ACCOUNT.DATE_OF_FINANCING |  |
| DATE_OPEN_DEPOSITO | date/time(29) | timestamp(29) | REPL_TAB_ACCOUNT.DATE_OPEN_DEPOSITO |  |
| DATE_OPEN_CIF | date/time(29) | timestamp(29) | REPL_TAB_ACCOUNT.DATE_OPEN_CIF |  |
| NAMA_IBU_KANDUNG | string(255) | nvarchar2(255) | REPL_TAB_ACCOUNT.NAMA_IBU_KANDUNG | Expression.NAMA_IBU_KANDUNG = NAMA_IBU_KANDUNG; Expression.OUT_NAMA_IBU_KANDUNG = RTRIM(LTRIM(REG_REPLACE(UPPER(NAMA_IBU_KANDUNG),'[\r\n\t\!@#$%&*()?/]',' '))); mapplet:mpl_nama_ibu_kandung |
| PROCESSED_DATE | date/time(29) | timestamp(29) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| UPDATE_TIME | date/time(29) | timestamp(29) | REPL_TAB_ACCOUNT.UPDATE_TIME | Expression.O_UPDATE_TIME = ADD_TO_DATE(UPDATE_TIME, 'SS', 1) |

---
_MDM_BSI-MAP-m_TAB_ACCOUNT | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
