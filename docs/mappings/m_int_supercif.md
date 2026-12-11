# Mapping `m_int_supercif`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_int_supercif |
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
| Run by workflow(s) | wf_core_banking |
| Transformations | 3 |
| Target columns mapped | 2 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nFilter["Filter<br/>Filter"]
  nRead_DS_CIF_DUP1[("Read_DS_CIF_DUP1<br/>Source")]
  nWrite_REPL_SUPERCIF_SINGLE[["Write_REPL_SUPERCIF_SINGLE<br/>Target"]]
  nFilter --> nWrite_REPL_SUPERCIF_SINGLE
  nRead_DS_CIF_DUP1 --> nFilter
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Filter | Filter | `SUPERCIF = CIF` |
| Write_REPL_SUPERCIF_SINGLE | Target | `REPL_SUPERCIF_SINGLE` @ Stg_Connection; load=Normal; truncate; postSQL `CALL SP_REPL_SUPERCIF();` |
| Read_DS_CIF_DUP1 | Source | `DS_CIF_DUP1` @ Stg_Connection, 4 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_DS_CIF_DUP1** (`DS_CIF_DUP1` @ Stg_Connection)

```sql
SELECT 
 AS_OF_DT,
 RECID,
 CIF_ANAK,
 CO_CODE
FROM (
 SELECT 
 AS_OF_DT,
 RECID,
 CIF_ANAK,
 CO_CODE,
 COUNT(RECID) OVER (PARTITION BY RECID) AS CIF_BAPAK
 FROM DS_CIF_DUP_CLONE
)
WHERE CIF_BAPAK > 1
```


## Target `REPL_SUPERCIF_SINGLE`

DB columns: 2, mapped: 2, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| SUPERCIF | string(40) | nvarchar2(40) | DS_CIF_DUP1.RECID | FILTER SUPERCIF = CIF |
| CIF | string(255) | nvarchar2(255) | DS_CIF_DUP1.CIF_ANAK | FILTER SUPERCIF = CIF |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-12 | Medium | Source precision larger than target column precision (possible truncation) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_int_supercif | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
