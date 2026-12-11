# 05 Workflows and orchestration

> How the workflows and applications run the batch.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-05 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

**Contents**

1. [How the batch runs](#how-the-batch-runs)
2. [Applications](#applications)
3. [Workflow list](#workflow-list)
4. [Other objects](#other-objects)


49 workflows, 5 applications. Workflows do not transform data themselves: they run mappings (509 mapping tasks) and shell commands, and pass status between them. The data logic is in the mappings and mapplets.

## How the batch runs

`wf_main` is the master. It starts child workflows through `infacmd wfs startWorkflow ... -w` (synchronous), reads a status through `m_get_wf_*_status` / `m_write_status` (table WORKFLOW_RUNNING_STATUS) and through marker files, and branches on `$var:v_at_status_*`. Child workflows started by `wf_main`:

1. `wf_source_wise`
1. `wf_source_nos_cicil_emas`
1. `wf_source_nos_gadai`
1. `wf_source_nos_prapen`
1. `wf_source_fcos`
1. `wf_source_nos_medina`
1. `wf_source_nos_sla_realtime`
1. `wf_source_nos_migol_top_up`
1. `wf_source_hc_asscend`
1. `wf_source_nos_migol`
1. `wf_source_appik`
1. `wf_source_jfast`
1. `wf_source_bsi_smart`
1. `wf_source_exa`
1. `wf_source_byond`
1. `wf_cust_all_to_ldg`
1. `wf_ldg_pt_dq_mdm`
1. `wf_data_cleansing`
1. `wf_clone_dwh_dev` (started by name, but **not defined in this export**)
1. `wf_core_banking`
1. `wf_customer`
1. `wf_ref_mdm_dq`
1. `wf_run_job_mdm`
1. `wf_profiling`

## Applications

| Application | Workflows |
|---|---|
| App_Main_Independent | wf_main_independent, wf_data_cleansing, wf_hist_surrounding, wf_run_job_mdm, wf_cust_all_to_ldg, wf_ldg_pt_dq_mdm, wf_profiling, wf_source_nos_cicil_emas, wf_source_nos_gadai, wf_source_nos_prapen, wf_source_nos_migol, wf_source_nos_migol_top_up, wf_source_nos_sla_realtime, wf_source_nos_medina, wf_source_hc_asscend, wf_source_fcos, wf_source_appik, wf_source_byond, wf_source_wise, wf_source_exa, wf_source_jfast, wf_source_bsi_smart |
| App_Main_Process | wf_core_banking, wf_customer, wf_hist_surrounding, wf_main_pll, wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n, wf_repl_surrounding, wf_run_job_mdm, wf_source_appik, wf_source_exa, wf_source_fcos, wf_source_hc_asscend, wf_source_jfast, wf_source_nos_cicil_emas, wf_source_nos_gadai, wf_source_nos_medina, wf_source_nos_migol, wf_source_nos_migol_top_up, wf_source_nos_prapen, wf_source_nos_sla_realtime, wf_source_wise, wf_source_customer, wf_resume_sch_clone, wf_data_cleansing, wf_cust_all_to_ldg, wf_ldg_pt_dq_mdm, wf_profiling, wf_ref_mdm_dq, wf_source_byond, wf_source_bsi_smart, ?, wf_main_pll_customer_all, wf_main_pll_cleansing, wf_main_pll_ldq_dq_mdm, wf_main_pll_run_job_mdm |
| App_Rerun_Mapping | wf_run_maping, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ? |
| App_Recover_Data | wf_recover, wf_recover_supercif, wf_ldg_pt_dq_mdm_rec |
| App_p_clone_dwh | wf_p_clone_customer, wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n, wf_source_customer, wf_core_banking, wf_customer |

## Workflow list

| Workflow | Mapping tasks | Command | Assignment | Gateways | Flows | Applications | Findings |
|---|---|---|---|---|---|---|---|
| [CopyOf_wf_cust_all_to_ldg](workflows/CopyOf_wf_cust_all_to_ldg.md) | 11 | 1 | 0 | 2 | 24 | **none** | F-20, F-32, F-37 |
| [CopyOf_wf_ldg_pt_dq_mdm](workflows/CopyOf_wf_ldg_pt_dq_mdm.md) | 70 | 1 | 0 | 2 | 83 | **none** | F-20, F-32, F-37 |
| [wf_core_banking](workflows/wf_core_banking.md) | 14 | 0 | 5 | 3 | 26 | App_Main_Process, App_p_clone_dwh | F-22, F-32 |
| [wf_cust_all_to_ldg](workflows/wf_cust_all_to_ldg.md) | 16 | 0 | 1 | 2 | 33 | App_Main_Independent, App_Main_Process | F-37 |
| [wf_customer](workflows/wf_customer.md) | 4 | 0 | 0 | 1 | 7 | App_Main_Process, App_p_clone_dwh | F-19, F-22, F-32 |
| [wf_data_cleansing](workflows/wf_data_cleansing.md) | 21 | 0 | 1 | 4 | 45 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_hist_surrounding](workflows/wf_hist_surrounding.md) | 15 | 0 | 0 | 2 | 32 | App_Main_Independent, App_Main_Process |  |
| [wf_ldg_pt_dq_mdm](workflows/wf_ldg_pt_dq_mdm.md) | 79 | 0 | 1 | 2 | 94 | App_Main_Independent, App_Main_Process | F-37 |
| [wf_ldg_pt_dq_mdm_rec](workflows/wf_ldg_pt_dq_mdm_rec.md) | 23 | 0 | 0 | 2 | 28 | App_Recover_Data | F-32, F-37 |
| [wf_main](workflows/wf_main.md) | 23 | 33 | 7 | 12 | 99 | **none** | F-01, F-04, F-05, F-06, F-20, F-21, F-22, F-32, F-36, F-37, F-38, F-40 |
| [wf_main_independent](workflows/wf_main_independent.md) | 19 | 26 | 4 | 8 | 77 | App_Main_Independent | F-21, F-32, F-37 |
| [wf_main_pll](workflows/wf_main_pll.md) | 6 | 11 | 3 | 6 | 32 | App_Main_Process | F-32 |
| [wf_main_pll_cleansing](workflows/wf_main_pll_cleansing.md) | 4 | 8 | 3 | 3 | 22 | App_Main_Process | F-32 |
| [wf_main_pll_customer_all](workflows/wf_main_pll_customer_all.md) | 3 | 6 | 2 | 2 | 16 | App_Main_Process | F-32 |
| [wf_main_pll_ldq_dq_mdm](workflows/wf_main_pll_ldq_dq_mdm.md) | 2 | 4 | 1 | 1 | 10 | App_Main_Process | F-32 |
| [wf_main_pll_run_job_mdm](workflows/wf_main_pll_run_job_mdm.md) | 1 | 2 | 0 | 0 | 4 | App_Main_Process | F-32 |
| [wf_p_clone_account_short](workflows/wf_p_clone_account_short.md) | 8 | 3 | 1 | 2 | 17 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_p_clone_az_account_n](workflows/wf_p_clone_az_account_n.md) | 8 | 3 | 1 | 2 | 17 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_p_clone_cif_dup](workflows/wf_p_clone_cif_dup.md) | 10 | 3 | 1 | 3 | 21 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_p_clone_customer](workflows/wf_p_clone_customer.md) | 8 | 3 | 1 | 2 | 17 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_p_clone_customer_ben_owner](workflows/wf_p_clone_customer_ben_owner.md) | 8 | 3 | 1 | 2 | 17 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_p_clone_customer_board](workflows/wf_p_clone_customer_board.md) | 8 | 3 | 1 | 2 | 17 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_p_clone_customer_partner](workflows/wf_p_clone_customer_partner.md) | 8 | 3 | 1 | 2 | 17 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_p_clone_ld_loans_deposits_n](workflows/wf_p_clone_ld_loans_deposits_n.md) | 8 | 3 | 1 | 2 | 17 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_profiling](workflows/wf_profiling.md) | 16 | 16 | 0 | 4 | 51 | App_Main_Independent, App_Main_Process | F-37 |
| [wf_recover](workflows/wf_recover.md) | 10 | 0 | 0 | 4 | 18 | App_Recover_Data | F-37 |
| [wf_recover_supercif](workflows/wf_recover_supercif.md) | 3 | 1 | 0 | 0 | 5 | App_Recover_Data | F-37 |
| [wf_ref_mdm_dq](workflows/wf_ref_mdm_dq.md) | 26 | 0 | 1 | 2 | 54 | App_Main_Process | F-22, F-37 |
| [wf_repl_surrounding](workflows/wf_repl_surrounding.md) | 15 | 16 | 0 | 2 | 48 | App_Main_Process | F-32 |
| [wf_resume_sch_clone](workflows/wf_resume_sch_clone.md) | 0 | 8 | 0 | 2 | 18 | App_Main_Process | F-37 |
| [wf_run_job_mdm](workflows/wf_run_job_mdm.md) | 0 | 1 | 0 | 0 | 2 | App_Main_Independent, App_Main_Process | F-37 |
| [wf_run_maping](workflows/wf_run_maping.md) | 0 | 1 | 0 | 0 | 2 | App_Rerun_Mapping | F-06, F-21, F-37 |
| [wf_source_appik](workflows/wf_source_appik.md) | 4 | 1 | 3 | 3 | 14 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_bsi_smart](workflows/wf_source_bsi_smart.md) | 6 | 1 | 2 | 1 | 12 | App_Main_Independent, App_Main_Process | F-32, F-37 |
| [wf_source_bsi_smart_old](workflows/wf_source_bsi_smart_old.md) | 3 | 1 | 2 | 1 | 9 | **none** | F-20, F-32, F-37 |
| [wf_source_byond](workflows/wf_source_byond.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_customer](workflows/wf_source_customer.md) | 7 | 4 | 2 | 2 | 18 | App_Main_Process, App_p_clone_dwh | F-32 |
| [wf_source_exa](workflows/wf_source_exa.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_fcos](workflows/wf_source_fcos.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_hc_asscend](workflows/wf_source_hc_asscend.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_jfast](workflows/wf_source_jfast.md) | 4 | 1 | 3 | 3 | 14 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_nos_cicil_emas](workflows/wf_source_nos_cicil_emas.md) | 4 | 1 | 3 | 3 | 14 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_nos_gadai](workflows/wf_source_nos_gadai.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_nos_medina](workflows/wf_source_nos_medina.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_nos_migol](workflows/wf_source_nos_migol.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_nos_migol_top_up](workflows/wf_source_nos_migol_top_up.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_nos_prapen](workflows/wf_source_nos_prapen.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_nos_sla_realtime](workflows/wf_source_nos_sla_realtime.md) | 3 | 1 | 2 | 1 | 9 | App_Main_Independent, App_Main_Process | F-19, F-32 |
| [wf_source_wise](workflows/wf_source_wise.md) | 4 | 2 | 1 | 1 | 10 | App_Main_Independent, App_Main_Process | F-19, F-32 |

## Other objects

* REST endpoint `REST_Web_Service` (resource `Resource`, schema: `Resource/header/detail:string`) with mapping `ResourceGetMapping` (empty placeholder) and application `Application_Customer_Web_Service` (no workflows).

* Flat file `LAST_UPDATE_WISE` (one column `O_LAST_UPDATE_DATE_INT`, comma delimited) written by `m_get_last_update_date_ms`.

---
_MDM_BSI-DOC-05 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
