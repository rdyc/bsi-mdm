# Mapping `m_ref_religion`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_religion |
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
| Target columns mapped | 29 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_RELIGION[("Read_C_BO_RELIGION<br/>Source")]
  nWrite_C_BO_RELIGION_DQ[["Write_C_BO_RELIGION_DQ<br/>Target"]]
  nRead_C_BO_RELIGION --> nWrite_C_BO_RELIGION_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_RELIGION | Source | `C_BO_RELIGION` @ CMX_ORS, 29 ports; filter `"C_BO_RELIGION"."HUB_STATE_IND" = 1` |
| Write_C_BO_RELIGION_DQ | Target | `C_BO_RELIGION_DQ` @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_RELIGION_DQ`

DB columns: 29, mapped: 29, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | char(14) | C_BO_RELIGION.ROWID_OBJECT |  |
| CREATOR | string(50) | varchar2(50) | C_BO_RELIGION.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(26) | C_BO_RELIGION.CREATE_DATE |  |
| UPDATED_BY | string(50) | varchar2(50) | C_BO_RELIGION.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(26) | C_BO_RELIGION.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_RELIGION.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_RELIGION.DELETED_IND |  |
| DELETED_BY | string(50) | varchar2(50) | C_BO_RELIGION.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(26) | C_BO_RELIGION.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | char(14) | C_BO_RELIGION.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_RELIGION.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_RELIGION.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_RELIGION.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_RELIGION.CM_DIRTY_IND |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_RELIGION.DESCRIPTION |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_RELIGION.INPUTTER |  |
| DATE_TIME | date/time(29) | date(19) | C_BO_RELIGION.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_RELIGION.AUTHORISER |  |
| CO_CODE | string(255) | nvarchar2(255) | C_BO_RELIGION.CO_CODE |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_RELIGION.CURR_NO |  |
| DEPT_CODE | string(255) | nvarchar2(255) | C_BO_RELIGION.DEPT_CODE |  |
| ID | string(255) | nvarchar2(255) | C_BO_RELIGION.ID |  |
| MODULE | string(255) | nvarchar2(255) | C_BO_RELIGION.MODULE |  |
| ORDERING | string(255) | nvarchar2(255) | C_BO_RELIGION.ORDERING |  |
| ISDELETED | string(255) | nvarchar2(255) | C_BO_RELIGION.ISDELETED |  |
| STATUS | string(255) | nvarchar2(255) | C_BO_RELIGION.STATUS |  |
| PARAMETER_CODE | string(255) | nvarchar2(255) | C_BO_RELIGION.PARAMETER_CODE |  |
| RELIGION_DESCRIPTION | string(255) | nvarchar2(255) | C_BO_RELIGION.RELIGION_DESCRIPTION |  |
| SOURCE | string(255) | nvarchar2(255) | C_BO_RELIGION.SOURCE |  |

---
_MDM_BSI-MAP-m_ref_religion | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
