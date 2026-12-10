# Mapping `m_count_dwh_clone`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_count_dwh_clone |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | - |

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
| Read_CLONE_DWH_STATUS | Source | 'CLONE_DWH_STATUS' @ Stg_Connection, 2 ports; **SQL override** (SEMI) |
| Expression | Expression | 0 output expressions |
| Write_DUMMY_TARGET | Target | 'DUMMY_TARGET' @ Stg_Connection; load=Normal; truncate |

## Source SQL overrides

**Read_CLONE_DWH_STATUS** (`CLONE_DWH_STATUS` @ Stg_Connection)

```sql
SELECT STATUS, COUNT(1) CNT FROM CLONE_DWH_STATUS WHERE STATUS = '2' GROUP BY STATUS
```


## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | CLONE_DWH_STATUS.STATUS |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-28 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_count_dwh_clone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
