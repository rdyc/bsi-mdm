# Mapping `m_ds_customer_ben_owner`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_customer_ben_owner |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (core-banking DWH clone) |
| Run by workflow(s) | wf_p_clone_customer_ben_owner |
| Transformations | 2 |
| Target columns mapped | 17 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_CUSTOMER_BEN_OWNER[("Read_CUSTOMER_BEN_OWNER<br/>Source")]
  nWrite_DS_CUSTOMER_BEN_OWNER_CLONE[["Write_DS_CUSTOMER_BEN_OWNER_CLONE<br/>Target"]]
  nRead_CUSTOMER_BEN_OWNER --> nWrite_DS_CUSTOMER_BEN_OWNER_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_CUSTOMER_BEN_OWNER | Source | 'CUSTOMER_BEN_OWNER' @ DWH, 18 ports |
| Write_DS_CUSTOMER_BEN_OWNER_CLONE | Target | 'DS_CUSTOMER_BEN_OWNER_CLONE' @ Stg_Connection; load=Normal; truncate |

## Target `DS_CUSTOMER_BEN_OWNER_CLONE`

DB columns: 17, mapped: 17, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| FUND_PROV_NAME | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_PROV_NAME |  |
| FUND_PROV_JOB | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_PROV_JOB |  |
| FUND_PROV_ADDR | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_PROV_ADDR |  |
| FUND_PROV_PHONE | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_PROV_PHONE |  |
| FUND_STREET | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_STREET |  |
| FUND_LEGAL_TYPE | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_LEGAL_TYPE |  |
| FUN_LEGAL_ID_NO | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUN_LEGAL_ID_NO |  |
| FUND_PLACE_BIRT | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_PLACE_BIRT |  |
| FUN_DATE_BIRTH | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUN_DATE_BIRTH |  |
| FUN_NATIONALITY | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUN_NATIONALITY |  |
| FUND_BO_SRC | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_BO_SRC |  |
| FUND_MARIT_STAT | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_MARIT_STAT |  |
| FUND_PROV_GENDER | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_PROV_GENDER |  |
| FUND_PROV_SMS_1 | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUND_PROV_SMS_1 |  |
| CIF | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.CIF_NO |  |
| AS_OF_DT | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.AS_OF_DT |  |
| FUN_PROV_REL_CU | string(255) | varchar2(255) | CUSTOMER_BEN_OWNER.FUN_PROV_REL_CU |  |

---
_MDM_BSI-MAP-m_ds_customer_ben_owner | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
