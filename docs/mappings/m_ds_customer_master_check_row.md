# Mapping `m_ds_customer_master_check_row`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_customer_master_check_row |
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
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_DS_CUSTOMER_MASTER_EXISTS1[("Read_DS_CUSTOMER_MASTER_EXISTS1<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_DS_CUSTOMER_MASTER_EXISTS1 --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 0 output expressions |
| Write_DUMMY_TARGET | Target | `DUMMY_TARGET` @ Stg_Connection; load=Normal; truncate |
| Read_DS_CUSTOMER_MASTER_EXISTS1 | Source | `DS_CUSTOMER_MASTER_EXISTS` @ DWH, 1 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_DS_CUSTOMER_MASTER_EXISTS1** (`DS_CUSTOMER_MASTER_EXISTS` @ DWH)

```sql
SELECT CASE WHEN COUNT(*) > 0 THEN 1 ELSE 0 END AS STATUS FROM (SELECT 1 FROM EDW.DS_CUSTOMER_MASTER WHERE ROWNUM=1)
```


## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field2

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field1 | double(15) | number(15) | DS_CUSTOMER_MASTER_EXISTS.STATUS |  |

---
_MDM_BSI-MAP-m_ds_customer_master_check_row | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
