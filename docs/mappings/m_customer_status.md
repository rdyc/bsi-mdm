# Mapping `m_customer_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_customer_status |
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
| Run by workflow(s) | wf_source_customer |
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_WORKFLOW_RUNNING_STATUS_CORE[("Read_WORKFLOW_RUNNING_STATUS_CORE<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_WORKFLOW_RUNNING_STATUS_CORE --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_WORKFLOW_RUNNING_STATUS_CORE | Source | 'WORKFLOW_RUNNING_STATUS_CORE' @ Stg_Connection, 2 ports; **SQL override** (SEMI) |
| Expression | Expression | 0 output expressions |
| Write_DUMMY_TARGET | Target | 'DUMMY_TARGET' @ Stg_Connection; load=Normal; truncate |

## Source SQL overrides

**Read_WORKFLOW_RUNNING_STATUS_CORE** (`WORKFLOW_RUNNING_STATUS_CORE` @ Stg_Connection)

```sql
SELECT WF_NAME, SUM(JUMLAH) JML FROM (
SELECT 'WF_SURROUNDING_DWH' WF_NAME, COUNT(1) JUMLAH FROM V_WORKFLOW_STATUS vws WHERE WF_NAME='wf_core_banking'
AND TRUNC(vws.WF_START_TIME)=TRUNC(SYSDATE)
UNION
SELECT 'WF_SURROUNDING_DWH' WF_NAME, COUNT(1) JUMLAH FROM WORKFLOW_RUNNING_STATUS_CORE
WHERE TRIM(STATUS_MAPPING) = 'SUCCESS'
AND WF_NAME='wf_customer'
AND MAPPING_NAME LIKE 'JOB_CORE_BANKING%'
AND TRUNC(WF_START_TIME)=TRUNC(SYSDATE)
) GROUP BY WF_NAME
```


## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | WORKFLOW_RUNNING_STATUS_CORE.WF_NAME |  |

---
_MDM_BSI-MAP-m_customer_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
