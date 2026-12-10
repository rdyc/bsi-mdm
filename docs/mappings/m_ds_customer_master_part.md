# Mapping `m_ds_customer_master_part`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_customer_master_part |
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
| Run by workflow(s) | wf_p_clone_customer |
| Transformations | 3 |
| Target columns mapped | 68 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_DS_CUSTOMER_MASTER[("Read_DS_CUSTOMER_MASTER<br/>Source")]
  nWrite_DS_CUST_MSTR_CLONE_PARTITION[["Write_DS_CUST_MSTR_CLONE_PARTITION<br/>Target"]]
  nExpression --> nWrite_DS_CUST_MSTR_CLONE_PARTITION
  nRead_DS_CUSTOMER_MASTER --> nExpression
  nRead_DS_CUSTOMER_MASTER --> nWrite_DS_CUST_MSTR_CLONE_PARTITION
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Write_DS_CUST_MSTR_CLONE_PARTITION | Target | 'DS_CUST_MSTR_CLONE_PARTITION' @ Stg_Connection; load=Normal; truncate |
| Expression | Expression | 1 output expressions |
| Read_DS_CUSTOMER_MASTER | Source | 'DS_CUSTOMER_MASTER' @ DWH, 133 ports |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | BATCH_NO | integer(10) | 'ABS(MOD(CRC32(CUSTOMER_CODE),40))' |

## Target `DS_CUST_MSTR_CLONE_PARTITION`

DB columns: 68, mapped: 68, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| BATCH_NO | double(15) | number(15) | DS_CUSTOMER_MASTER.CUSTOMER_CODE | Expression.BATCH_NO = ABS(MOD(CRC32(CUSTOMER_CODE),40)) |
| AS_OF_DT | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.AS_OF_DT |  |
| CUSTOMER_CODE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.CUSTOMER_CODE |  |
| SHORT_NAME | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.SHORT_NAME |  |
| NAME_1 | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.NAME_1 |  |
| NAME_2 | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.NAME_2 |  |
| STREET | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.STREET |  |
| TOWN_COUNTRY | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.TOWN_COUNTRY |  |
| POST_CODE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.POST_CODE |  |
| COUNTRY | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.COUNTRY |  |
| SECTOR | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.SECTOR |  |
| ACCOUNT_OFFICER | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.ACCOUNT_OFFICER |  |
| NATIONALITY | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.NATIONALITY |  |
| RESIDENCE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.RESIDENCE |  |
| LEGAL_ID | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.LEGAL_ID |  |
| LEGAL_ISS_DATE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.LEGAL_ISS_DATE |  |
| LEGAL_EXP_DATE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.LEGAL_EXP_DATE |  |
| OFF_PHONE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.OFF_PHONE |  |
| COMPANY_BOOK | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.COMPANY_BOOK |  |
| GENDER | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.GENDER |  |
| DATE_OF_BIRTH | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.DATE_OF_BIRTH |  |
| MARITAL_STATUS | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.MARITAL_STATUS |  |
| PHONE_1 | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.PHONE_1 |  |
| SMS_1 | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.SMS_1 |  |
| EMAIL_1 | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.EMAIL_1 |  |
| EMPLOYMENT_STATUS | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.EMPLOYMENT_STATUS |  |
| OCCUPATION | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.OCCUPATION |  |
| JOB_TITLE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.JOB_TITLE |  |
| EMPLOYERS_NAME | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.EMPLOYERS_NAME |  |
| EMPLOYERS_ADD | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.EMPLOYERS_ADD |  |
| EMPLOYERS_BUSS | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.EMPLOYERS_BUSS |  |
| CUSTOMER_SINCE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.CUSTOMER_SINCE |  |
| TAX_ID | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.TAX_ID |  |
| DATE_TIME | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.DATE_TIME |  |
| PLACE_BIRTH | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.PLACE_BIRTH |  |
| RESIDE_Y_N | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.RESIDE_Y_N |  |
| RT_RW | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.RT_RW |  |
| PROVINCE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.PROVINCE |  |
| DISTRICT_CODE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.DISTRICT_CODE |  |
| ADDR_STREET | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.ADDR_STREET |  |
| ADDR_COUNTRY | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.ADDR_COUNTRY |  |
| ADDR_DISTRICT | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.ADDR_DISTRICT |  |
| EDUCATION | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.EDUCATION |  |
| RELIGION | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.RELIGION |  |
| MOTH_MAIDEN | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.MOTH_MAIDEN |  |
| FUND_SOURCE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.FUND_SOURCE |  |
| FUND_SOURCE_AMT | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.FUND_SOURCE_AMT |  |
| CUST_TYPE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.CUST_TYPE |  |
| TAXABLE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.TAXABLE |  |
| BUSINESS_TYPE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.BUSINESS_TYPE |  |
| LEGAL_TYPE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.LEGAL_TYPE |  |
| LEGAL_ID_NO | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.LEGAL_ID_NO |  |
| EXPIRY_DTE_ID | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.EXPIRY_DTE_ID |  |
| GUARANTOR_CODE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.GUARANTOR_CODE |  |
| SID_RELATI_BANK | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.SID_RELATI_BANK |  |
| FIRST_REG_NO | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.FIRST_REG_NO |  |
| FIRST_REG_DATE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.FIRST_REG_DATE |  |
| LBU_CUST_TYPE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.LBU_CUST_TYPE |  |
| SID_ECO_SECTOR | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.SID_ECO_SECTOR |  |
| ALT_CUST_ID | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.ALT_CUST_ID |  |
| PRIORITY_FLAG | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.PRIORITY_FLAG |  |
| RISK_LEVEL_ID | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.RISK_LEVEL_ID |  |
| ADDR_PHONE_NO | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.ADDR_PHONE_NO |  |
| CUST_APPROVE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.CUST_APPROVE |  |
| CHILD_LEGAL_TYP | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.CHILD_LEGAL_TYP |  |
| TOL_DEPENDENTS | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.TOL_DEPENDENTS |  |
| ESTABLISH_PLACE | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.ESTABLISH_PLACE |  |
| MAIN_CUS | string(255) | varchar2(255) | DS_CUSTOMER_MASTER.MAIN_CUS |  |

---
_MDM_BSI-MAP-m_ds_customer_master_part | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
