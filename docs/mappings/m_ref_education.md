# Mapping `m_ref_education`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_education |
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
  nRead_C_BO_EDUCATION[("Read_C_BO_EDUCATION<br/>Source")]
  nWrite_C_BO_EDUCATION_DQ[["Write_C_BO_EDUCATION_DQ<br/>Target"]]
  nRead_C_BO_EDUCATION --> nWrite_C_BO_EDUCATION_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_EDUCATION | Source | `C_BO_EDUCATION` @ CMX_ORS, 29 ports; filter `"C_BO_EDUCATION"."HUB_STATE_IND" = 1` |
| Write_C_BO_EDUCATION_DQ | Target | `C_BO_EDUCATION_DQ` @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_EDUCATION_DQ`

DB columns: 29, mapped: 29, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_EDUCATION.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_EDUCATION.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_EDUCATION.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_EDUCATION.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_EDUCATION.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_EDUCATION.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_EDUCATION.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_EDUCATION.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_EDUCATION.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_EDUCATION.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_EDUCATION.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_EDUCATION.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_EDUCATION.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_EDUCATION.CM_DIRTY_IND |  |
| ID | string(255) | nvarchar2(255) | C_BO_EDUCATION.ID |  |
| CODE | string(255) | nvarchar2(255) | C_BO_EDUCATION.CODE |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_EDUCATION.DESCRIPTION |  |
| LOCAL_REFF | string(255) | nvarchar2(255) | C_BO_EDUCATION.LOCAL_REFF |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_EDUCATION.CURR_NO |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_EDUCATION.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_EDUCATION.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_EDUCATION.AUTHORISER |  |
| MODULE | string(255) | nvarchar2(255) | C_BO_EDUCATION.MODULE |  |
| ISDELETED | string(255) | nvarchar2(255) | C_BO_EDUCATION.ISDELETED |  |
| STATUS | string(255) | nvarchar2(255) | C_BO_EDUCATION.STATUS |  |
| GROUPID | string(255) | nvarchar2(255) | C_BO_EDUCATION.GROUPID |  |
| GROUP_NAME | string(255) | nvarchar2(255) | C_BO_EDUCATION.GROUP_NAME |  |
| ISPENSIUN | string(255) | nvarchar2(255) | C_BO_EDUCATION.ISPENSIUN |  |
| SOURCE | string(255) | nvarchar2(255) | C_BO_EDUCATION.SOURCE |  |

---
_MDM_BSI-MAP-m_ref_education | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
