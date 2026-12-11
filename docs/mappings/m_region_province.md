# Mapping `m_region_province`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_region_province |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S15_BSI_Smart |
| Layer | X Other |
| Run by workflow(s) | wf_source_bsi_smart |
| Transformations | 2 |
| Target columns mapped | 5 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_region_province[("Read_region_province<br/>Source")]
  nWrite_REGION_PROVINCE_BSI_SMART[["Write_REGION_PROVINCE_BSI_SMART<br/>Target"]]
  nRead_region_province --> nWrite_REGION_PROVINCE_BSI_SMART
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_region_province | Source | `region_province` @ BSI_SMART, 5 ports |
| Write_REGION_PROVINCE_BSI_SMART | Target | `REGION_PROVINCE_BSI_SMART` @ Stg_Connection; load=Normal; truncate |

## Target `REGION_PROVINCE_BSI_SMART`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| id | bigint(19) | number(p,s)(19) | region_province.id |  |
| province_name | string(200) | nvarchar2(200) | region_province.province_name |  |
| syiar_province_id | string(200) | nvarchar2(200) | region_province.syiar_province_id |  |
| created_at | date/time(29) | timestamp(29) | region_province.created_at |  |
| updated_at | date/time(29) | timestamp(29) | region_province.updated_at |  |

---
_MDM_BSI-MAP-m_region_province | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
