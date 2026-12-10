# Mapping `m_insert_wf_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_insert_wf_status |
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
| Target columns mapped | 3 |
| Max data errors | (default) |
| Parameters | p_status=Default |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_V_WORKFLOW_STATUS[("Read_V_WORKFLOW_STATUS<br/>Source")]
  nWrite_WF_STATUS[["Write_WF_STATUS<br/>Target"]]
  nExpression --> nWrite_WF_STATUS
  nRead_V_WORKFLOW_STATUS --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_WF_STATUS | Target | 'WF_STATUS' @ Stg_Connection; load=Normal; preSQL 'DELETE FROM WF_STATUS WHERE SOURCE='DWH_SURROUNDING'' |
| Read_V_WORKFLOW_STATUS | Source | 'V_WORKFLOW_STATUS' @ Stg_Connection, 2 ports; **SQL override** (SEMI) |
| Expression | Expression | 2 output expressions |

## Source SQL overrides

**Read_V_WORKFLOW_STATUS** (`V_WORKFLOW_STATUS` @ Stg_Connection)

```sql
SELECT WF_NAME, MAX(WF_START_TIME) PROCESS_DATE FROM V_WORKFLOW_STATUS vws WHERE WF_NAME='wf_core_banking'
AND TRUNC(vws.WF_START_TIME)=TRUNC(SYSDATE)
GROUP BY WF_NAME
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | SOURCE_NAME | string(100) | ''DWH_SURROUNDING'' |
| Expression | STATUS | string(10) | '$p_status' |

## Target `WF_STATUS`

DB columns: 3, mapped: 3, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| PROCESS_DATE | date/time(29) | timestamp(26) | V_WORKFLOW_STATUS.PROCESS_DATE |  |
| SOURCE | string(255) | varchar2(255) | (constant / system value) | Expression.SOURCE_NAME = 'DWH_SURROUNDING' |
| STATUS | string(100) | varchar2(100) | (constant / system value) | Expression.STATUS = $p_status |

---
_MDM_BSI-MAP-m_insert_wf_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
