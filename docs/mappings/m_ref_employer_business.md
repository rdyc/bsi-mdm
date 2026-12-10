# Mapping `m_ref_employer_business`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_employer_business |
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
  nRead_C_BO_EMPLOYER_BUSINESS[("Read_C_BO_EMPLOYER_BUSINESS<br/>Source")]
  nWrite_C_BO_EMPLOYER_BUSINESS_DQ[["Write_C_BO_EMPLOYER_BUSINESS_DQ<br/>Target"]]
  nRead_C_BO_EMPLOYER_BUSINESS --> nWrite_C_BO_EMPLOYER_BUSINESS_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_EMPLOYER_BUSINESS | Source | 'C_BO_EMPLOYER_BUSINESS' @ CMX_ORS, 16 ports; filter '"C_BO_EMPLOYER_BUSINESS"."HUB_STATE_IND" = 1' |
| Write_C_BO_EMPLOYER_BUSINESS_DQ | Target | 'C_BO_EMPLOYER_BUSINESS_DQ' @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_EMPLOYER_BUSINESS_DQ`

DB columns: 16, mapped: 16, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_EMPLOYER_BUSINESS.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_EMPLOYER_BUSINESS.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_EMPLOYER_BUSINESS.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_EMPLOYER_BUSINESS.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_EMPLOYER_BUSINESS.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_EMPLOYER_BUSINESS.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_EMPLOYER_BUSINESS.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_EMPLOYER_BUSINESS.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_EMPLOYER_BUSINESS.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_EMPLOYER_BUSINESS.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_EMPLOYER_BUSINESS.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_EMPLOYER_BUSINESS.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_EMPLOYER_BUSINESS.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_EMPLOYER_BUSINESS.CM_DIRTY_IND |  |
| ID | string(255) | nvarchar2(255) | C_BO_EMPLOYER_BUSINESS.ID |  |
| DESCRIPTION | string(255) | nvarchar2(255) | C_BO_EMPLOYER_BUSINESS.DESCRIPTION |  |

---
_MDM_BSI-MAP-m_ref_employer_business | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
