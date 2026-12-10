# Mapping `m_region_city`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_region_city |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S15_BSI_Smart |
| Layer | X Other |
| Run by workflow(s) | wf_source_bsi_smart |
| Transformations | 2 |
| Target columns mapped | 7 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_region_city[("Read_region_city<br/>Source")]
  nWrite_REGION_CITY_BSI_SMART[["Write_REGION_CITY_BSI_SMART<br/>Target"]]
  nRead_region_city --> nWrite_REGION_CITY_BSI_SMART
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_region_city | Source | 'region_city' @ BSI_SMART, 7 ports |
| Write_REGION_CITY_BSI_SMART | Target | 'REGION_CITY_BSI_SMART' @ Stg_Connection; load=Normal; truncate |

## Target `REGION_CITY_BSI_SMART`

DB columns: 7, mapped: 7, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| id | bigint(19) | number(p,s)(19) | region_city.id |  |
| city_id | string(50) | nvarchar2(50) | region_city.city_id |  |
| province_id | string(50) | nvarchar2(50) | region_city.province_id |  |
| city_name | string(200) | nvarchar2(200) | region_city.city_name |  |
| syiar_city_id | string(50) | nvarchar2(50) | region_city.syiar_city_id |  |
| created_at | date/time(29) | timestamp(29) | region_city.created_at |  |
| updated_at | date/time(29) | timestamp(29) | region_city.updated_at |  |

---
_MDM_BSI-MAP-m_region_city | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
