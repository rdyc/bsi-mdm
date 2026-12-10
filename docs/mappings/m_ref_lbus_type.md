# Mapping `m_ref_lbus_type`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_lbus_type |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | Data_Reference |
| Layer | L0 Reference copy (CMX_ORS -> *_DQ) |
| Run by workflow(s) | wf_ref_mdm_dq |
| Transformations | 2 |
| Target columns mapped | 24 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_LBUS_TYPE[("Read_C_BO_LBUS_TYPE<br/>Source")]
  nWrite_C_BO_LBUS_TYPE_DQ[["Write_C_BO_LBUS_TYPE_DQ<br/>Target"]]
  nRead_C_BO_LBUS_TYPE --> nWrite_C_BO_LBUS_TYPE_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_LBUS_TYPE | Source | 'C_BO_LBUS_TYPE' @ CMX_ORS, 24 ports; filter '"C_BO_LBUS_TYPE"."HUB_STATE_IND" = 1' |
| Write_C_BO_LBUS_TYPE_DQ | Target | 'C_BO_LBUS_TYPE_DQ' @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_LBUS_TYPE_DQ`

DB columns: 24, mapped: 24, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_LBUS_TYPE.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_LBUS_TYPE.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_LBUS_TYPE.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_LBUS_TYPE.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_LBUS_TYPE.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_LBUS_TYPE.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_LBUS_TYPE.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_LBUS_TYPE.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_LBUS_TYPE.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_LBUS_TYPE.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_LBUS_TYPE.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_LBUS_TYPE.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_LBUS_TYPE.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_LBUS_TYPE.CM_DIRTY_IND |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.DESCRIPTION |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_LBUS_TYPE.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.AUTHORISER |  |
| CO_CODE | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.CO_CODE |  |
| GROUP_CODE | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.GROUP_CODE |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.CURR_NO |  |
| DEPT_CODE | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.DEPT_CODE |  |
| ID | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.ID |  |
| SOURCE | string(255) | nvarchar2(255) | C_BO_LBUS_TYPE.SOURCE |  |

---
_MDM_BSI-MAP-m_ref_lbus_type | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
