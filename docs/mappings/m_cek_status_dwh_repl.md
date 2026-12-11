# Mapping `m_cek_status_dwh_repl`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_cek_status_dwh_repl |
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
| Run by workflow(s) | wf_main_pll |
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_WF_STATUS[("Read_WF_STATUS<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_WF_STATUS --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_WF_STATUS | Source | `WF_STATUS` @ Stg_Connection, 1 ports; **SQL override** (SEMI) |
| Write_DUMMY_TARGET | Target | `DUMMY_TARGET` @ Stg_Connection; load=Normal |
| Expression | Expression | 0 output expressions |

## Source SQL overrides

**Read_WF_STATUS** (`WF_STATUS` @ Stg_Connection)

```sql
SELECT COUNT(1) JUMLAH FROM V_WF_STATUS
WHERE status='READY'
AND TRUNC(PROCESS_DATE)=TRUNC(SYSDATE)
```


## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field2

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field1 | double(15) | number(15) | WF_STATUS.JUMLAH |  |

---
_MDM_BSI-MAP-m_cek_status_dwh_repl | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
