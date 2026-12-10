# Mapping `m_insert_into_table_wf_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_insert_into_table_wf_status |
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
| Run by workflow(s) | **none** |
| Transformations | 2 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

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
| Write_DUMMY_TARGET | Target | 'DUMMY_TARGET' @ Stg_Connection; load=Normal; truncate; preSQL 'INSERT INTO WF_STATUS VALUES (SYSDATE,'DWH_SURROUNDING','READY')'; postSQL 'INSERT INTO WF_STATUS VALUES (SYSDATE,'REPL_SURROUNDING','READY')' |
| Read_DUMMY_SOURCE | Source | 'DUMMY_SOURCE' @ Stg_Connection, 1 ports |

## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | DUMMY_SOURCE.ID |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-28 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_insert_into_table_wf_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
