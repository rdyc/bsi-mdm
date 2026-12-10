# Mapping `m_ref_country`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ref_country |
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
| Target columns mapped | 28 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_C_BO_COUNTRY[("Read_C_BO_COUNTRY<br/>Source")]
  nWrite_C_BO_COUNTRY_DQ[["Write_C_BO_COUNTRY_DQ<br/>Target"]]
  nRead_C_BO_COUNTRY --> nWrite_C_BO_COUNTRY_DQ
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_COUNTRY | Source | 'C_BO_COUNTRY' @ CMX_ORS, 28 ports; filter '"C_BO_COUNTRY"."HUB_STATE_IND" = 1' |
| Write_C_BO_COUNTRY_DQ | Target | 'C_BO_COUNTRY_DQ' @ Stg_Connection; load=Normal; truncate |

## Target `C_BO_COUNTRY_DQ`

DB columns: 28, mapped: 28, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ROWID_OBJECT | string(14) | nvarchar2(14) | C_BO_COUNTRY.ROWID_OBJECT |  |
| CREATOR | string(50) | nvarchar2(50) | C_BO_COUNTRY.CREATOR |  |
| CREATE_DATE | date/time(29) | timestamp(29) | C_BO_COUNTRY.CREATE_DATE |  |
| UPDATED_BY | string(50) | nvarchar2(50) | C_BO_COUNTRY.UPDATED_BY |  |
| LAST_UPDATE_DATE | date/time(29) | timestamp(29) | C_BO_COUNTRY.LAST_UPDATE_DATE |  |
| CONSOLIDATION_IND | decimal(38) | number(p,s)(38) | C_BO_COUNTRY.CONSOLIDATION_IND |  |
| DELETED_IND | decimal(38) | number(p,s)(38) | C_BO_COUNTRY.DELETED_IND |  |
| DELETED_BY | string(50) | nvarchar2(50) | C_BO_COUNTRY.DELETED_BY |  |
| DELETED_DATE | date/time(29) | timestamp(29) | C_BO_COUNTRY.DELETED_DATE |  |
| LAST_ROWID_SYSTEM | string(14) | nvarchar2(14) | C_BO_COUNTRY.LAST_ROWID_SYSTEM |  |
| DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_COUNTRY.DIRTY_IND |  |
| INTERACTION_ID | decimal(38) | number(p,s)(38) | C_BO_COUNTRY.INTERACTION_ID |  |
| HUB_STATE_IND | decimal(38) | number(p,s)(38) | C_BO_COUNTRY.HUB_STATE_IND |  |
| CM_DIRTY_IND | decimal(38) | number(p,s)(38) | C_BO_COUNTRY.CM_DIRTY_IND |  |
| COUNTRY_NAME | string(255) | nvarchar2(255) | C_BO_COUNTRY.COUNTRY_NAME |  |
| SHORT_NAME | string(255) | nvarchar2(255) | C_BO_COUNTRY.SHORT_NAME |  |
| GEOGRAPHICAL_BLOCK | string(255) | nvarchar2(255) | C_BO_COUNTRY.GEOGRAPHICAL_BLOCK |  |
| LOCAL_REF | string(255) | nvarchar2(255) | C_BO_COUNTRY.LOCAL_REF |  |
| INPUTTER | string(255) | nvarchar2(255) | C_BO_COUNTRY.INPUTTER |  |
| DATE_TIME | date/time(29) | timestamp(29) | C_BO_COUNTRY.DATE_TIME |  |
| AUTHORISER | string(255) | nvarchar2(255) | C_BO_COUNTRY.AUTHORISER |  |
| CO_CODE | string(255) | nvarchar2(255) | C_BO_COUNTRY.CO_CODE |  |
| COUNTRY_CODE | string(255) | nvarchar2(255) | C_BO_COUNTRY.COUNTRY_CODE |  |
| IDD_PREFIX_PHONE | string(255) | nvarchar2(255) | C_BO_COUNTRY.IDD_PREFIX_PHONE |  |
| ALPHA_THREE_CODE | string(255) | nvarchar2(255) | C_BO_COUNTRY.ALPHA_THREE_CODE |  |
| NUMERIC_CODE | string(255) | nvarchar2(255) | C_BO_COUNTRY.NUMERIC_CODE |  |
| CURR_NO | string(255) | nvarchar2(255) | C_BO_COUNTRY.CURR_NO |  |
| DEPT_CODE | string(255) | nvarchar2(255) | C_BO_COUNTRY.DEPT_CODE |  |

---
_MDM_BSI-MAP-m_ref_country | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
