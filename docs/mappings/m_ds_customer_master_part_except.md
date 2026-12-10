# Mapping `m_ds_customer_master_part_except`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_customer_master_part_except |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (core-banking DWH clone) |
| Run by workflow(s) | **none** |
| Transformations | 4 |
| Target columns mapped | 3 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nFilter["Filter<br/>Filter"]
  nRead_DS_CUSTOMER_MASTER[("Read_DS_CUSTOMER_MASTER<br/>Source")]
  nWrite_DS_CUST_MSTR_EXCEPT[["Write_DS_CUST_MSTR_EXCEPT<br/>Target"]]
  nExpression --> nFilter
  nFilter --> nWrite_DS_CUST_MSTR_EXCEPT
  nRead_DS_CUSTOMER_MASTER --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 3 output expressions |
| Read_DS_CUSTOMER_MASTER | Source | 'DS_CUSTOMER_MASTER' @ DWH, 133 ports |
| Filter | Filter | 'Anomali='NOT OK'' |
| Write_DS_CUST_MSTR_EXCEPT | Target | 'DS_CUST_MSTR_EXCEPT' @ Stg_Connection; load=Normal; truncate |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | BATCH_NO | integer(10) | 'ABS(MOD(CRC32(CUSTOMER_CODE),40)) --MOD(ABS(CRC32(CUSTOMER_CODE)),40)' |
| Expression | BATCH_NO1 | integer(10) | 'ABS(MOD(CRC32(CUSTOMER_CODE),40)) --MOD(ABS(CRC32(CUSTOMER_CODE)),40)' |
| Expression | Anomali | string(10) | 'IIF(BATCH_NO1>=0 AND BATCH_NO1<=39,'OK','NOT OK')' |

## Target `DS_CUST_MSTR_EXCEPT`

DB columns: 3, mapped: 3, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CUSTOMER_CODE | string(150) | nvarchar2(150) | DS_CUSTOMER_MASTER.CUSTOMER_CODE | FILTER Anomali='NOT OK' |
| BATCH_NO | integer(10) | number(p,s)(10) | DS_CUSTOMER_MASTER.CUSTOMER_CODE | FILTER Anomali='NOT OK'; Expression.BATCH_NO = ABS(MOD(CRC32(CUSTOMER_CODE),40)) --MOD(ABS(CRC32(CUSTOMER_CODE)),40) |
| Anomali | string(10) | nvarchar2(10) | (constant / system value) | FILTER Anomali='NOT OK'; Expression.Anomali = IIF(BATCH_NO1>=0 AND BATCH_NO1<=39,'OK','NOT OK') |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-11 | Medium | Source precision larger than target column precision (possible truncation) |
| F-28 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ds_customer_master_part_except | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
