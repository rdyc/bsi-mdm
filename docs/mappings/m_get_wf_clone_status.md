# Mapping `m_get_wf_clone_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_get_wf_clone_status |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | X Other |
| Run by workflow(s) | wf_source_customer |
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_V_WORKFLOW_STATUS[("Read_V_WORKFLOW_STATUS<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_V_WORKFLOW_STATUS --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_V_WORKFLOW_STATUS | Source | `V_WORKFLOW_STATUS` @ Stg_Connection, 3 ports; **SQL override** (SEMI) |
| Write_DUMMY_TARGET | Target | `DUMMY_TARGET` @ Stg_Connection; load=Normal; truncate |
| Expression | Expression | 0 output expressions |

## Source SQL overrides

**Read_V_WORKFLOW_STATUS** (`V_WORKFLOW_STATUS` @ Stg_Connection)

```sql
SELECT 'SUCCESS CLONE SUM' NAME,
 COUNT(1) JUMLAH,
 F_GET_SUPERCIF() AS CEK_SUPERCIF
FROM V_WORKFLOW_STATUS
WHERE WF_NAME IN ('wf_p_clone_customer_partner',
'wf_p_clone_customer_board',
'wf_p_clone_customer_ben_owner',
'wf_p_clone_az_account_n',
'wf_p_clone_account_short',
'wf_p_clone_customer',
'wf_p_clone_cif_dup',
'wf_p_clone_ld_loans_deposits_n')
```


## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | V_WORKFLOW_STATUS.NAME |  |

---
_MDM_BSI-MAP-m_get_wf_clone_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
