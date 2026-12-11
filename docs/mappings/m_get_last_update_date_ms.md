# Mapping `m_get_last_update_date_ms`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_get_last_update_date_ms |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | C Control / status |
| Run by workflow(s) | wf_source_wise |
| Transformations | 4 |
| Target columns mapped | 1 |
| Max data errors | 1 |
| Parameters | p_id=13 |

## Data flow

```mermaid
flowchart LR
  nExpression1["Expression1<br/>Expression"]
  nFilter["Filter<br/>Filter"]
  nRead_TABLE_REFRESH_CONTROL[("Read_TABLE_REFRESH_CONTROL<br/>Source")]
  nWrite_LAST_UPDATE_WISE[["Write_LAST_UPDATE_WISE<br/>Target"]]
  nExpression1 --> nWrite_LAST_UPDATE_WISE
  nFilter --> nExpression1
  nRead_TABLE_REFRESH_CONTROL --> nFilter
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_TABLE_REFRESH_CONTROL | Source | `TABLE_REFRESH_CONTROL` @ Stg_Connection, 5 ports; **SQL override** (SEMI); filter `"TABLE_REFRESH_CONTROL"."ID"=$p_id` |
| Filter | Filter | `ID=$p_id` |
| Expression1 | Expression | 1 output expressions |
| Write_LAST_UPDATE_WISE | Target | `LAST_UPDATE_WISE` @ FLAT_FILE; load=None |

## Source SQL overrides

**Read_TABLE_REFRESH_CONTROL** (`TABLE_REFRESH_CONTROL` @ Stg_Connection)

```sql
SELECT 
 "TABLE_REFRESH_CONTROL"."ID",
 "TABLE_REFRESH_CONTROL"."SRC_SYSTEM",
 "TABLE_REFRESH_CONTROL"."TABLE_NAME",
 "TABLE_REFRESH_CONTROL"."LAST_UPDATE_DATE",
 "TABLE_REFRESH_CONTROL"."PROCESS_DATE" 
FROM "TABLE_REFRESH_CONTROL"
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression1 | O_LAST_UPDATE_DATE_INT | string(19) | `TO_CHAR(LAST_UPDATE_DATE,'YYYYMMDDHH24MISSMS')` |

## Target `LAST_UPDATE_WISE`

DB columns: 0, mapped: 1, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
|  | None(None) | None(None) | TABLE_REFRESH_CONTROL.LAST_UPDATE_DATE | Expression1.O_LAST_UPDATE_DATE_INT = TO_CHAR(LAST_UPDATE_DATE,'YYYYMMDDHH24MISSMS'); FILTER ID=$p_id |

---
_MDM_BSI-MAP-m_get_last_update_date_ms | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
