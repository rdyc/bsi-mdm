# Mapping `m_get_last_update_date`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_get_last_update_date |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | C Control / status |
| Run by workflow(s) | wf_core_banking, wf_source_appik, wf_source_bsi_smart, wf_source_bsi_smart_old, wf_source_byond, wf_source_exa, wf_source_fcos, wf_source_hc_asscend, wf_source_jfast, wf_source_nos_cicil_emas, wf_source_nos_gadai, wf_source_nos_medina, wf_source_nos_migol, wf_source_nos_migol_top_up, wf_source_nos_prapen, wf_source_nos_sla_realtime |
| Transformations | 4 |
| Target columns mapped | 5 |
| Max data errors | 1 |
| Parameters | p_id=1B |

## Data flow

```mermaid
flowchart LR
  nExpression1["Expression1<br/>Expression"]
  nFilter["Filter<br/>Filter"]
  nRead_TABLE_REFRESH_CONTROL[("Read_TABLE_REFRESH_CONTROL<br/>Source")]
  nWrite_DUMMY_TARGET_DATE[["Write_DUMMY_TARGET_DATE<br/>Target"]]
  nExpression1 --> nWrite_DUMMY_TARGET_DATE
  nFilter --> nExpression1
  nRead_TABLE_REFRESH_CONTROL --> nFilter
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_TABLE_REFRESH_CONTROL | Source | 'TABLE_REFRESH_CONTROL' @ Stg_Connection, 5 ports; **SQL override** (SEMI); filter '"TABLE_REFRESH_CONTROL"."ID"=$p_id' |
| Filter | Filter | 'ID=$p_id' |
| Expression1 | Expression | 0 output expressions |
| Write_DUMMY_TARGET_DATE | Target | 'DUMMY_TARGET_DATE' @ Stg_Connection; load=Normal; truncate |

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


## Target `DUMMY_TARGET_DATE`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(22) | nvarchar2(22) | TABLE_REFRESH_CONTROL.ID | FILTER ID=$p_id |
| SRC_SYSTEM | string(255) | nvarchar2(255) | TABLE_REFRESH_CONTROL.SRC_SYSTEM | FILTER ID=$p_id |
| TABLE_NAME | string(255) | nvarchar2(255) | TABLE_REFRESH_CONTROL.TABLE_NAME | FILTER ID=$p_id |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | TABLE_REFRESH_CONTROL.LAST_UPDATE_DATE | FILTER ID=$p_id |
| PROCESS_DATE | date/time(29) | timestamp(29) | TABLE_REFRESH_CONTROL.PROCESS_DATE | FILTER ID=$p_id |

---
_MDM_BSI-MAP-m_get_last_update_date | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
