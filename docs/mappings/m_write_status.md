# Mapping `m_write_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_write_status |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | C Control / status |
| Run by workflow(s) | wf_core_banking, wf_cust_all_to_ldg, wf_data_cleansing, wf_ldg_pt_dq_mdm, wf_main, wf_main_pll, wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n, wf_ref_mdm_dq, wf_source_appik, wf_source_bsi_smart, wf_source_bsi_smart_old, wf_source_byond, wf_source_customer, wf_source_exa, wf_source_fcos, wf_source_hc_asscend, wf_source_jfast, wf_source_nos_cicil_emas, wf_source_nos_gadai, wf_source_nos_medina, wf_source_nos_migol, wf_source_nos_migol_top_up, wf_source_nos_prapen, wf_source_nos_sla_realtime, wf_source_wise |
| Transformations | 3 |
| Target columns mapped | 6 |
| Max data errors | (default) |
| Parameters | p_id=Default, p_workflow_name=Default, p_status=Default, p_start_date=04/17/2026 13:50:06, p_other_info=Default |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_DUMMY_SOURCE[("Read_DUMMY_SOURCE<br/>Source")]
  nWrite_WORKFLOW_RUNNING_STATUS[["Write_WORKFLOW_RUNNING_STATUS<br/>Target"]]
  nExpression --> nWrite_WORKFLOW_RUNNING_STATUS
  nRead_DUMMY_SOURCE --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_DUMMY_SOURCE | Source | 'DUMMY_SOURCE' @ Stg_Connection, 1 ports |
| Expression | Expression | 6 output expressions |
| Write_WORKFLOW_RUNNING_STATUS | Target | 'WORKFLOW_RUNNING_STATUS' @ Stg_Connection; load=Normal |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | O_ID | string(255) | '$p_id' |
| Expression | WORKFLOW_NAME | string(255) | '$p_workflow_name' |
| Expression | STATUS | string(15000) | '$p_status' |
| Expression | START_TIME | date/time(29) | '$p_start_date' |
| Expression | END_TIME | date/time(29) | 'systimestamp()' |
| Expression | OTHER_INFO | string(4000) | '$p_other_info' |

## Target `WORKFLOW_RUNNING_STATUS`

DB columns: 6, mapped: 6, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| ID | string(255) | varchar2(255) | (constant / system value) | Expression.O_ID = $p_id |
| WORKFLOW_NAME | string(255) | varchar2(255) | (constant / system value) | Expression.WORKFLOW_NAME = $p_workflow_name |
| STATUS | text(4000) | clob(4000) | (constant / system value) | Expression.STATUS = $p_status |
| START_TIME | date/time(29) | timestamp(26) | (constant / system value) | Expression.START_TIME = $p_start_date |
| END_TIME | date/time(29) | timestamp(26) | (constant / system value) | Expression.END_TIME = systimestamp() |
| OTHER_INFO | string(4000) | varchar2(4000) | (constant / system value) | Expression.OTHER_INFO = $p_other_info |

---
_MDM_BSI-MAP-m_write_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
