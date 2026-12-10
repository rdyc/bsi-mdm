# Mapping `m_ref_jobtitle`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_jobtitle |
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
| Target columns mapped | 23 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_JOBTITLE[("Read_C_BO_JOBTITLE<br/>Source")]
  nWrite_C_BO_JOBTITLE_DQ[["Write_C_BO_JOBTITLE_DQ<br/>Target"]]
  nRead_C_BO_JOBTITLE --> nWrite_C_BO_JOBTITLE_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_JOBTITLE | Source | 'C_BO_JOBTITLE' @ CMX_ORS, 23 ports; filter '"C_BO_JOBTITLE"."HUB_STATE_IND" = 1' |
| Write_C_BO_JOBTITLE_DQ | Target | 'C_BO_JOBTITLE_DQ' @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_JOBTITLE_DQ`

DB columns: 23, mapped: 23, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_JOBTITLE.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_JOBTITLE.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_JOBTITLE.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_JOBTITLE.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_JOBTITLE.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_JOBTITLE.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_JOBTITLE.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_JOBTITLE.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_JOBTITLE.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_JOBTITLE.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_JOBTITLE.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_JOBTITLE.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_JOBTITLE.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_JOBTITLE.CM_DIRTY_IND |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_JOBTITLE.DESCRIPTION |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_JOBTITLE.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_JOBTITLE.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_JOBTITLE.AUTHORISER |  |
| CO_CODE | string(255) | nvarchar2(255) | C_BO_JOBTITLE.CO_CODE |  |
| ID | string(255) | nvarchar2(255) | C_BO_JOBTITLE.ID |  |
| CURR | string(255) | nvarchar2(255) | C_BO_JOBTITLE.CURR |  |
| DEPT | string(255) | nvarchar2(255) | C_BO_JOBTITLE.DEPT |  |
| SOURCE | string(255) | nvarchar2(255) | C_BO_JOBTITLE.SOURCE |  |

---
_MDM_BSI-MAP-m_ref_jobtitle | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
