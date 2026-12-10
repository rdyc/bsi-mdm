# Mapping `m_ref_sector`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_sector |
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
| Target columns mapped | 25 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_SECTOR[("Read_C_BO_SECTOR<br/>Source")]
  nWrite_C_BO_SECTOR_DQ[["Write_C_BO_SECTOR_DQ<br/>Target"]]
  nRead_C_BO_SECTOR --> nWrite_C_BO_SECTOR_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_SECTOR | Source | 'C_BO_SECTOR' @ CMX_ORS, 25 ports; filter '"C_BO_SECTOR"."HUB_STATE_IND" = 1' |
| Write_C_BO_SECTOR_DQ | Target | 'C_BO_SECTOR_DQ' @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_SECTOR_DQ`

DB columns: 25, mapped: 25, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_SECTOR.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_SECTOR.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_SECTOR.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_SECTOR.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_SECTOR.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_SECTOR.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_SECTOR.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_SECTOR.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_SECTOR.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_SECTOR.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_SECTOR.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_SECTOR.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_SECTOR.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_SECTOR.CM_DIRTY_IND |  |
| ID | string(255) | nvarchar2(255) | C_BO_SECTOR.ID |  |
| CODE | string(255) | nvarchar2(255) | C_BO_SECTOR.CODE |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_SECTOR.DESCRIPTION |  |
| SHORT_DESCRIPTION | string(255) | nvarchar2(255) | C_BO_SECTOR.SHORT_DESCRIPTION |  |
| LOCAL_REFF | string(255) | nvarchar2(255) | C_BO_SECTOR.LOCAL_REFF |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_SECTOR.CURR_NO |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_SECTOR.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_SECTOR.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_SECTOR.AUTHORISER |  |
| DEPT_CODE | string(255) | nvarchar2(255) | C_BO_SECTOR.DEPT_CODE |  |
| SECTOR | string(255) | nvarchar2(255) | C_BO_SECTOR.SECTOR |  |

---
_MDM_BSI-MAP-m_ref_sector | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
