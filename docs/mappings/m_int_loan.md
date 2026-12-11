# Mapping `m_int_loan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_loan |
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
| Target columns mapped | 11 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19450817010101 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_DS_LD_LOANS_DEPOSITS_N_CLONE[("Read_DS_LD_LOANS_DEPOSITS_N_CLONE<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_LOAN[["Write_REPL_LOAN<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nAggregator
  nExpression --> nWrite_REPL_LOAN
  nExpression1 --> nUpdate_Strategy
  nRead_DS_LD_LOANS_DEPOSITS_N_CLONE --> nExpression
  nRead_DS_LD_LOANS_DEPOSITS_N_CLONE --> nWrite_REPL_LOAN
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_REPL_LOAN | Target | `REPL_LOAN` @ Stg_Connection; load=Normal; truncate |
| Expression | Expression | 4 output expressions |
| Read_DS_LD_LOANS_DEPOSITS_N_CLONE | Source | `DS_LD_LOANS_DEPOSITS_N_CLONE` @ Stg_Connection, 6 ports; **SQL override** (SEMI) |
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | `TABLE_REFRESH_CONTROL` @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | `IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)` |

## Source SQL overrides

**Read_DS_LD_LOANS_DEPOSITS_N_CLONE** (`DS_LD_LOANS_DEPOSITS_N_CLONE` @ Stg_Connection)

```sql
SELECT
 RECID,
 AS_OF_DT,
 CIF,
 VALUE_DATE,
 AMOUNT,
 DATE_TIME
FROM 
 (SELECT RECID,
 AS_OF_DT,
 CIF,
 VALUE_DATE,
 AMOUNT,
 DATE_TIME, ROW_NUMBER() OVER (
 PARTITION BY CIF 
 ORDER BY TO_DATE(VALUE_DATE,'YYYYMMDD') ASC
 ) as rn FROM 
DS_LD_LOANS_DEPOSITS_N_CLONE) WHERE rn=1 AND
VALUE_DATE > SUBSTR($P_UPDATED_AT,1,8)
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression | IS_FINANCING | string(10) | `'Y'` |
| Expression | DATE_OF_FINANCING | date/time(29) | `TO_DATE(VALUE_DATE,'YYYYMMDD')` |
| Expression | UPDATE_TIME | date/time(29) | `TO_DATE(AS_OF_DT,'MM/DD/YYYY HH24:MI:SS')` |
| Expression1 | ID | string(10) | `'1C'` |
| Expression1 | SRC_SYSTEM | string(255) | `'Loan'` |
| Expression1 | TABLE_NAME | string(255) | `'DS_LD_LOANS_DEPOSITS_N'` |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | `LAST_UPDATE_DATE` |
| Expression1 | PROCESS_DATE | date/time(29) | `SYSTIMESTAMP()` |

## Target `REPL_LOAN`

DB columns: 19, mapped: 6, primary key: **none defined**

**Unmapped DB columns:** CIF_ID, SUPERCIF, NOMOR_IDENTITAS, NAMA_IDENTITAS, JENIS_KELAMIN, TGL_LAHIR, TEMPAT_LAHIR, NAMA_IBU_KANDUNG, WARGA_NEGARA, TIPE_NASABAH, ALAMAT, DATE_OPEN_DEPOSITO, DATE_OPEN_CIF

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| IS_FINANCING | string(2) | varchar2(2) | (constant / system value) | Expression.IS_FINANCING = 'Y' |
| CIF | string(255) | varchar2(255) | DS_LD_LOANS_DEPOSITS_N_CLONE.CIF |  |
| DATE_OF_FINANCING | date/time(29) | date(19) | DS_LD_LOANS_DEPOSITS_N_CLONE.VALUE_DATE | Expression.DATE_OF_FINANCING = TO_DATE(VALUE_DATE,'YYYYMMDD') |
| AMOUNT | double(15) | number(15) | DS_LD_LOANS_DEPOSITS_N_CLONE.AMOUNT |  |
| UPDATE_TIME | date/time(29) | timestamp(26) | DS_LD_LOANS_DEPOSITS_N_CLONE.AS_OF_DT | Expression.UPDATE_TIME = TO_DATE(AS_OF_DT,'MM/DD/YYYY HH24:MI:SS') |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '1C' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'Loan' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'DS_LD_LOANS_DEPOSITS_N' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | DS_LD_LOANS_DEPOSITS_N_CLONE.VALUE_DATE | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.max_update_time = max(update_time); Expression.DATE_OF_FINANCING = TO_DATE(VALUE_DATE,'YYYYMMDD') |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

---
_MDM_BSI-MAP-m_int_loan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
