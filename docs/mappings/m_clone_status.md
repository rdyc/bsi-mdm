# Mapping `m_clone_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_clone_status |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | X Other |
| Run by workflow(s) | wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n |
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | p_table_name=DS_CUST_MSTR_CLONE_PARTITION |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_CLONE_DWH_STATUS[("Read_CLONE_DWH_STATUS<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_CLONE_DWH_STATUS --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_CLONE_DWH_STATUS | Source | 'CLONE_DWH_STATUS' @ Stg_Connection, 3 ports; filter '"CLONE_DWH_STATUS"."TABLE_NAME"='$p_table_name'' |
| Write_DUMMY_TARGET | Target | 'DUMMY_TARGET' @ Stg_Connection; load=Normal |
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | Field | integer(10) | 'TO_INTEGER(STATUS)' |

## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | CLONE_DWH_STATUS.TABLE_NAME |  |

---
_MDM_BSI-MAP-m_clone_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
