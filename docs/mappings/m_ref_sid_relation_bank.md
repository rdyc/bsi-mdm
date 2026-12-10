# Mapping `m_ref_sid_relation_bank`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_sid_relation_bank |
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
| Target columns mapped | 16 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_SID_RELATION_BANK[("Read_C_BO_SID_RELATION_BANK<br/>Source")]
  nWrite_C_BO_SID_RELATION_BANK_DQ[["Write_C_BO_SID_RELATION_BANK_DQ<br/>Target"]]
  nRead_C_BO_SID_RELATION_BANK --> nWrite_C_BO_SID_RELATION_BANK_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_SID_RELATION_BANK | Source | 'C_BO_SID_RELATION_BANK' @ CMX_ORS, 16 ports |
| Write_C_BO_SID_RELATION_BANK_DQ | Target | 'C_BO_SID_RELATION_BANK_DQ' @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_SID_RELATION_BANK_DQ`

DB columns: 16, mapped: 16, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_SID_RELATION_BANK.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_SID_RELATION_BANK.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_SID_RELATION_BANK.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_SID_RELATION_BANK.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_SID_RELATION_BANK.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_SID_RELATION_BANK.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_SID_RELATION_BANK.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_SID_RELATION_BANK.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_SID_RELATION_BANK.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_SID_RELATION_BANK.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_SID_RELATION_BANK.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_SID_RELATION_BANK.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_SID_RELATION_BANK.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_SID_RELATION_BANK.CM_DIRTY_IND |  |
| ID | string(255) | nvarchar2(255) | C_BO_SID_RELATION_BANK.ID |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_SID_RELATION_BANK.DESCRIPTION |  |

---
_MDM_BSI-MAP-m_ref_sid_relation_bank | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
