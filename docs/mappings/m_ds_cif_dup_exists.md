# Mapping `m_ds_cif_dup_exists`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_cif_dup_exists |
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
| Run by workflow(s) | wf_core_banking, wf_p_clone_cif_dup |
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_P_GLOBAL_PARAM[("Read_P_GLOBAL_PARAM<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_P_GLOBAL_PARAM --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Write_DUMMY_TARGET | Target | `DUMMY_TARGET` @ Stg_Connection; load=Normal; truncate |
| Read_P_GLOBAL_PARAM | Source | `P_GLOBAL_PARAM` @ Stg_Connection, 1 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_P_GLOBAL_PARAM** (`P_GLOBAL_PARAM` @ Stg_Connection)

```sql
SELECT VALUE_1 FROM P_GLOBAL_PARAM WHERE PARAM_NAME='SUPERCIF RUN ONLY ONCE'
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | OUTPUT | integer(10) | `IIF(VALUE_1='N',0,1)` |

## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | P_GLOBAL_PARAM.VALUE_1 |  |

---
_MDM_BSI-MAP-m_ds_cif_dup_exists | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
