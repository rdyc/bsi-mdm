# Mapping `m_customer_bsi_smart`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_customer_bsi_smart |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S15_BSI_Smart |
| Layer | X Other |
| Run by workflow(s) | wf_source_bsi_smart |
| Transformations | 2 |
| Target columns mapped | 49 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19001028142432000 |

## Data flow

```mermaid
flowchart LR
  nRead_customer[("Read_customer<br/>Source")]
  nWrite_CUSTOMER_BSI_SMART[["Write_CUSTOMER_BSI_SMART<br/>Target"]]
  nRead_customer --> nWrite_CUSTOMER_BSI_SMART
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_customer | Source | `customer` @ BSI_SMART, 49 ports |
| Write_CUSTOMER_BSI_SMART | Target | `CUSTOMER_BSI_SMART` @ Stg_Connection; load=Normal; truncate |

## Target `CUSTOMER_BSI_SMART`

DB columns: 49, mapped: 49, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| customer_id | string(255) | nvarchar2(255) | customer.customer_id |  |
| customer_cif | string(50) | nvarchar2(50) | customer.customer_cif |  |
| customer_acc | string(50) | nvarchar2(50) | customer.customer_acc |  |
| customer_phone | string(20) | nvarchar2(20) | customer.customer_phone |  |
| customer_email | string(100) | nvarchar2(100) | customer.customer_email |  |
| customer_name | string(150) | nvarchar2(150) | customer.customer_name |  |
| customer_branch | string(25) | nvarchar2(25) | customer.customer_branch |  |
| customer_type_id | integer(10) | number(p,s)(10) | customer.customer_type_id |  |
| customer_number_id | string(255) | nvarchar2(255) | customer.customer_number_id |  |
| customer_birth_place | string(100) | nvarchar2(100) | customer.customer_birth_place |  |
| customer_birth_date | date/time(29) | timestamp(29) | customer.customer_birth_date |  |
| customer_gender | string(1) | nvarchar2(1) | customer.customer_gender |  |
| customer_address_province_id | string(100) | nvarchar2(100) | customer.customer_address_province_id |  |
| customer_address_city_id | string(100) | nvarchar2(100) | customer.customer_address_city_id |  |
| customer_address_district_id | string(100) | nvarchar2(100) | customer.customer_address_district_id |  |
| customer_address_subdistrict_id | string(100) | nvarchar2(100) | customer.customer_address_subdistrict_id |  |
| customer_address_postal_code | string(100) | nvarchar2(100) | customer.customer_address_postal_code |  |
| customer_address_detail | string(100) | nvarchar2(100) | customer.customer_address_detail |  |
| customer_domicile_province_id | string(100) | nvarchar2(100) | customer.customer_domicile_province_id |  |
| customer_domicile_city_id | string(100) | nvarchar2(100) | customer.customer_domicile_city_id |  |
| customer_domicile_district_id | string(100) | nvarchar2(100) | customer.customer_domicile_district_id |  |
| customer_domicile_subdistrict_id | string(100) | nvarchar2(100) | customer.customer_domicile_subdistrict_id |  |
| customer_domicile_postal_code | string(100) | nvarchar2(100) | customer.customer_domicile_postal_code |  |
| customer_domicile_detail | string(100) | nvarchar2(100) | customer.customer_domicile_detail |  |
| customer_mother_name | string(150) | nvarchar2(150) | customer.customer_mother_name |  |
| customer_residence_status | string(1) | nvarchar2(1) | customer.customer_residence_status |  |
| customer_marital_status | string(20) | nvarchar2(20) | customer.customer_marital_status |  |
| customer_jobcode | string(10) | nvarchar2(10) | customer.customer_jobcode |  |
| customer_education | string(10) | nvarchar2(10) | customer.customer_education |  |
| customer_religion | string(10) | nvarchar2(10) | customer.customer_religion |  |
| customer_source_of_fund | string(10) | nvarchar2(10) | customer.customer_source_of_fund |  |
| customer_range_of_fund | string(10) | nvarchar2(10) | customer.customer_range_of_fund |  |
| customer_status | integer(10) | number(p,s)(10) | customer.customer_status |  |
| customer_status_description | string(255) | nvarchar2(255) | customer.customer_status_description |  |
| is_financial | integer(10) | number(p,s)(10) | customer.is_financial |  |
| customer_register_by | string(20) | nvarchar2(20) | customer.customer_register_by |  |
| customer_register_at | date/time(29) | timestamp(29) | customer.customer_register_at |  |
| customer_approve_by | string(100) | nvarchar2(100) | customer.customer_approve_by |  |
| customer_approve_at | date/time(29) | timestamp(29) | customer.customer_approve_at |  |
| customer_reject_by | string(100) | nvarchar2(100) | customer.customer_reject_by |  |
| customer_reject_at | date/time(29) | timestamp(29) | customer.customer_reject_at |  |
| created_at | date/time(29) | timestamp(29) | customer.created_at |  |
| updated_at | date/time(29) | timestamp(29) | customer.updated_at |  |
| is_recovery | integer(10) | number(p,s)(10) | customer.is_recovery |  |
| accept_pdp | string(2) | nvarchar2(2) | customer.accept_pdp |  |
| accept_newsletter | string(2) | nvarchar2(2) | customer.accept_newsletter |  |
| accept_personalisasi | string(2) | nvarchar2(2) | customer.accept_personalisasi |  |
| accept_afiliasi | string(2) | nvarchar2(2) | customer.accept_afiliasi |  |
| accept_biometric | string(2) | nvarchar2(2) | customer.accept_biometric |  |

---
_MDM_BSI-MAP-m_customer_bsi_smart | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
