# Mapping `m_update_status_clone`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_update_status_clone |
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
| Transformations | 2 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | p_table_name=DS_CUST_MSTR_CLONE_PARTITION, p_status=2 |

## Data flow

```mermaid
flowchart LR
  nRead_DUMMY_SOURCE[("Read_DUMMY_SOURCE<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nRead_DUMMY_SOURCE --> nWrite_DUMMY_TARGET
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DUMMY_SOURCE | Source | 'DUMMY_SOURCE' @ Stg_Connection, 1 ports |
| Write_DUMMY_TARGET | Target | 'DUMMY_TARGET' @ Stg_Connection; load=Normal; truncate; preSQL 'update CLONE_DWH_STATUS set status='$p_status' where table_name='$p_table_name' ...' |

## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | DUMMY_SOURCE.ID |  |

---
_MDM_BSI-MAP-m_update_status_clone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
