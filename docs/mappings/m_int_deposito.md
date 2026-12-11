# Mapping `m_int_deposito`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_deposito |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | wf_core_banking |
| Transformations | 7 |
| Target columns mapped | 9 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=0001010000 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_DS_AZ_ACCOUNT_N_CLONE[("Read_DS_AZ_ACCOUNT_N_CLONE<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_DEPOSITO[["Write_REPL_DEPOSITO<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nWrite_REPL_DEPOSITO
  nExpression1 --> nUpdate_Strategy
  nRead_DS_AZ_ACCOUNT_N_CLONE --> nAggregator
  nRead_DS_AZ_ACCOUNT_N_CLONE --> nExpression
  nRead_DS_AZ_ACCOUNT_N_CLONE --> nWrite_REPL_DEPOSITO
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_REPL_DEPOSITO | Target | `REPL_DEPOSITO` @ Stg_Connection; load=Normal; truncate |
| Expression | Expression | 1 output expressions |
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | `TABLE_REFRESH_CONTROL` @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | `IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)` |
| Read_DS_AZ_ACCOUNT_N_CLONE | Source | `DS_AZ_ACCOUNT_N_CLONE` @ Stg_Connection, 4 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_DS_AZ_ACCOUNT_N_CLONE** (`DS_AZ_ACCOUNT_N_CLONE` @ Stg_Connection)

```sql
SELECT A.RECID, A.CIF, TO_DATE(A.VALUE_DATE,'YYYYMMDD') AS DATE_OPEN_DEPOSITO, TO_DATE(A.DATE_TIME,'YYMMDDHH24MI') AS UPDATE_TIME 
FROM (SELECT RECID, CIF, CATEGORY, VALUE_DATE, DATE_TIME, AS_OF_DT FROM 
(SELECT RECID, CIF, CATEGORY, VALUE_DATE, DATE_TIME, AS_OF_DT, ROW_NUMBER() OVER (
 PARTITION BY CIF 
 ORDER BY TO_DATE(VALUE_DATE,'YYYYMMDD') ASC, DATE_TIME DESC
 ) as rn FROM 
DS_AZ_ACCOUNT_N_CLONE) WHERE rn=1) A, C_BO_JENIS_PRODUCT C 
WHERE A.CATEGORY = C.KODE_DESKRIPSI 
AND C.DESKRIPSI = 'Deposito'
AND DATE_TIME > $P_UPDATED_AT
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression1 | ID | string(10) | `'1B'` |
| Expression1 | SRC_SYSTEM | string(255) | `'Deposito'` |
| Expression1 | TABLE_NAME | string(255) | `'DS_AZ_ACCOUNT_N'` |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | `LAST_UPDATE_DATE` |
| Expression1 | PROCESS_DATE | date/time(29) | `SYSTIMESTAMP()` |

## Target `REPL_DEPOSITO`

DB columns: 18, mapped: 4, primary key: **none defined**

**Unmapped DB columns:** CIF_ID, SUPERCIF, NOMOR_IDENTITAS, NAMA_IDENTITAS, JENIS_KELAMIN, TGL_LAHIR, TEMPAT_LAHIR, NAMA_IBU_KANDUNG, WARGA_NEGARA, TIPE_NASABAH, IS_FINANCING, ALAMAT, DATE_OF_FINANCING, DATE_OPEN_CIF

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| CIF | string(255) | varchar2(255) | DS_AZ_ACCOUNT_N_CLONE.CIF |  |
| DATE_OPEN_DEPOSITO | date/time(29) | date(19) | DS_AZ_ACCOUNT_N_CLONE.DATE_OPEN_DEPOSITO |  |
| UPDATE_TIME | date/time(29) | timestamp(26) | DS_AZ_ACCOUNT_N_CLONE.UPDATE_TIME |  |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '1B' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'Deposito' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'DS_AZ_ACCOUNT_N' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | DS_AZ_ACCOUNT_N_CLONE.UPDATE_TIME | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.max_update_time = max(update_time) |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

---
_MDM_BSI-MAP-m_int_deposito | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
