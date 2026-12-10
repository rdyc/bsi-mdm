# Mapping `m_ds_customer_partner`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_customer_partner |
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
| Run by workflow(s) | wf_p_clone_customer_partner |
| Transformations | 2 |
| Target columns mapped | 5 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_CUSTOMER_PARTNER[("Read_CUSTOMER_PARTNER<br/>Source")]
  nWrite_DS_CUSTOMER_PARTNER_CLONE[["Write_DS_CUSTOMER_PARTNER_CLONE<br/>Target"]]
  nRead_CUSTOMER_PARTNER --> nWrite_DS_CUSTOMER_PARTNER_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_CUSTOMER_PARTNER | Source | 'CUSTOMER_PARTNER' @ DWH, 6 ports |
| Write_DS_CUSTOMER_PARTNER_CLONE | Target | 'DS_CUSTOMER_PARTNER_CLONE' @ Stg_Connection; load=Normal; truncate |

## Target `DS_CUSTOMER_PARTNER_CLONE`

DB columns: 5, mapped: 5, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| PARTNER_NAME | string(255) | varchar2(255) | CUSTOMER_PARTNER.PARTNER_NAME |  |
| PARTNER_NIK | string(255) | varchar2(255) | CUSTOMER_PARTNER.PARTNER_NIK |  |
| PARTNER_DOB | string(255) | varchar2(255) | CUSTOMER_PARTNER.PARTNER_DOB |  |
| CIF | string(255) | varchar2(255) | CUSTOMER_PARTNER.CIF_NO |  |
| AS_OF_DT | date/time(29) | timestamp(26) | CUSTOMER_PARTNER.AS_OF_DT |  |

---
_MDM_BSI-MAP-m_ds_customer_partner | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
