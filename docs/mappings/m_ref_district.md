# Mapping `m_ref_district`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_district |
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
| Target columns mapped | 27 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_DISTRICT[("Read_C_BO_DISTRICT<br/>Source")]
  nWrite_C_BO_DISTRICT_DQ[["Write_C_BO_DISTRICT_DQ<br/>Target"]]
  nRead_C_BO_DISTRICT --> nWrite_C_BO_DISTRICT_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_DISTRICT | Source | `C_BO_DISTRICT` @ CMX_ORS, 27 ports; filter `"C_BO_DISTRICT"."HUB_STATE_IND" = 1` |
| Write_C_BO_DISTRICT_DQ | Target | `C_BO_DISTRICT_DQ` @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_DISTRICT_DQ`

DB columns: 27, mapped: 27, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_DISTRICT.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_DISTRICT.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_DISTRICT.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_DISTRICT.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_DISTRICT.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_DISTRICT.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_DISTRICT.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_DISTRICT.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_DISTRICT.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_DISTRICT.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_DISTRICT.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_DISTRICT.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_DISTRICT.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_DISTRICT.CM_DIRTY_IND |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_DISTRICT.DESCRIPTION |  |
| PROVINCE_NAME | string(255) | nvarchar2(255) | C_BO_DISTRICT.PROVINCE_NAME |  |
| POSTAL_CODE_PREFIX | string(255) | nvarchar2(255) | C_BO_DISTRICT.POSTAL_CODE_PREFIX |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_DISTRICT.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_DISTRICT.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_DISTRICT.AUTHORISER |  |
| CO_CODE | string(255) | nvarchar2(255) | C_BO_DISTRICT.CO_CODE |  |
| LBU_CODE | string(255) | nvarchar2(255) | C_BO_DISTRICT.LBU_CODE |  |
| PROVINCE_CODE | string(255) | nvarchar2(255) | C_BO_DISTRICT.PROVINCE_CODE |  |
| LOCAL_REF | string(255) | nvarchar2(255) | C_BO_DISTRICT.LOCAL_REF |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_DISTRICT.CURR_NO |  |
| DEPT_CODE | string(255) | nvarchar2(255) | C_BO_DISTRICT.DEPT_CODE |  |
| ID | string(255) | nvarchar2(255) | C_BO_DISTRICT.ID |  |

---
_MDM_BSI-MAP-m_ref_district | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
