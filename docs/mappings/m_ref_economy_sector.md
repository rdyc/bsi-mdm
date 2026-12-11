# Mapping `m_ref_economy_sector`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_economy_sector |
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
| Target columns mapped | 28 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_ECONOMY_SECTOR[("Read_C_BO_ECONOMY_SECTOR<br/>Source")]
  nWrite_C_BO_ECONOMY_SECTOR_DQ[["Write_C_BO_ECONOMY_SECTOR_DQ<br/>Target"]]
  nRead_C_BO_ECONOMY_SECTOR --> nWrite_C_BO_ECONOMY_SECTOR_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_ECONOMY_SECTOR | Source | `C_BO_ECONOMY_SECTOR` @ CMX_ORS, 28 ports; filter `"C_BO_ECONOMY_SECTOR"."HUB_STATE_IND" = 1` |
| Write_C_BO_ECONOMY_SECTOR_DQ | Target | `C_BO_ECONOMY_SECTOR_DQ` @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_ECONOMY_SECTOR_DQ`

DB columns: 28, mapped: 28, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_ECONOMY_SECTOR.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_ECONOMY_SECTOR.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_ECONOMY_SECTOR.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_ECONOMY_SECTOR.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_ECONOMY_SECTOR.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_ECONOMY_SECTOR.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_ECONOMY_SECTOR.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_ECONOMY_SECTOR.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_ECONOMY_SECTOR.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_ECONOMY_SECTOR.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_ECONOMY_SECTOR.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_ECONOMY_SECTOR.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_ECONOMY_SECTOR.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_ECONOMY_SECTOR.CM_DIRTY_IND |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.DESCRIPTION |  |
| LOCAL_REF | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.LOCAL_REF |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_ECONOMY_SECTOR.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.AUTHORISER |  |
| CO_CODE | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.CO_CODE |  |
| LBU_CODE | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.LBU_CODE |  |
| INTERN_ECOSEC | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.INTERN_ECOSEC |  |
| GROUP_CODE | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.GROUP_CODE |  |
| RISK_LEVEL | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.RISK_LEVEL |  |
| SID_CODE | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.SID_CODE |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_ECONOMY_SECTOR.CURR_NO |  |
| DEPT_CODE | string(50) | nvarchar2(50) | C_BO_ECONOMY_SECTOR.DEPT_CODE |  |
| ID | string(50) | nvarchar2(50) | C_BO_ECONOMY_SECTOR.ID |  |

---
_MDM_BSI-MAP-m_ref_economy_sector | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
