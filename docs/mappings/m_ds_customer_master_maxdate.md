# Mapping `m_ds_customer_master_maxdate`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_customer_master_maxdate |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (core-banking DWH clone) |
| Run by workflow(s) | wf_customer |
| Transformations | 6 |
| Target columns mapped | 5 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nAggregator["Aggregator<br/>Aggregator"]
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nRead_T_MAX_UPDATE_CORE[("Read_T_MAX_UPDATE_CORE<br/>Source")]
  nUpdate_Strategy["Update_Strategy<br/>UpdateStrategy"]
  nWrite_TABLE_REFRESH_CONTROL[["Write_TABLE_REFRESH_CONTROL<br/>Target"]]
  nAggregator --> nExpression1
  nExpression --> nAggregator
  nExpression1 --> nUpdate_Strategy
  nRead_T_MAX_UPDATE_CORE --> nExpression
  nUpdate_Strategy --> nWrite_TABLE_REFRESH_CONTROL
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression1 | Expression | 5 output expressions |
| Write_TABLE_REFRESH_CONTROL | Target | `TABLE_REFRESH_CONTROL` @ Stg_Connection; load=Normal; update strategy=UpdateElseInsert |
| Update_Strategy | UpdateStrategy | `IIF(ISNULL(ID), DD_INSERT, DD_UPDATE)` |
| Aggregator | Aggregator | 1 aggregate ports |
| Expression | Expression | 1 output expressions |
| Read_T_MAX_UPDATE_CORE | Source | `T_MAX_UPDATE_CORE` @ Stg_Connection, 2 ports |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression1 | ID | string(10) | `'1A'` |
| Expression1 | SRC_SYSTEM | string(255) | `'Core Banking'` |
| Expression1 | TABLE_NAME | string(255) | `'DS_CUSTOMER_MASTER'` |
| Expression1 | LAST_UPDATE_DATE | date/time(29) | `LAST_UPDATE_DATE` |
| Expression1 | PROCESS_DATE | date/time(29) | `SYSTIMESTAMP()` |
| Expression | GROUPING | string(10) | `'A'` |

## Target `TABLE_REFRESH_CONTROL`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | varchar2(22) | (constant / system value) | Expression1.ID = '1A' |
| SRC_SYSTEM | string(255) | varchar2(255) | (constant / system value) | Expression1.SRC_SYSTEM = 'Core Banking' |
| TABLE_NAME | string(255) | varchar2(255) | (constant / system value) | Expression1.TABLE_NAME = 'DS_CUSTOMER_MASTER' |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | T_MAX_UPDATE_CORE.MAX_UPDATE_TIME | Expression1.LAST_UPDATE_DATE = LAST_UPDATE_DATE; Aggregator.MAX_UPDATE_TIME = MAX(UPDATE_TIME) |
| PROCESS_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression1.PROCESS_DATE = SYSTIMESTAMP() |

---
_MDM_BSI-MAP-m_ds_customer_master_maxdate | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
