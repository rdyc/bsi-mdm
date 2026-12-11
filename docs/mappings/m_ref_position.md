# Mapping `m_ref_position`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_position |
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
| Target columns mapped | 26 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_POSITION[("Read_C_BO_POSITION<br/>Source")]
  nWrite_C_BO_POSITION_DQ[["Write_C_BO_POSITION_DQ<br/>Target"]]
  nRead_C_BO_POSITION --> nWrite_C_BO_POSITION_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_POSITION | Source | `C_BO_POSITION` @ CMX_ORS, 26 ports; filter `"C_BO_POSITION"."HUB_STATE_IND" = 1` |
| Write_C_BO_POSITION_DQ | Target | `C_BO_POSITION_DQ` @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_POSITION_DQ`

DB columns: 26, mapped: 26, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_POSITION.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_POSITION.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_POSITION.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_POSITION.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_POSITION.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_POSITION.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_POSITION.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_POSITION.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_POSITION.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_POSITION.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_POSITION.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_POSITION.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_POSITION.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_POSITION.CM_DIRTY_IND |  |
| ID | string(255) | nvarchar2(255) | C_BO_POSITION.ID |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_POSITION.DESCRIPTION |  |
| MODULE | string(255) | nvarchar2(255) | C_BO_POSITION.MODULE |  |
| NAME | string(255) | nvarchar2(255) | C_BO_POSITION.NAME |  |
| ORDERING | string(255) | nvarchar2(255) | C_BO_POSITION.ORDERING |  |
| LABEL1 | string(255) | nvarchar2(255) | C_BO_POSITION.LABEL1 |  |
| LABEL2 | string(255) | nvarchar2(255) | C_BO_POSITION.LABEL2 |  |
| IMAGE_URL | string(255) | nvarchar2(255) | C_BO_POSITION.IMAGE_URL |  |
| ADDITIONAL_DATA | string(255) | nvarchar2(255) | C_BO_POSITION.ADDITIONAL_DATA |  |
| ISDELETED | string(1) | nvarchar2(1) | C_BO_POSITION.ISDELETED |  |
| STATUS | string(255) | nvarchar2(255) | C_BO_POSITION.STATUS |  |
| VALUE | string(255) | nvarchar2(255) | C_BO_POSITION.VALUE |  |

---
_MDM_BSI-MAP-m_ref_position | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
