# Mapping `m_job_log_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_job_log_status |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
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
| Parameters | p_job_nm=DS_CIF_DUP_SINGLE |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_JOB_LOG1[("Read_JOB_LOG1<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_JOB_LOG1 --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_DUMMY_TARGET | Target | `DUMMY_TARGET` @ Stg_Connection; load=Normal |
| Read_JOB_LOG1 | Source | `JOB_LOG` @ DWH, 7 ports; **SQL override** (SEMI); filter `--TRUNC("EDW"."JOB_LOG"."START_TIME")=TRUNC(SYSDATE)-365 AND "EDW"."JOB_LOG"."JOB_NM" IN ('$p_job_nm') "EDW"."JOB_LOG"."...` |
| Expression | Expression | 1 output expressions |

## Source SQL overrides

**Read_JOB_LOG1** (`JOB_LOG` @ DWH)

```sql
SELECT START_TIME, JOB_TYPE, JOB_NM, JOB_STATUS, JOB_STATUS_DTL, STOP_TIME, ELAPSED_TIME FROM EDW.JOB_LOG 
WHERE ( 
 (
 JOB_NM = 'DS_CIF_DUP_SINGLE'
 AND TRUNC(START_TIME) = TRUNC(SYSDATE - 1)
 )
 OR
 (
 JOB_NM <> 'DS_CIF_DUP_SINGLE'
 AND TRUNC(START_TIME) = TRUNC(SYSDATE)
 )
 )
AND JOB_NM IN ('$p_job_nm')
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | Field | integer(10) | `IIF(JOB_STATUS='DONE',1,0)` |

## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | JOB_LOG.JOB_NM |  |

---
_MDM_BSI-MAP-m_job_log_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
