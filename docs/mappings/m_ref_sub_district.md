# Mapping `m_ref_sub_district`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_sub_district |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | Data_Reference |
| Layer | L0 Reference copy (CMX_ORS -> *_DQ) |
| Run by workflow(s) | wf_ref_mdm_dq |
| Transformations | 2 |
| Target columns mapped | 20 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_SUB_DISTRICT[("Read_C_BO_SUB_DISTRICT<br/>Source")]
  nWrite_C_BO_SUB_DISTRICT_DQ[["Write_C_BO_SUB_DISTRICT_DQ<br/>Target"]]
  nRead_C_BO_SUB_DISTRICT --> nWrite_C_BO_SUB_DISTRICT_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_SUB_DISTRICT | Source | `C_BO_SUB_DISTRICT` @ CMX_ORS, 20 ports; filter `"C_BO_SUB_DISTRICT"."HUB_STATE_IND" = 1` |
| Write_C_BO_SUB_DISTRICT_DQ | Target | `C_BO_SUB_DISTRICT_DQ` @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_SUB_DISTRICT_DQ`

DB columns: 20, mapped: 20, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_SUB_DISTRICT.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_SUB_DISTRICT.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_SUB_DISTRICT.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_SUB_DISTRICT.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_SUB_DISTRICT.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_SUB_DISTRICT.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_SUB_DISTRICT.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_SUB_DISTRICT.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_SUB_DISTRICT.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_SUB_DISTRICT.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_SUB_DISTRICT.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_SUB_DISTRICT.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_SUB_DISTRICT.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_SUB_DISTRICT.CM_DIRTY_IND |  |
| ROW_ID | string(255) | nvarchar2(255) | C_BO_SUB_DISTRICT.ROW_ID |  |
| SUBDISTRICT_ID | string(255) | nvarchar2(255) | C_BO_SUB_DISTRICT.SUBDISTRICT_ID |  |
| DISTRICT_ID | string(255) | nvarchar2(255) | C_BO_SUB_DISTRICT.DISTRICT_ID |  |
| CITY_ID | string(255) | nvarchar2(255) | C_BO_SUB_DISTRICT.CITY_ID |  |
| PROVINCE_ID | string(255) | nvarchar2(255) | C_BO_SUB_DISTRICT.PROVINCE_ID |  |
| SUBDISTRICT_NAME | string(255) | nvarchar2(255) | C_BO_SUB_DISTRICT.SUBDISTRICT_NAME |  |

---
_MDM_BSI-MAP-m_ref_sub_district | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
