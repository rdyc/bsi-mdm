# Mapping `m_ref_marital_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_marital_status |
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
| Target columns mapped | 32 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_MARITAL_STATUS[("Read_C_BO_MARITAL_STATUS<br/>Source")]
  nWrite_C_BO_MARITAL_STATUS_DQ[["Write_C_BO_MARITAL_STATUS_DQ<br/>Target"]]
  nRead_C_BO_MARITAL_STATUS --> nWrite_C_BO_MARITAL_STATUS_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_MARITAL_STATUS | Source | 'C_BO_MARITAL_STATUS' @ CMX_ORS, 32 ports; filter '"C_BO_MARITAL_STATUS"."HUB_STATE_IND" = 1' |
| Write_C_BO_MARITAL_STATUS_DQ | Target | 'C_BO_MARITAL_STATUS_DQ' @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_MARITAL_STATUS_DQ`

DB columns: 32, mapped: 32, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_MARITAL_STATUS.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_MARITAL_STATUS.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_MARITAL_STATUS.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_MARITAL_STATUS.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_MARITAL_STATUS.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_MARITAL_STATUS.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_MARITAL_STATUS.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_MARITAL_STATUS.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_MARITAL_STATUS.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_MARITAL_STATUS.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_MARITAL_STATUS.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_MARITAL_STATUS.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_MARITAL_STATUS.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_MARITAL_STATUS.CM_DIRTY_IND |  |
| ID | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.ID |  |
| CODE | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.CODE |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.DESCRIPTION |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.CURR_NO |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_MARITAL_STATUS.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.AUTHORISER |  |
| DEPT_CODE | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.DEPT_CODE |  |
| MODULE | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.MODULE |  |
| ISDELETED | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.ISDELETED |  |
| STATUS | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.STATUS |  |
| GROUPID | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.GROUPID |  |
| GROUP_CODE | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.GROUP_CODE |  |
| GROUP_NAME | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.GROUP_NAME |  |
| ISACTIVE | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.ISACTIVE |  |
| ISPENSIUN | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.ISPENSIUN |  |
| MARITAL_STATUS | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.MARITAL_STATUS |  |
| SOURCE | string(255) | nvarchar2(255) | C_BO_MARITAL_STATUS.SOURCE |  |

---
_MDM_BSI-MAP-m_ref_marital_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
