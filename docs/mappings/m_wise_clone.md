# Mapping `m_wise_clone`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_wise_clone |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S13_Wise |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | wf_source_wise |
| Transformations | 7 |
| Target columns mapped | 17 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19700101132044 |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_TBL_APLIKASI[("Read_TBL_APLIKASI<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_REPL_WISE_CLONE[["Write_REPL_WISE_CLONE<br/>Target"]]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nWrite_REPL_WISE_CLONE
  nExpression1 --> nUpdate_Strategy
  nRead_TBL_APLIKASI --> nAggregator
  nRead_TBL_APLIKASI --> nExpression
  nRead_TBL_APLIKASI --> nWrite_REPL_WISE_CLONE
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_TBL_APLIKASI | Source | 'TBL_APLIKASI' @ WISE_GRIYA, 11 ports; **SQL override** (SEMI) |
| Aggregator | Aggregator | 2 aggregate ports |
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | 'TABLE_REFRESH_CONTROL' @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | 'IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)' |
| Write_REPL_WISE_CLONE | Target | 'REPL_WISE_CLONE' @ Stg_Connection; load=Normal; truncate |
| Expression | Expression | 1 output expressions |

## Source SQL overrides

**Read_TBL_APLIKASI** (`TBL_APLIKASI` @ WISE_GRIYA)

```sql
SELECT S.NO_APLIKASI,
 S.DATA,
 S.CREATE_DATE,
 S.UPDATE_DATE,
 S.BRANCH_CODE,
 S.TIPE_CUSTOMER,
 S.NAMA_CUSTOMER,
 S.NO_KTP,
 S.CIF,
 S.JENIS_PRODUK,
 LEAST(nvl(S.UPDATE_DATE,S.CREATE_DATE ) ,nvl( S.CREATE_DATE, S.UPDATE_DATE )) AS Oldest_date
 FROM ILOS.TBL_APLIKASI S
WHERE 
--(S.CREATE_DATE > '2020-01-01' OR S.UPDATE_DATE > '2020-01-01')
FLOW_CODE IN ('LIVE-IMPLAN','LIVE-PENSIUN','LIVE')
AND CIF IS NOT NULL
AND LEAST(nvl(S.UPDATE_DATE,S.CREATE_DATE ) ,nvl( S.CREATE_DATE, S.UPDATE_DATE ))> TIMESTAMP_FORMAT($P_UPDATED_AT,'YYYYMMDDHH24MISSFF3')
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression1 | ID | string(10) | ''13'' |
| Expression1 | SRC_SYSTEM | string(255) | ''WISE'' |
| Expression1 | TABLE_NAME | string(255) | ''CUSTOMER'' |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | 'LAST_UPDATE_DATE' |
| Expression1 | PROCESS_DATE | date/time(29) | 'SYSTIMESTAMP()' |
| Expression | PROCESSED_DATE | date/time(29) | 'SYSTIMESTAMP()' |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '13' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'WISE' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'CUSTOMER' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | TBL_APLIKASI.OLDEST_DATE | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.max_update_time = max(update_time) |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

## Target `REPL_WISE_CLONE`

DB columns: 12, mapped: 12, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| NO_APLIKASI | string(255) | varchar2(255) | TBL_APLIKASI.NO_APLIKASI |  |
| DATA | text(1048576) | clob(1048576) | TBL_APLIKASI.DATA |  |
| CREATE_DATE | date/time(29) | date(19) | TBL_APLIKASI.CREATE_DATE |  |
| UPDATE_DATE | date/time(29) | date(19) | TBL_APLIKASI.UPDATE_DATE |  |
| BRANCH_CODE | string(255) | varchar2(255) | TBL_APLIKASI.BRANCH_CODE |  |
| TIPE_CUSTOMER | string(255) | varchar2(255) | TBL_APLIKASI.TIPE_CUSTOMER |  |
| NAMA_CUSTOMER | string(255) | varchar2(255) | TBL_APLIKASI.NAMA_CUSTOMER |  |
| NO_KTP | string(255) | varchar2(255) | TBL_APLIKASI.NO_KTP |  |
| CIF | string(255) | varchar2(255) | TBL_APLIKASI.CIF |  |
| JENIS_PRODUK | string(255) | varchar2(255) | TBL_APLIKASI.JENIS_PRODUK |  |
| OLDEST_DATE | date/time(29) | date(19) | TBL_APLIKASI.OLDEST_DATE |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Low | Pushdown optimisation is set on 10 of 285 mappings and not on the rest |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_wise_clone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
