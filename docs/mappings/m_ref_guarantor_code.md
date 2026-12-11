# Mapping `m_ref_guarantor_code`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_guarantor_code |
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
| Target columns mapped | 24 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_GUARANTOR_CODE[("Read_C_BO_GUARANTOR_CODE<br/>Source")]
  nWrite_C_BO_GUARANTOR_CODE_DQ[["Write_C_BO_GUARANTOR_CODE_DQ<br/>Target"]]
  nRead_C_BO_GUARANTOR_CODE --> nWrite_C_BO_GUARANTOR_CODE_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_GUARANTOR_CODE | Source | `C_BO_GUARANTOR_CODE` @ CMX_ORS, 24 ports; filter `"C_BO_GUARANTOR_CODE"."HUB_STATE_IND" = 1` |
| Write_C_BO_GUARANTOR_CODE_DQ | Target | `C_BO_GUARANTOR_CODE_DQ` @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_GUARANTOR_CODE_DQ`

DB columns: 24, mapped: 24, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_GUARANTOR_CODE.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_GUARANTOR_CODE.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_GUARANTOR_CODE.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_GUARANTOR_CODE.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_GUARANTOR_CODE.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_GUARANTOR_CODE.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_GUARANTOR_CODE.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_GUARANTOR_CODE.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_GUARANTOR_CODE.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_GUARANTOR_CODE.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_GUARANTOR_CODE.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_GUARANTOR_CODE.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_GUARANTOR_CODE.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_GUARANTOR_CODE.CM_DIRTY_IND |  |
| ID | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.ID |  |
| CODE | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.CODE |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.DESCRIPTION |  |
| LOCAL_REFF | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.LOCAL_REFF |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.CURR_NO |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_GUARANTOR_CODE.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.AUTHORISER |  |
| DEPT_CODE | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.DEPT_CODE |  |
| SOURCE | string(255) | nvarchar2(255) | C_BO_GUARANTOR_CODE.SOURCE |  |

---
_MDM_BSI-MAP-m_ref_guarantor_code | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
