# Mapping `m_int_core_banking_sp`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_core_banking_sp |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | wf_customer |
| Transformations | 2 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | P_BATCH=None, P_UPDATED_AT=05/25/2026 14:18:13 |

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
| Read_DUMMY_SOURCE | Source | `DUMMY_SOURCE` @ Stg_Connection, 1 ports |
| Write_DUMMY_TARGET | Target | `DUMMY_TARGET` @ Stg_Connection; load=Normal; truncate; preSQL `CALL SP_MAIN_JOB_CORE_BANKING()` |

## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | DUMMY_SOURCE.ID |  |

---
_MDM_BSI-MAP-m_int_core_banking_sp | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
