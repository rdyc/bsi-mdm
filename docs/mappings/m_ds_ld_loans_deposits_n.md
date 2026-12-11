# Mapping `m_ds_ld_loans_deposits_n`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_ld_loans_deposits_n |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (core-banking DWH clone) |
| Run by workflow(s) | wf_p_clone_ld_loans_deposits_n |
| Transformations | 2 |
| Target columns mapped | 5 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_DS_LD_LOANS_DEPOSITS_N[("Read_DS_LD_LOANS_DEPOSITS_N<br/>Source")]
  nWrite_DS_LD_LOANS_DEPOSITS_N_CLONE[["Write_DS_LD_LOANS_DEPOSITS_N_CLONE<br/>Target"]]
  nRead_DS_LD_LOANS_DEPOSITS_N --> nWrite_DS_LD_LOANS_DEPOSITS_N_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DS_LD_LOANS_DEPOSITS_N | Source | `DS_LD_LOANS_DEPOSITS_N` @ DWH, 136 ports |
| Write_DS_LD_LOANS_DEPOSITS_N_CLONE | Target | `DS_LD_LOANS_DEPOSITS_N_CLONE` @ Stg_Connection; load=Normal; truncate |

## Target `DS_LD_LOANS_DEPOSITS_N_CLONE`

DB columns: 6, mapped: 5, primary key: **none defined**

**Unmapped DB columns:** DATE_TIME

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| AMOUNT | double(15) | number(15) | DS_LD_LOANS_DEPOSITS_N.AMOUNT |  |
| VALUE_DATE | string(255) | varchar2(255) | DS_LD_LOANS_DEPOSITS_N.VALUE_DATE |  |
| AS_OF_DT | string(255) | varchar2(255) | DS_LD_LOANS_DEPOSITS_N.AS_OF_DT |  |
| RECID | string(255) | varchar2(255) | DS_LD_LOANS_DEPOSITS_N.ID |  |
| CIF | string(255) | varchar2(255) | DS_LD_LOANS_DEPOSITS_N.CUSTOMER_ID |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-24 | Low | Date written to character column without explicit TO_CHAR (format = session default) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_ds_ld_loans_deposits_n | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
