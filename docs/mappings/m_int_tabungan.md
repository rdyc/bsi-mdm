# Mapping `m_int_tabungan`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_tabungan |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | wf_core_banking |
| Transformations | 7 |
| Target columns mapped | 8 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=0001010000 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_DS_ACCOUNT_SHORT_CLONE[("Read_DS_ACCOUNT_SHORT_CLONE<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_TAB_ACCOUNT[["Write_REPL_TAB_ACCOUNT<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nWrite_REPL_TAB_ACCOUNT
  nExpression1 --> nUpdate_Strategy
  nRead_DS_ACCOUNT_SHORT_CLONE --> nAggregator
  nRead_DS_ACCOUNT_SHORT_CLONE --> nExpression
  nRead_DS_ACCOUNT_SHORT_CLONE --> nWrite_REPL_TAB_ACCOUNT
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Write_REPL_TAB_ACCOUNT | Target | 'REPL_TAB_ACCOUNT' @ Stg_Connection; load=Normal; truncate |
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | 'TABLE_REFRESH_CONTROL' @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | 'IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)' |
| Read_DS_ACCOUNT_SHORT_CLONE | Source | 'VW_DS_ACCOUNT_SHORT_CLONE' @ Stg_Connection, 6 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_DS_ACCOUNT_SHORT_CLONE** (`VW_DS_ACCOUNT_SHORT_CLONE` @ Stg_Connection)

```sql
SELECT
RECID, AS_OF_DT, CUSTOMER, CATEGORY, TO_DATE(OPENING_DATE,'YYYYMMDD') AS OPENING_DATE, TO_DATE(RPAD(DATE_TIME,10,'0'),'YYMMDDHH24MI') AS UPDATE_TIME FROM 
(SELECT RECID, CUSTOMER, CATEGORY, OPENING_DATE, DATE_TIME, AS_OF_DT FROM
(SELECT RECID, CUSTOMER, CATEGORY, OPENING_DATE, DATE_TIME, AS_OF_DT, ROW_NUMBER() OVER (
 PARTITION BY CUSTOMER 
 ORDER BY TO_DATE(OPENING_DATE,'YYYYMMDD') ASC, DATE_TIME DESC
 ) as rn FROM DS_ACCOUNT_SHORT_CLONE) WHERE rn=1 ) A
JOIN C_BO_JENIS_PRODUCT B ON A.CATEGORY = B.KODE_DESKRIPSI WHERE B.DESKRIPSI IN ('Tabungan','Giro') AND TRANSLATE(RECID, '0123456789','') IS NULL 
AND 
DATE_TIME>$P_UPDATED_AT
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | 'SYSTIMESTAMP()' |
| Expression1 | ID | string(10) | ''1D'' |
| Expression1 | SRC_SYSTEM | string(255) | ''Account'' |
| Expression1 | TABLE_NAME | string(255) | ''DS_ACCOUNT_SHORT'' |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | 'LAST_UPDATE_DATE' |
| Expression1 | PROCESS_DATE | date/time(29) | 'SYSTIMESTAMP()' |

## Target `REPL_TAB_ACCOUNT`

DB columns: 18, mapped: 3, primary key: **none defined**

**Unmapped DB columns:** CIF_ID, SUPERCIF, NOMOR_IDENTITAS, NAMA_IDENTITAS, JENIS_KELAMIN, TGL_LAHIR, TEMPAT_LAHIR, NAMA_IBU_KANDUNG, WARGA_NEGARA, TIPE_NASABAH, IS_FINANCING, ALAMAT, DATE_OF_FINANCING, DATE_OPEN_DEPOSITO, DATE_OPEN_CIF

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |
| CIF | string(255) | varchar2(255) | VW_DS_ACCOUNT_SHORT_CLONE.CUSTOMER |  |
| UPDATE_TIME | date/time(29) | timestamp(26) | VW_DS_ACCOUNT_SHORT_CLONE.UPDATE_TIME |  |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '1D' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'Account' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'DS_ACCOUNT_SHORT' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | VW_DS_ACCOUNT_SHORT_CLONE.UPDATE_TIME | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.max_update_time = max(update_time) |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

---
_MDM_BSI-MAP-m_int_tabungan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
