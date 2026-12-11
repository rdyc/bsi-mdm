# 11 Troubleshooting guide

> Where to look when a run fails, is slow or loads wrong data: workflows, tables, status files and recovery.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-11 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

**Contents**

1. [Start here: which symptom do you have?](#start-here-which-symptom-do-you-have)
2. [How a failure is signalled](#how-a-failure-is-signalled)
3. [Start-up problems](#start-up-problems)
4. [Recovery and restart](#recovery-and-restart)
5. [By workflow](#by-workflow)
6. [By table](#by-table)
7. [Findings that can explain a failure](#findings-that-can-explain-a-failure)
8. [What this guide cannot tell you](#what-this-guide-cannot-tell-you)


Use this page when a run failed, ran for too long, or loaded wrong data. Every list below is generated from the export, so it matches the other documents. The export has **no run history, logs or timings**, so this guide tells you *where to look* and *what should have happened*, not what did happen.

## Start here: which symptom do you have?

| Symptom | Where to look first |
|---|---|
| A workflow failed or stopped early | [By workflow](#by-workflow) for its steps and branch conditions, then the status files under *How a failure is signalled*. |
| A workflow will not start (`infacmd` error) | Section *Start-up problems*, and the finding "infacmd calls name an application or a workflow that is not in this export". |
| A table is empty, or has old data | [By table](#by-table): find the mapping that writes it, then the workflow that runs that mapping. |
| A column holds wrong, cut or NULL values | The mapping page (column mapping table), and the findings on truncation, SQL column order and unconnected ports. |
| The batch takes too long | The findings "The main workflow runs its stages one after another" and the performance findings. The export has no timings: measure first. |
| A restart repeats work or skips a step | *Recovery and restart* below. |

## How a failure is signalled

Status travels through five channels in this project. When a run goes wrong, check all three, because a step can fail in one and look fine in another.

| Channel | Where | Written by | Read by |
|---|---|---|---|
| Exit code of `infacmd ... startWorkflow -w` | Variable `v_exit_code`, captured by `wf_main/ct_run_clone_dwh` only | The command task that starts a child workflow | Not read by the gateways: they test the `v_status_*` variables below |
| Status variables `v_status_*`, `v_at_status_*` | Workflow variables of the parent. Gateway conditions test them (for example `$var:v_status_1=0`) | Mapping tasks (`taskStatus` output) and assignment tasks | Exclusive gateways: one branch continues, the default branch ends the workflow |
| Status files | `/home/infadq_bsi/status_wf` (20 command tasks) | Command tasks named `ct_failed_*` (`echo "<workflow> FAILED" > ...`) | Command tasks that `cat` or `head` the file |
| Child workflow logs | `/app/wf_log` (2 command tasks) | The `startWorkflow` command redirects its output (`> <path>.log`) | Command tasks such as `ct_get_info` |
| Status table | `WORKFLOW_RUNNING_STATUS` | Mapping `m_write_status` (50 launches) | Mappings `m_get_wf_status`, `m_get_last_update_date`, `m_get_last_update_date_ms`, `m_cek_status_dwh_repl`, `m_job_log_status` |

The status paths are fixed text in the commands (see the finding "Status is exchanged through log files in hard-coded OS paths"). If a path does not exist or is not writable on the host that runs the command, the write can fail, and a later step may then read an old file (the export does not show how the command task reacts to that, so check the task log).


## Start-up problems

`infacmd wfs startWorkflow` needs the application name (`-a`), the workflow name (`-wf`), the domain and service (`-dn`, `-sn`) and a user. They come from workflow variables. Check each against the domain:

| Variable | Values in this export | Workflows using each value | Defined in this export? |
|---|---|---|---|
| `v_apps_name` | `App_Main`, `App_Main_Process`, `App_wf_run_maping` | App_Main: 2; App_Main_Process: 16; App_wf_run_maping: 1 | `App_Main` **no**; `App_Main_Process` yes; `App_wf_run_maping` **no** |
| `v_service_name` | `INFA_BSI_DIS_DEV`, `INFA_BSI_DIS_PROD` |  | not an export object |
| `v_domain_name` | `INFA_BSI_DEV`, `INFA_BSI_PROD` |  | not an export object |
| `v_mrs_name` | `INFA_BSI_MRS_DEV`, `INFA_BSI_MRS_PROD` |  | not an export object |

Workflows that are started by name but not defined in this export: `wf_clone_dwh_dev`. If a start fails with "workflow not found", check these first.


Workflows that are in no application, so they cannot be started with `infacmd` until deployed: `CopyOf_wf_cust_all_to_ldg`, `CopyOf_wf_ldg_pt_dq_mdm`, `wf_main`, `wf_source_bsi_smart_old`.


The password is passed as `${var:v_pwd}` in 22 command tasks. A wrong or expired password makes every one of them fail the same way, so check it first when many start commands fail together. What each failure then does depends on the branch after it (see the gateways under *By workflow*).


## Recovery and restart

A failed workflow can only be recovered from the point of failure if recovery is on. A mapping task marked "not restartable" is not run again on recovery (what the service does instead is *Needs verification*). `-` means not set.

| Workflow | Recovery | Auto-recovery | Tasks not restartable | Application |
|---|---|---|---|---|
| CopyOf_wf_cust_all_to_ldg | - | - | - | **none** |
| CopyOf_wf_ldg_pt_dq_mdm | - | - | - | **none** |
| wf_core_banking | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_cust_all_to_ldg | - | - | - | App_Main_Independent, App_Main_Process |
| wf_customer | true | - | 2 | App_Main_Process, App_p_clone_dwh |
| wf_data_cleansing | true | - | 20 | App_Main_Independent, App_Main_Process |
| wf_hist_surrounding | true | - | - | App_Main_Independent, App_Main_Process |
| wf_ldg_pt_dq_mdm | - | - | - | App_Main_Independent, App_Main_Process |
| wf_ldg_pt_dq_mdm_rec | - | - | - | App_Recover_Data |
| wf_main | - | - | - | **none** |
| wf_main_independent | - | - | - | App_Main_Independent |
| wf_main_pll | true | - | - | App_Main_Process |
| wf_main_pll_cleansing | true | - | - | App_Main_Process |
| wf_main_pll_customer_all | true | - | - | App_Main_Process |
| wf_main_pll_ldq_dq_mdm | true | - | - | App_Main_Process |
| wf_main_pll_run_job_mdm | true | - | - | App_Main_Process |
| wf_p_clone_account_short | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_p_clone_az_account_n | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_p_clone_cif_dup | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_p_clone_customer | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_p_clone_customer_ben_owner | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_p_clone_customer_board | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_p_clone_customer_partner | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_p_clone_ld_loans_deposits_n | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_profiling | - | - | - | App_Main_Independent, App_Main_Process |
| wf_recover | - | - | - | App_Recover_Data |
| wf_recover_supercif | - | - | - | App_Recover_Data |
| wf_ref_mdm_dq | - | - | - | App_Main_Process |
| wf_repl_surrounding | true | - | - | App_Main_Process |
| wf_resume_sch_clone | - | - | - | App_Main_Process |
| wf_run_job_mdm | - | - | - | App_Main_Independent, App_Main_Process |
| wf_run_maping | - | - | - | App_Rerun_Mapping |
| wf_source_appik | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_bsi_smart | - | - | - | App_Main_Independent, App_Main_Process |
| wf_source_bsi_smart_old | - | - | 1 | **none** |
| wf_source_byond | true | true | 1 | App_Main_Independent, App_Main_Process |
| wf_source_customer | true | - | - | App_Main_Process, App_p_clone_dwh |
| wf_source_exa | true | true | 1 | App_Main_Independent, App_Main_Process |
| wf_source_fcos | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_hc_asscend | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_jfast | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_nos_cicil_emas | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_nos_gadai | true | true | 1 | App_Main_Independent, App_Main_Process |
| wf_source_nos_medina | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_nos_migol | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_nos_migol_top_up | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_nos_prapen | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_nos_sla_realtime | true | - | 1 | App_Main_Independent, App_Main_Process |
| wf_source_wise | true | - | 2 | App_Main_Independent, App_Main_Process |

## By workflow

For each workflow: who starts it, then every step in the order the flow reaches it, with the branch conditions. A gateway shows what it tests and which branch is the default. The full settings of a workflow are on its page under `workflows/`.


### `CopyOf_wf_cust_all_to_ldg`

Page: [workflows/CopyOf_wf_cust_all_to_ldg.md](workflows/CopyOf_wf_cust_all_to_ldg.md). Started by: (no workflow starts it). Application: **none**. Findings that name it: "Workflows that are not part of any application (cannot be deployed/started by infacmd wfs)"; "289 workflow variables are declared but never read or written"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Mapping1 | Mapping | runs mapping `Mapping1` |
| 3 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_cust_all_to_ldg_appik`; always -> `m_cust_all_to_ldg_bsi_smart`; always -> `m_cust_all_to_ldg_byond`; always -> `m_cust_all_to_ldg_core_banking`; always -> `m_cust_all_to_ldg_exa`; always -> `m_cust_all_to_ldg_hc`; always -> `m_cust_all_to_ldg_jfast`; always -> `m_cust_all_to_ldg_nos`; always -> `m_cust_all_to_ldg_nos_medina`; always -> `m_cust_all_to_ldg_wise` |
| 4 | m_cust_all_to_ldg_appik | Mapping | runs mapping `m_cust_all_to_ldg_appik`; status -> `v_status_15` |
| 5 | m_cust_all_to_ldg_bsi_smart | Mapping | runs mapping `m_cust_all_to_ldg_bsi_smart`; status -> `v_status_14` |
| 6 | m_cust_all_to_ldg_byond | Mapping | runs mapping `m_cust_all_to_ldg_byond`; status -> `v_status_13` |
| 7 | m_cust_all_to_ldg_core_banking | Mapping | runs mapping `m_cust_all_to_ldg_core_banking`; status -> `v_status_12` |
| 8 | m_cust_all_to_ldg_exa | Mapping | runs mapping `m_cust_all_to_ldg_exa`; status -> `v_status_10` |
| 9 | m_cust_all_to_ldg_hc | Mapping | runs mapping `m_cust_all_to_ldg_hc`; status -> `v_status_9` |
| 10 | m_cust_all_to_ldg_jfast | Mapping | runs mapping `m_cust_all_to_ldg_jfast`; status -> `v_status_8` |
| 11 | m_cust_all_to_ldg_nos | Mapping | runs mapping `m_cust_all_to_ldg_nos`; status -> `v_status_7` |
| 12 | m_cust_all_to_ldg_nos_medina | Mapping | runs mapping `m_cust_all_to_ldg_nos_medina`; status -> `v_status_6` |
| 13 | m_cust_all_to_ldg_wise | Mapping | runs mapping `m_cust_all_to_ldg_wise`; status -> `v_status_2` |
| 14 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `Command_Task` |
| 15 | Command_Task | Command | starts workflow `CopyOf_wf_ldg_pt_dq_mdm` |
| 16 | End_Event | End | ends the workflow |

### `CopyOf_wf_ldg_pt_dq_mdm`

Page: [workflows/CopyOf_wf_ldg_pt_dq_mdm.md](workflows/CopyOf_wf_ldg_pt_dq_mdm.md). Started by: `CopyOf_wf_cust_all_to_ldg`. Application: **none**. Findings that name it: "Workflows that are not part of any application (cannot be deployed/started by infacmd wfs)"; "289 workflow variables are declared but never read or written"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_ldg_beneficial_b_smart`; always -> `m_ldg_beneficial_appik`; always -> `m_ldg_beneficial_byond`; always -> `m_ldg_beneficial_core`; always -> `m_ldg_beneficial_exa`; always -> `m_ldg_beneficial_hc`; always -> `m_ldg_beneficial_jfast`; always -> `m_ldg_beneficial_nos`; always -> `m_ldg_beneficial_nosm`; always -> `m_ldg_beneficial_wise` |
| 3 | m_ldg_beneficial_b_smart | Mapping | runs mapping `m_ldg_beneficial_b_smart`; status -> `v_status_65` |
| 4 | m_ldg_beneficial_appik | Mapping | runs mapping `m_ldg_beneficial_appik`; status -> `v_status_72` |
| 5 | m_ldg_beneficial_byond | Mapping | runs mapping `m_ldg_beneficial_byond`; status -> `v_status_58` |
| 6 | m_ldg_beneficial_core | Mapping | runs mapping `m_ldg_beneficial_core`; status -> `v_status_51` |
| 7 | m_ldg_beneficial_exa | Mapping | runs mapping `m_ldg_beneficial_exa`; status -> `v_status_42` |
| 8 | m_ldg_beneficial_hc | Mapping | runs mapping `m_ldg_beneficial_hc`; status -> `v_status_35` |
| 9 | m_ldg_beneficial_jfast | Mapping | runs mapping `m_ldg_beneficial_jfast`; status -> `v_status_28` |
| 10 | m_ldg_beneficial_nos | Mapping | runs mapping `m_ldg_beneficial_nos`; status -> `v_status_21` |
| 11 | m_ldg_beneficial_nosm | Mapping | runs mapping `m_ldg_beneficial_nosm`; status -> `v_status_14` |
| 12 | m_ldg_beneficial_wise | Mapping | runs mapping `m_ldg_beneficial_wise`; status -> `v_status_1` |
| 13 | m_ldg_contact_b_smart | Mapping | runs mapping `m_ldg_contact_b_smart`; status -> `v_status_66` |
| 14 | m_ldg_contact_appik | Mapping | runs mapping `m_ldg_contact_appik`; status -> `v_status_73` |
| 15 | m_ldg_contact_byond | Mapping | runs mapping `m_ldg_contact_byond`; status -> `v_status_59` |
| 16 | m_ldg_contact_core | Mapping | runs mapping `m_ldg_contact_core`; status -> `v_status_52` |
| 17 | m_ldg_contact_exa | Mapping | runs mapping `m_ldg_contact_exa`; status -> `v_status_43` |
| 18 | m_ldg_contact_hc | Mapping | runs mapping `m_ldg_contact_hc`; status -> `v_status_36` |
| 19 | m_ldg_contact_jfast | Mapping | runs mapping `m_ldg_contact_jfast`; status -> `v_status_29` |
| 20 | m_ldg_contact_nos | Mapping | runs mapping `m_ldg_contact_nos`; status -> `v_status_22` |
| 21 | m_ldg_contact_nosm | Mapping | runs mapping `m_ldg_contact_nosm`; status -> `v_status_15` |
| 22 | m_ldg_contact_wise | Mapping | runs mapping `m_ldg_contact_wise`; status -> `v_status_2` |
| 23 | m_ldg_customer_b_smart | Mapping | runs mapping `m_ldg_customer_b_smart`; status -> `v_status_67` |
| 24 | m_ldg_customer_appik | Mapping | runs mapping `m_ldg_customer_appik`; status -> `v_status_74` |
| 25 | m_ldg_customer_byond | Mapping | runs mapping `m_ldg_customer_byond`; status -> `v_status_60` |
| 26 | m_ldg_customer_core | Mapping | runs mapping `m_ldg_customer_core`; status -> `v_status_53` |
| 27 | m_ldg_customer_exa | Mapping | runs mapping `m_ldg_customer_exa`; status -> `v_status_44` |
| 28 | m_ldg_customer_hc | Mapping | runs mapping `m_ldg_customer_hc`; status -> `v_status_37` |
| 29 | m_ldg_customer_jfast | Mapping | runs mapping `m_ldg_customer_jfast`; status -> `v_status_30` |
| 30 | m_ldg_customer_nos | Mapping | runs mapping `m_ldg_customer_nos`; status -> `v_status_23` |
| 31 | m_ldg_customer_nosm | Mapping | runs mapping `m_ldg_customer_nosm`; status -> `v_status_16` |
| 32 | m_ldg_customer_wise | Mapping | runs mapping `m_ldg_customer_wise`; status -> `v_status_3` |
| 33 | m_ldg_pasangan_b_smart | Mapping | runs mapping `m_ldg_pasangan_b_smart`; status -> `v_status_68` |
| 34 | m_ldg_pasangan_appik | Mapping | runs mapping `m_ldg_pasangan_appik`; status -> `v_status_75` |
| 35 | m_ldg_pasangan_byond | Mapping | runs mapping `m_ldg_pasangan_byond`; status -> `v_status_61` |
| 36 | m_ldg_pasangan_core | Mapping | runs mapping `m_ldg_pasangan_core`; status -> `v_status_54` |
| 37 | m_ldg_pasangan_exa | Mapping | runs mapping `m_ldg_pasangan_exa`; status -> `v_status_45` |
| 38 | m_ldg_pasangan_hc | Mapping | runs mapping `m_ldg_pasangan_hc`; status -> `v_status_38` |
| 39 | m_ldg_pasangan_jfast | Mapping | runs mapping `m_ldg_pasangan_jfast`; status -> `v_status_31` |
| 40 | m_ldg_pasangan_nos | Mapping | runs mapping `m_ldg_pasangan_nos`; status -> `v_status_24` |
| 41 | m_ldg_pasangan_nosm | Mapping | runs mapping `m_ldg_pasangan_nosm`; status -> `v_status_17` |
| 42 | m_ldg_pasangan_wise | Mapping | runs mapping `m_ldg_pasangan_wise`; status -> `v_status_4` |
| 43 | m_ldg_pengurus_b_smart | Mapping | runs mapping `m_ldg_pengurus_b_smart`; status -> `v_status_69` |
| 44 | m_ldg_pengurus_appik | Mapping | runs mapping `m_ldg_pengurus_appik`; status -> `v_status_76` |
| 45 | m_ldg_pengurus_byond | Mapping | runs mapping `m_ldg_pengurus_byond`; status -> `v_status_62` |
| 46 | m_ldg_pengurus_core | Mapping | runs mapping `m_ldg_pengurus_core`; status -> `v_status_55` |
| 47 | m_ldg_pengurus_exa | Mapping | runs mapping `m_ldg_pengurus_exa`; status -> `v_status_46` |
| 48 | m_ldg_pengurus_hc | Mapping | runs mapping `m_ldg_pengurus_hc`; status -> `v_status_39` |
| 49 | m_ldg_pengurus_jfast | Mapping | runs mapping `m_ldg_pengurus_jfast`; status -> `v_status_32` |
| 50 | m_ldg_pengurus_nos | Mapping | runs mapping `m_ldg_pengurus_nos`; status -> `v_status_25` |
| 51 | m_ldg_pengurus_nosm | Mapping | runs mapping `m_ldg_pengurus_nosm`; status -> `v_status_18` |
| 52 | m_ldg_pengurus_wise | Mapping | runs mapping `m_ldg_pengurus_wise`; status -> `v_status_5` |
| 53 | m_ldg_perusahaan_b_smart | Mapping | runs mapping `m_ldg_perusahaan_b_smart`; status -> `v_status_70` |
| 54 | m_ldg_perusahaan_appik | Mapping | runs mapping `m_ldg_perusahaan_appik`; status -> `v_status_77` |
| 55 | m_ldg_perusahaan_byond | Mapping | runs mapping `m_ldg_perusahaan_byond`; status -> `v_status_63` |
| 56 | m_ldg_perusahaan_core | Mapping | runs mapping `m_ldg_perusahaan_core`; status -> `v_status_56` |
| 57 | m_ldg_perusahaan_exa | Mapping | runs mapping `m_ldg_perusahaan_exa`; status -> `v_status_47` |
| 58 | m_ldg_perusahaan_hc | Mapping | runs mapping `m_ldg_perusahaan_hc`; status -> `v_status_40` |
| 59 | m_ldg_perusahaan_jfast | Mapping | runs mapping `m_ldg_perusahaan_jfast`; status -> `v_status_33` |
| 60 | m_ldg_perusahaan_nos | Mapping | runs mapping `m_ldg_perusahaan_nos`; status -> `v_status_26` |
| 61 | m_ldg_perusahaan_nosm | Mapping | runs mapping `m_ldg_perusahaan_nosm`; status -> `v_status_19` |
| 62 | m_ldg_perusahaan_wise | Mapping | runs mapping `m_ldg_perusahaan_wise`; status -> `v_status_6` |
| 63 | m_ldg_supercif_b_smart | Mapping | runs mapping `m_ldg_supercif_b_smart`; status -> `v_status_71` |
| 64 | m_ldg_supercif_appik | Mapping | runs mapping `m_ldg_supercif_appik`; status -> `v_status_78` |
| 65 | m_ldg_supercif_byond | Mapping | runs mapping `m_ldg_supercif_byond`; status -> `v_status_64` |
| 66 | m_ldg_supercif_core | Mapping | runs mapping `m_ldg_supercif_core`; status -> `v_status_57` |
| 67 | m_ldg_supercif_exa | Mapping | runs mapping `m_ldg_supercif_exa`; status -> `v_status_48` |
| 68 | m_ldg_supercif_hc | Mapping | runs mapping `m_ldg_supercif_hc`; status -> `v_status_41` |
| 69 | m_ldg_supercif_jfast | Mapping | runs mapping `m_ldg_supercif_jfast`; status -> `v_status_34` |
| 70 | m_ldg_supercif_nos | Mapping | runs mapping `m_ldg_supercif_nos`; status -> `v_status_27` |
| 71 | m_ldg_supercif_nosm | Mapping | runs mapping `m_ldg_supercif_nosm`; status -> `v_status_20` |
| 72 | m_ldg_supercif_wise | Mapping | runs mapping `m_ldg_supercif_wise`; status -> `v_status_7` |
| 73 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `Command_Task` |
| 74 | Command_Task | Command | `cd /home/infadq_bsi/script; sh customer_job_steps_script.sh` |
| 75 | End_Event | End | ends the workflow |

### `wf_core_banking`

Page: [workflows/wf_core_banking.md](workflows/wf_core_banking.md). Started by: `wf_main`, `wf_source_customer`. Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "Early stages have no shared data but still run in sequence"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_get_last_update_date_deposito`; always -> `m_get_last_update_date_tabungan`; always -> `m_get_last_update_date_loan` |
| 3 | m_get_last_update_date_deposito | Mapping | runs mapping `m_get_last_update_date` |
| 4 | m_get_last_update_date_tabungan | Mapping | runs mapping `m_get_last_update_date` |
| 5 | m_get_last_update_date_loan | Mapping | runs mapping `m_get_last_update_date` |
| 6 | at_convert_date_deposito | Assignment | sets `v_last_update_deposito_str` |
| 7 | at_convert_date_tabungan | Assignment | sets `v_last_update_tabungan_str` |
| 8 | at_convert_date_loan | Assignment | sets `v_last_update_loan_str` |
| 9 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `m_int_loan` |
| 10 | m_int_loan | Mapping | runs mapping `m_int_loan`; status -> `v_status_3` |
| 11 | m_repl_hist_loan | Mapping | runs mapping `m_repl_hist_loan`; status -> `v_status_4` |
| 12 | m_int_deposito | Mapping | runs mapping `m_int_deposito`; status -> `v_status_5` |
| 13 | m_repl_hist_deposito | Mapping | runs mapping `m_repl_hist_deposito`; status -> `v_status_6` |
| 14 | m_int_tabungan | Mapping | runs mapping `m_int_tabungan`; status -> `v_status_7` |
| 15 | m_ds_cif_dup_exists | Mapping | runs mapping `m_ds_cif_dup_exists` |
| 16 | Exclusive_Gateway1 | ExclusiveGateway | decides: `$var:v_status_cif_dup=0` -> `m_int_supercif`; default: `$var:v_status_cif_dup=1` -> `m_call_sp_sync_depo_financing1` |
| 17 | m_int_supercif | Mapping | runs mapping `m_int_supercif`; status -> `v_status_9` |
| 18 | m_call_sp_sync_depo_financing1 | Mapping | runs mapping `m_call_sp_sync_depo_financing`; status -> `v_status_10` |
| 19 | m_call_sp_sync_depo_financing | Mapping | runs mapping `m_call_sp_sync_depo_financing`; status -> `v_status_10` |
| 20 | at_status_cif_dup_exists | Assignment | sets `v_status` |
| 21 | at_get_status | Assignment | sets `v_status` |
| 22 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 23 | m_write_status | Mapping | runs mapping `m_write_status` |
| 24 | Terminate_Event | End | ends the workflow as **terminated** |
| 25 | End_Event | End | ends the workflow |

### `wf_cust_all_to_ldg`

Page: [workflows/wf_cust_all_to_ldg.md](workflows/wf_cust_all_to_ldg.md). Started by: `wf_main`, `wf_main_independent`, `wf_main_pll`, `wf_main_pll_cleansing`, `wf_main_pll_customer_all`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_cust_all | Mapping | runs mapping `m_cust_all`; status -> `v_status_1` |
| 3 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_cust_all_to_ldg_appik`; always -> `m_cust_all_to_ldg_bsi_smart`; always -> `m_cust_all_to_ldg_byond`; always -> `m_cust_all_to_ldg_core_banking`; always -> `m_cust_all_to_ldg_deposito`; always -> `m_cust_all_to_ldg_exa`; always -> `m_cust_all_to_ldg_hc`; always -> `m_cust_all_to_ldg_jfast`; always -> `m_cust_all_to_ldg_nos`; always -> `m_cust_all_to_ldg_nos_medina`; always -> `m_cust_all_to_ldg_pmbyn`; always -> `m_cust_all_to_ldg_supercif`; always -> `m_cust_all_to_ldg_tabungan`; always -> `m_cust_all_to_ldg_wise` |
| 4 | m_cust_all_to_ldg_appik | Mapping | runs mapping `m_cust_all_to_ldg_appik`; status -> `v_status_15` |
| 5 | m_cust_all_to_ldg_bsi_smart | Mapping | runs mapping `m_cust_all_to_ldg_bsi_smart`; status -> `v_status_14` |
| 6 | m_cust_all_to_ldg_byond | Mapping | runs mapping `m_cust_all_to_ldg_byond`; status -> `v_status_13` |
| 7 | m_cust_all_to_ldg_core_banking | Mapping | runs mapping `m_cust_all_to_ldg_core_banking`; status -> `v_status_12` |
| 8 | m_cust_all_to_ldg_deposito | Mapping | runs mapping `m_cust_all_to_ldg_deposito`; status -> `v_status_11` |
| 9 | m_cust_all_to_ldg_exa | Mapping | runs mapping `m_cust_all_to_ldg_exa`; status -> `v_status_10` |
| 10 | m_cust_all_to_ldg_hc | Mapping | runs mapping `m_cust_all_to_ldg_hc`; status -> `v_status_9` |
| 11 | m_cust_all_to_ldg_jfast | Mapping | runs mapping `m_cust_all_to_ldg_jfast`; status -> `v_status_8` |
| 12 | m_cust_all_to_ldg_nos | Mapping | runs mapping `m_cust_all_to_ldg_nos`; status -> `v_status_7` |
| 13 | m_cust_all_to_ldg_nos_medina | Mapping | runs mapping `m_cust_all_to_ldg_nos_medina`; status -> `v_status_6` |
| 14 | m_cust_all_to_ldg_pmbyn | Mapping | runs mapping `m_cust_all_to_ldg_pmbyn`; status -> `v_status_5` |
| 15 | m_cust_all_to_ldg_supercif | Mapping | runs mapping `m_cust_all_to_ldg_supercif`; status -> `v_status_4` |
| 16 | m_cust_all_to_ldg_tabungan | Mapping | runs mapping `m_cust_all_to_ldg_tabungan`; status -> `v_status_3` |
| 17 | m_cust_all_to_ldg_wise | Mapping | runs mapping `m_cust_all_to_ldg_wise`; status -> `v_status_2` |
| 18 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `at_get_status` |
| 19 | at_get_status | Assignment | sets `v_status` |
| 20 | m_write_status | Mapping | runs mapping `m_write_status` |
| 21 | End_Event | End | ends the workflow |

### `wf_customer`

Page: [workflows/wf_customer.md](workflows/wf_customer.md). Started by: `wf_main`, `wf_source_customer`. Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "Early stages have no shared data but still run in sequence"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_ds_customer_master_check_row | Mapping | runs mapping `m_ds_customer_master_check_row` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_exists=1` -> `m_int_core_banking_sp`; `$var:v_exists=0` -> `Terminate_Event` |
| 4 | m_int_core_banking_sp | Mapping | runs mapping `m_int_core_banking_sp` |
| 5 | Terminate_Event | End | ends the workflow as **terminated** |
| 6 | m_ds_customer_master_maxdate | Mapping | runs mapping `m_ds_customer_master_maxdate` |
| 7 | m_repl_hist_core_banking | Mapping | runs mapping `m_repl_hist_core_banking` |
| 8 | End_Event | End | ends the workflow |

### `wf_data_cleansing`

Page: [workflows/wf_data_cleansing.md](workflows/wf_data_cleansing.md). Started by: `wf_main`, `wf_main_independent`, `wf_main_pll`, `wf_main_pll_cleansing`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_NOS_CLASSIC_PRAPEN`; always -> `m_NOS_CLASSIC_REALTIME`; always -> `m_NOS_MEDINA`; always -> `m_WISE`; always -> `m_EXA`; always -> `m_BSI_SMART`; always -> `m_BYOND`; always -> `m_APPEL`; always -> `m_DEPOSITO`; always -> `m_LOAN` |
| 3 | m_NOS_CLASSIC_PRAPEN | Mapping | runs mapping `m_NOS_CLASSIC_PRAPEN`; status -> `v_status_10` |
| 4 | m_NOS_CLASSIC_REALTIME | Mapping | runs mapping `m_NOS_CLASSIC_REALTIME`; status -> `v_status_9` |
| 5 | m_NOS_MEDINA | Mapping | runs mapping `m_NOS_MEDINA`; status -> `v_status_8` |
| 6 | m_WISE | Mapping | runs mapping `m_WISE`; status -> `v_status_7` |
| 7 | m_EXA | Mapping | runs mapping `m_EXA`; status -> `v_status_6` |
| 8 | m_BSI_SMART | Mapping | runs mapping `m_BSI_SMART`; status -> `v_status_4` |
| 9 | m_BYOND | Mapping | runs mapping `m_BYOND`; status -> `v_status_3` |
| 10 | m_APPEL | Mapping | runs mapping `m_APPEL`; status -> `v_status_5` |
| 11 | m_DEPOSITO | Mapping | runs mapping `m_DEPOSITO`; status -> `v_status_2` |
| 12 | m_LOAN | Mapping | runs mapping `m_LOAN`; status -> `v_status_1` |
| 13 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `Inclusive_Gateway1` |
| 14 | Inclusive_Gateway1 | ParallelAndGateway | runs in parallel: default: always -> `m_CORE_BANKING`; always -> `m_HC_ASSCEND`; always -> `m_HC_FCOS`; always -> `m_JFAST`; always -> `m_NOS_CLASSIC_CILEM`; always -> `m_NOS_CLASSIC_MIGOL_TOPUP`; always -> `m_NOS_CLASSIC_MIGOL`; always -> `m_NOS_CLASSIC_GADAI`; always -> `m_SUPERCIF`; always -> `m_TAB_ACCOUNT` |
| 15 | m_CORE_BANKING | Mapping | runs mapping `m_CORE_BANKING`; status -> `v_status_20` |
| 16 | m_HC_ASSCEND | Mapping | runs mapping `m_HC_ASSCEND`; status -> `v_status_19` |
| 17 | m_HC_FCOS | Mapping | runs mapping `m_HC_FCOS`; status -> `v_status_18` |
| 18 | m_JFAST | Mapping | runs mapping `m_JFAST`; status -> `v_status_13` |
| 19 | m_NOS_CLASSIC_CILEM | Mapping | runs mapping `m_NOS_CLASSIC_CILEM`; status -> `v_status_17` |
| 20 | m_NOS_CLASSIC_MIGOL_TOPUP | Mapping | runs mapping `m_NOS_CLASSIC_MIGOL_TOPUP`; status -> `v_status_14` |
| 21 | m_NOS_CLASSIC_MIGOL | Mapping | runs mapping `m_NOS_CLASSIC_MIGOL`; status -> `v_status_15` |
| 22 | m_NOS_CLASSIC_GADAI | Mapping | runs mapping `m_NOS_CLASSIC_GADAI`; status -> `v_status_16` |
| 23 | m_SUPERCIF | Mapping | runs mapping `m_SUPERCIF`; status -> `v_status_12` |
| 24 | m_TAB_ACCOUNT | Mapping | runs mapping `m_TAB_ACCOUNT`; status -> `v_status_11` |
| 25 | Exclusive_Gateway1 | ExclusiveGateway | decides: always -> `at_get_status` |
| 26 | at_get_status | Assignment | sets `v_status` |
| 27 | m_write_status | Mapping | runs mapping `m_write_status` |
| 28 | End_Event | End | ends the workflow |

### `wf_hist_surrounding`

Page: [workflows/wf_hist_surrounding.md](workflows/wf_hist_surrounding.md). Started by: `wf_main_independent`, `wf_main_pll`. Application: App_Main_Independent, App_Main_Process.

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_repl_hist_nos_gadai`; always -> `m_repl_hist_nos_classic_cilem`; always -> `m_repl_hist_sla_realtime`; always -> `m_repl_hist_nos_migol_top_up`; always -> `m_repl_hist_nos_migol`; always -> `m_repl_hist_hc_asscend`; always -> `m_repl_hist_byond`; always -> `m_repl_hist_nos_prapen`; always -> `m_repl_hist_appik`; always -> `m_repl_hist_nos_medina`; always -> `m_repl_hist_wise`; always -> `m_repl_hist_hc_fcos`; always -> `m_repl_hist_exa`; always -> `m_repl_hist_jfast`; always -> `m_repl_hist_bsi_smart` |
| 3 | m_repl_hist_nos_gadai | Mapping | runs mapping `m_repl_hist_nos_gadai` |
| 4 | m_repl_hist_nos_classic_cilem | Mapping | runs mapping `m_repl_hist_nos_classic_cilem` |
| 5 | m_repl_hist_sla_realtime | Mapping | runs mapping `m_repl_hist_sla_realtime` |
| 6 | m_repl_hist_nos_migol_top_up | Mapping | runs mapping `m_repl_hist_nos_migol_top_up` |
| 7 | m_repl_hist_nos_migol | Mapping | runs mapping `m_repl_hist_nos_migol` |
| 8 | m_repl_hist_hc_asscend | Mapping | runs mapping `m_repl_hist_hc_asscend` |
| 9 | m_repl_hist_byond | Mapping | runs mapping `m_repl_hist_byond` |
| 10 | m_repl_hist_nos_prapen | Mapping | runs mapping `m_repl_hist_nos_prapen` |
| 11 | m_repl_hist_appik | Mapping | runs mapping `m_repl_hist_appik` |
| 12 | m_repl_hist_nos_medina | Mapping | runs mapping `m_repl_hist_nos_medina` |
| 13 | m_repl_hist_wise | Mapping | runs mapping `m_repl_hist_wise` |
| 14 | m_repl_hist_hc_fcos | Mapping | runs mapping `m_repl_hist_hc_fcos` |
| 15 | m_repl_hist_exa | Mapping | runs mapping `m_repl_hist_exa` |
| 16 | m_repl_hist_jfast | Mapping | runs mapping `m_repl_hist_jfast` |
| 17 | m_repl_hist_bsi_smart | Mapping | runs mapping `m_repl_hist_bsi_smart` |
| 18 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `End_Event` |
| 19 | End_Event | End | ends the workflow |

### `wf_ldg_pt_dq_mdm`

Page: [workflows/wf_ldg_pt_dq_mdm.md](workflows/wf_ldg_pt_dq_mdm.md). Started by: `wf_main`, `wf_main_independent`, `wf_main_pll`, `wf_main_pll_cleansing`, `wf_main_pll_customer_all`, `wf_main_pll_ldq_dq_mdm`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_ldg_beneficial_b_smart`; always -> `m_ldg_beneficial_appik`; always -> `m_ldg_beneficial_byond`; always -> `m_ldg_beneficial_exa`; always -> `m_ldg_beneficial_hc`; always -> `m_ldg_beneficial_jfast`; always -> `m_ldg_beneficial_nos`; always -> `m_ldg_beneficial_nosm`; always -> `m_ldg_beneficial_wise`; always -> `m_ldg_customer_scif`; always -> `m_ldg_customer_pembiayaan`; always -> `m_ldg_customer_dpst` |
| 3 | m_ldg_beneficial_b_smart | Mapping | runs mapping `m_ldg_beneficial_b_smart`; status -> `v_status_65` |
| 4 | m_ldg_beneficial_appik | Mapping | runs mapping `m_ldg_beneficial_appik`; status -> `v_status_72` |
| 5 | m_ldg_beneficial_byond | Mapping | runs mapping `m_ldg_beneficial_byond`; status -> `v_status_58` |
| 6 | m_ldg_beneficial_exa | Mapping | runs mapping `m_ldg_beneficial_exa`; status -> `v_status_42` |
| 7 | m_ldg_beneficial_hc | Mapping | runs mapping `m_ldg_beneficial_hc`; status -> `v_status_35` |
| 8 | m_ldg_beneficial_jfast | Mapping | runs mapping `m_ldg_beneficial_jfast`; status -> `v_status_28` |
| 9 | m_ldg_beneficial_nos | Mapping | runs mapping `m_ldg_beneficial_nos`; status -> `v_status_21` |
| 10 | m_ldg_beneficial_nosm | Mapping | runs mapping `m_ldg_beneficial_nosm`; status -> `v_status_14` |
| 11 | m_ldg_beneficial_wise | Mapping | runs mapping `m_ldg_beneficial_wise`; status -> `v_status_1` |
| 12 | m_ldg_customer_scif | Mapping | runs mapping `m_ldg_customer_scif`; status -> `v_status_10` |
| 13 | m_ldg_customer_pembiayaan | Mapping | runs mapping `m_ldg_customer_pembiayaan`; status -> `v_status_12` |
| 14 | m_ldg_customer_dpst | Mapping | runs mapping `m_ldg_customer_dpst`; status -> `v_status_49` |
| 15 | m_ldg_contact_b_smart | Mapping | runs mapping `m_ldg_contact_b_smart`; status -> `v_status_66` |
| 16 | m_ldg_contact_appik | Mapping | runs mapping `m_ldg_contact_appik`; status -> `v_status_73` |
| 17 | m_ldg_contact_byond | Mapping | runs mapping `m_ldg_contact_byond`; status -> `v_status_59` |
| 18 | m_ldg_contact_exa | Mapping | runs mapping `m_ldg_contact_exa`; status -> `v_status_43` |
| 19 | m_ldg_contact_hc | Mapping | runs mapping `m_ldg_contact_hc`; status -> `v_status_36` |
| 20 | m_ldg_contact_jfast | Mapping | runs mapping `m_ldg_contact_jfast`; status -> `v_status_29` |
| 21 | m_ldg_contact_nos | Mapping | runs mapping `m_ldg_contact_nos`; status -> `v_status_22` |
| 22 | m_ldg_contact_nosm | Mapping | runs mapping `m_ldg_contact_nosm`; status -> `v_status_15` |
| 23 | m_ldg_contact_wise | Mapping | runs mapping `m_ldg_contact_wise`; status -> `v_status_2` |
| 24 | m_ldg_supercif_scif | Mapping | runs mapping `m_ldg_supercif_scif`; status -> `v_status_11` |
| 25 | m_ldg_supercif_pembiayaan | Mapping | runs mapping `m_ldg_supercif_pembiayaan`; status -> `v_status_13` |
| 26 | m_ldg_supercif_dpst | Mapping | runs mapping `m_ldg_supercif_dpst`; status -> `v_status_50` |
| 27 | m_ldg_customer_b_smart | Mapping | runs mapping `m_ldg_customer_b_smart`; status -> `v_status_67` |
| 28 | m_ldg_customer_appik | Mapping | runs mapping `m_ldg_customer_appik`; status -> `v_status_74` |
| 29 | m_ldg_customer_byond | Mapping | runs mapping `m_ldg_customer_byond`; status -> `v_status_60` |
| 30 | m_ldg_customer_exa | Mapping | runs mapping `m_ldg_customer_exa`; status -> `v_status_44` |
| 31 | m_ldg_customer_hc | Mapping | runs mapping `m_ldg_customer_hc`; status -> `v_status_37` |
| 32 | m_ldg_customer_jfast | Mapping | runs mapping `m_ldg_customer_jfast`; status -> `v_status_30` |
| 33 | m_ldg_customer_nos | Mapping | runs mapping `m_ldg_customer_nos`; status -> `v_status_23` |
| 34 | m_ldg_customer_nosm | Mapping | runs mapping `m_ldg_customer_nosm`; status -> `v_status_16` |
| 35 | m_ldg_customer_wise | Mapping | runs mapping `m_ldg_customer_wise`; status -> `v_status_3` |
| 36 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `m_ldg_beneficial_core` |
| 37 | m_ldg_pasangan_b_smart | Mapping | runs mapping `m_ldg_pasangan_b_smart`; status -> `v_status_68` |
| 38 | m_ldg_pasangan_appik | Mapping | runs mapping `m_ldg_pasangan_appik`; status -> `v_status_75` |
| 39 | m_ldg_pasangan_byond | Mapping | runs mapping `m_ldg_pasangan_byond`; status -> `v_status_61` |
| 40 | m_ldg_pasangan_exa | Mapping | runs mapping `m_ldg_pasangan_exa`; status -> `v_status_45` |
| 41 | m_ldg_pasangan_hc | Mapping | runs mapping `m_ldg_pasangan_hc`; status -> `v_status_38` |
| 42 | m_ldg_pasangan_jfast | Mapping | runs mapping `m_ldg_pasangan_jfast`; status -> `v_status_31` |
| 43 | m_ldg_pasangan_nos | Mapping | runs mapping `m_ldg_pasangan_nos`; status -> `v_status_24` |
| 44 | m_ldg_pasangan_nosm | Mapping | runs mapping `m_ldg_pasangan_nosm`; status -> `v_status_17` |
| 45 | m_ldg_pasangan_wise | Mapping | runs mapping `m_ldg_pasangan_wise`; status -> `v_status_4` |
| 46 | m_ldg_beneficial_core | Mapping | runs mapping `m_ldg_beneficial_core`; status -> `v_status_51` |
| 47 | m_ldg_pengurus_b_smart | Mapping | runs mapping `m_ldg_pengurus_b_smart`; status -> `v_status_69` |
| 48 | m_ldg_pengurus_appik | Mapping | runs mapping `m_ldg_pengurus_appik`; status -> `v_status_76` |
| 49 | m_ldg_pengurus_byond | Mapping | runs mapping `m_ldg_pengurus_byond`; status -> `v_status_62` |
| 50 | m_ldg_pengurus_exa | Mapping | runs mapping `m_ldg_pengurus_exa`; status -> `v_status_46` |
| 51 | m_ldg_pengurus_hc | Mapping | runs mapping `m_ldg_pengurus_hc`; status -> `v_status_39` |
| 52 | m_ldg_pengurus_jfast | Mapping | runs mapping `m_ldg_pengurus_jfast`; status -> `v_status_32` |
| 53 | m_ldg_pengurus_nos | Mapping | runs mapping `m_ldg_pengurus_nos`; status -> `v_status_25` |
| 54 | m_ldg_pengurus_nosm | Mapping | runs mapping `m_ldg_pengurus_nosm`; status -> `v_status_18` |
| 55 | m_ldg_pengurus_wise | Mapping | runs mapping `m_ldg_pengurus_wise`; status -> `v_status_5` |
| 56 | m_ldg_contact_core | Mapping | runs mapping `m_ldg_contact_core`; status -> `v_status_52` |
| 57 | m_ldg_perusahaan_b_smart | Mapping | runs mapping `m_ldg_perusahaan_b_smart`; status -> `v_status_70` |
| 58 | m_ldg_perusahaan_appik | Mapping | runs mapping `m_ldg_perusahaan_appik`; status -> `v_status_77` |
| 59 | m_ldg_perusahaan_byond | Mapping | runs mapping `m_ldg_perusahaan_byond`; status -> `v_status_63` |
| 60 | m_ldg_perusahaan_exa | Mapping | runs mapping `m_ldg_perusahaan_exa`; status -> `v_status_47` |
| 61 | m_ldg_perusahaan_hc | Mapping | runs mapping `m_ldg_perusahaan_hc`; status -> `v_status_40` |
| 62 | m_ldg_perusahaan_jfast | Mapping | runs mapping `m_ldg_perusahaan_jfast`; status -> `v_status_33` |
| 63 | m_ldg_perusahaan_nos | Mapping | runs mapping `m_ldg_perusahaan_nos`; status -> `v_status_26` |
| 64 | m_ldg_perusahaan_nosm | Mapping | runs mapping `m_ldg_perusahaan_nosm`; status -> `v_status_19` |
| 65 | m_ldg_perusahaan_wise | Mapping | runs mapping `m_ldg_perusahaan_wise`; status -> `v_status_6` |
| 66 | m_ldg_customer_core | Mapping | runs mapping `m_ldg_customer_core`; status -> `v_status_53` |
| 67 | m_ldg_supercif_b_smart | Mapping | runs mapping `m_ldg_supercif_b_smart`; status -> `v_status_71` |
| 68 | m_ldg_supercif_appik | Mapping | runs mapping `m_ldg_supercif_appik`; status -> `v_status_78` |
| 69 | m_ldg_supercif_byond | Mapping | runs mapping `m_ldg_supercif_byond`; status -> `v_status_64` |
| 70 | m_ldg_supercif_exa | Mapping | runs mapping `m_ldg_supercif_exa`; status -> `v_status_48` |
| 71 | m_ldg_supercif_hc | Mapping | runs mapping `m_ldg_supercif_hc`; status -> `v_status_41` |
| 72 | m_ldg_supercif_jfast | Mapping | runs mapping `m_ldg_supercif_jfast`; status -> `v_status_34` |
| 73 | m_ldg_supercif_nos | Mapping | runs mapping `m_ldg_supercif_nos`; status -> `v_status_27` |
| 74 | m_ldg_supercif_nosm | Mapping | runs mapping `m_ldg_supercif_nosm`; status -> `v_status_20` |
| 75 | m_ldg_supercif_wise | Mapping | runs mapping `m_ldg_supercif_wise`; status -> `v_status_7` |
| 76 | m_ldg_pasangan_core | Mapping | runs mapping `m_ldg_pasangan_core`; status -> `v_status_54` |
| 77 | m_ldg_pengurus_core | Mapping | runs mapping `m_ldg_pengurus_core`; status -> `v_status_55` |
| 78 | m_ldg_perusahaan_core | Mapping | runs mapping `m_ldg_perusahaan_core`; status -> `v_status_56` |
| 79 | m_ldg_supercif_core | Mapping | runs mapping `m_ldg_supercif_core`; status -> `v_status_57` |
| 80 | m_ldg_customer_tabungan | Mapping | runs mapping `m_ldg_customer_tabungan`; status -> `v_status_8` |
| 81 | m_ldg_supercif_tabungan | Mapping | runs mapping `m_ldg_supercif_tabungan`; status -> `v_status_9` |
| 82 | at_get_status | Assignment | sets `v_status_all` |
| 83 | m_write_status | Mapping | runs mapping `m_write_status` |
| 84 | End_Event | End | ends the workflow |

### `wf_ldg_pt_dq_mdm_rec`

Page: [workflows/wf_ldg_pt_dq_mdm_rec.md](workflows/wf_ldg_pt_dq_mdm_rec.md). Started by: `wf_recover_supercif`. Application: App_Recover_Data. Findings that name it: "289 workflow variables are declared but never read or written"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_ldg_beneficial_nos`; always -> `m_ldg_beneficial_wise`; always -> `m_ldg_customer_scif` |
| 3 | m_ldg_beneficial_nos | Mapping | runs mapping `m_ldg_beneficial_nos`; status -> `v_status_21` |
| 4 | m_ldg_beneficial_wise | Mapping | runs mapping `m_ldg_beneficial_wise`; status -> `v_status_1` |
| 5 | m_ldg_customer_scif | Mapping | runs mapping `m_ldg_customer_scif`; status -> `v_status_10` |
| 6 | m_ldg_contact_nos | Mapping | runs mapping `m_ldg_contact_nos`; status -> `v_status_22` |
| 7 | m_ldg_contact_wise | Mapping | runs mapping `m_ldg_contact_wise`; status -> `v_status_2` |
| 8 | m_ldg_supercif_scif | Mapping | runs mapping `m_ldg_supercif_scif`; status -> `v_status_11` |
| 9 | m_ldg_customer_nos | Mapping | runs mapping `m_ldg_customer_nos`; status -> `v_status_23` |
| 10 | m_ldg_customer_wise | Mapping | runs mapping `m_ldg_customer_wise`; status -> `v_status_3` |
| 11 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `m_ldg_beneficial_core` |
| 12 | m_ldg_pasangan_nos | Mapping | runs mapping `m_ldg_pasangan_nos`; status -> `v_status_24` |
| 13 | m_ldg_pasangan_wise | Mapping | runs mapping `m_ldg_pasangan_wise`; status -> `v_status_4` |
| 14 | m_ldg_beneficial_core | Mapping | runs mapping `m_ldg_beneficial_core`; status -> `v_status_51` |
| 15 | m_ldg_pengurus_nos | Mapping | runs mapping `m_ldg_pengurus_nos`; status -> `v_status_25` |
| 16 | m_ldg_pengurus_wise | Mapping | runs mapping `m_ldg_pengurus_wise`; status -> `v_status_5` |
| 17 | m_ldg_contact_core | Mapping | runs mapping `m_ldg_contact_core`; status -> `v_status_52` |
| 18 | m_ldg_perusahaan_nos | Mapping | runs mapping `m_ldg_perusahaan_nos`; status -> `v_status_26` |
| 19 | m_ldg_perusahaan_wise | Mapping | runs mapping `m_ldg_perusahaan_wise`; status -> `v_status_6` |
| 20 | m_ldg_customer_core | Mapping | runs mapping `m_ldg_customer_core`; status -> `v_status_53` |
| 21 | m_ldg_supercif_nos | Mapping | runs mapping `m_ldg_supercif_nos`; status -> `v_status_27` |
| 22 | m_ldg_supercif_wise | Mapping | runs mapping `m_ldg_supercif_wise`; status -> `v_status_7` |
| 23 | m_ldg_pasangan_core | Mapping | runs mapping `m_ldg_pasangan_core`; status -> `v_status_54` |
| 24 | m_ldg_pengurus_core | Mapping | runs mapping `m_ldg_pengurus_core`; status -> `v_status_55` |
| 25 | m_ldg_perusahaan_core | Mapping | runs mapping `m_ldg_perusahaan_core`; status -> `v_status_56` |
| 26 | m_ldg_supercif_core | Mapping | runs mapping `m_ldg_supercif_core`; status -> `v_status_57` |
| 27 | End_Event | End | ends the workflow |

### `wf_main`

Page: [workflows/wf_main.md](workflows/wf_main.md). Started by: (no workflow starts it). Application: **none**. Findings that name it: "Plaintext password stored in workflow variable"; "The main workflow runs its stages one after another"; "Batch orchestration runs as the domain Administrator account"; "Environment markers are inconsistent (workflows point at more than one environment)"; "Workflows that are not part of any application (cannot be deployed/started by infacmd wfs)"; "infacmd calls name an application or a workflow that is not in this export"; "Early stages have no shared data but still run in sequence"; "289 workflow variables are declared but never read or written"; "A command asks for more output than the task captures"; "Recovery is not enabled on 16 of 49 workflows"; "Status is exchanged through log files in hard-coded OS paths"; "Workflow status is read and written by launching a full mapping each time".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | ct_run_clone_dwh | Command | starts workflow `wf_clone_dwh_dev` (**not defined here**) |
| 3 | Exclusive_Gateway10 | ExclusiveGateway | decides: default: `$var:v_exit_code=0` -> `m_get_wf_clone_dwh_dev_status`; `$var:v_exit_code<>0` -> `ct_get_info` |
| 4 | m_get_wf_clone_dwh_dev_status | Mapping | runs mapping `m_get_wf_status` |
| 5 | ct_get_info | Command | `head -n 1 /app/wf_log/wf_clone_dwh_dev.log \| cut -c1-4000` |
| 6 | at_status_clone_dwh_dev | Assignment | sets `v_at_status_clone_dwh_dev` |
| 7 | m_write_status | Mapping | runs mapping `m_write_status` |
| 8 | Exclusive_Gateway5 | ExclusiveGateway | decides: `$var:v_at_status_clone_dwh_dev=0` -> `ct_failed_clone_dwh_dev`; default: `$var:v_at_status_clone_dwh_dev=1` -> `ct_run_ref_mdm_dq` |
| 9 | Terminate_Event | End | ends the workflow as **terminated** |
| 10 | ct_failed_clone_dwh_dev | Command | `echo "wf_clone_dwh_dev FAILED" > /home/infadq_bsi/status_wf/wf_clone_dwh_dev.log` |
| 11 | ct_run_ref_mdm_dq | Command | starts workflow `wf_ref_mdm_dq` |
| 12 | Terminate_Event_Clone_Dwh_Dev | End | ends the workflow as **terminated** |
| 13 | ct_run_wf_customer | Command | starts workflow `wf_customer` |
| 14 | m_get_wf_customer_status | Mapping | runs mapping `m_get_wf_status` |
| 15 | at_status_wf_customer | Assignment | sets `v_at_status_wf_customer` |
| 16 | Exclusive_Gateway9 | ExclusiveGateway | decides: default: `$var:v_at_status_wf_customer=1` -> `ct_run_wf_core_banking`; `$var:v_at_status_wf_customer=0` -> `ct_failed_wf_customer` |
| 17 | ct_run_wf_core_banking | Command | starts workflow `wf_core_banking` |
| 18 | ct_failed_wf_customer | Command | `echo "wf_customer FAILED" > /home/infadq_bsi/status_wf/wf_customer.log` |
| 19 | m_get_wf_core_banking_status | Mapping | runs mapping `m_get_wf_status` |
| 20 | Terminate_Event_Customer | End | ends the workflow as **terminated** |
| 21 | at_status_core_banking | Assignment | sets `v_at_status_core_banking` |
| 22 | Exclusive_Gateway6 | ExclusiveGateway | decides: default: `$var:v_at_status_core_banking=1` -> `Inclusive_Gateway`; `$var:v_at_status_core_banking=0` -> `ct_failed_core_banking` |
| 23 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `ct_run_wise`; always -> `ct_run_nos_cicil_emas`; always -> `ct_run_nos_gadai`; always -> `ct_run_nos_prapen`; always -> `ct_run_nos_migol`; always -> `ct_run_nos_migol_top_up`; always -> `ct_run_nos_sla_realtime`; always -> `ct_run_nos_medina`; always -> `ct_run_hc_asscend`; always -> `ct_run_hc_fcos`; always -> `ct_run_appik`; always -> `ct_run_byond`; always -> `ct_run_bsi_smart`; always -> `ct_run_exa`; always -> `ct_run_jfast` |
| 24 | ct_failed_core_banking | Command | `echo "wf_core_banking FAILED" > /home/infadq_bsi/status_wf/wf_core_banking.log` |
| 25 | ct_run_wise | Command | starts workflow `wf_source_wise` |
| 26 | ct_run_nos_cicil_emas | Command | starts workflow `wf_source_nos_cicil_emas` |
| 27 | ct_run_nos_gadai | Command | starts workflow `wf_source_nos_gadai` |
| 28 | ct_run_nos_prapen | Command | starts workflow `wf_source_nos_prapen` |
| 29 | ct_run_nos_migol | Command | starts workflow `wf_source_nos_migol` |
| 30 | ct_run_nos_migol_top_up | Command | starts workflow `wf_source_nos_migol_top_up` |
| 31 | ct_run_nos_sla_realtime | Command | starts workflow `wf_source_nos_sla_realtime` |
| 32 | ct_run_nos_medina | Command | starts workflow `wf_source_nos_medina` |
| 33 | ct_run_hc_asscend | Command | starts workflow `wf_source_hc_asscend` |
| 34 | ct_run_hc_fcos | Command | starts workflow `wf_source_fcos` |
| 35 | ct_run_appik | Command | starts workflow `wf_source_appik` |
| 36 | ct_run_byond | Command | starts workflow `wf_source_byond` |
| 37 | ct_run_bsi_smart | Command | starts workflow `wf_source_bsi_smart` |
| 38 | ct_run_exa | Command | starts workflow `wf_source_exa` |
| 39 | ct_run_jfast | Command | starts workflow `wf_source_jfast` |
| 40 | Terminate_Event_Core_Banking | End | ends the workflow as **terminated** |
| 41 | m_get_wf_wise_status | Mapping | runs mapping `m_get_wf_status` |
| 42 | m_get_wf_nos_cicil_emas_status | Mapping | runs mapping `m_get_wf_status` |
| 43 | m_get_wf_nos_gadai_status | Mapping | runs mapping `m_get_wf_status` |
| 44 | m_get_wf_nos_prapen_status | Mapping | runs mapping `m_get_wf_status` |
| 45 | m_get_wf_nos_migol_status | Mapping | runs mapping `m_get_wf_status` |
| 46 | m_get_wf_nos_migol_top_up_status | Mapping | runs mapping `m_get_wf_status` |
| 47 | m_get_wf_nos_sla_realtime_status | Mapping | runs mapping `m_get_wf_status` |
| 48 | m_get_wf_nos_medina_status | Mapping | runs mapping `m_get_wf_status` |
| 49 | m_get_wf_hc_asscend_status | Mapping | runs mapping `m_get_wf_status` |
| 50 | m_get_wf_hc_fcos_status | Mapping | runs mapping `m_get_wf_status` |
| 51 | m_get_wf_appik_status | Mapping | runs mapping `m_get_wf_status` |
| 52 | m_get_wf_byond_status | Mapping | runs mapping `m_get_wf_status` |
| 53 | m_get_wf_bsi_smart_status | Mapping | runs mapping `m_get_wf_status` |
| 54 | m_get_wf_exa_status | Mapping | runs mapping `m_get_wf_status` |
| 55 | m_get_wf_jfast_status | Mapping | runs mapping `m_get_wf_status` |
| 56 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `at_status_surr` |
| 57 | at_status_surr | Assignment | sets `v_at_status_surr` |
| 58 | Exclusive_Gateway2 | ExclusiveGateway | decides: `$var:v_at_status_surr=0` -> `ct_failed_surr`; default: `$var:v_at_status_surr=1` -> `ct_data_cleansing` |
| 59 | ct_failed_surr | Command | `echo "wf_main FAILED" > /home/infadq_bsi/status_wf/wf_main.log` |
| 60 | ct_data_cleansing | Command | starts workflow `wf_data_cleansing` |
| 61 | Terminate_Event_Surr | End | ends the workflow as **terminated** |
| 62 | m_get_wf_data_cleansing_status | Mapping | runs mapping `m_get_wf_status` |
| 63 | at_status_dq | Assignment | sets `v_at_status_dq` |
| 64 | Exclusive_Gateway3 | ExclusiveGateway | decides: default: `$var:v_at_status_dq=1` -> `ct_cust_all`; `$var:v_at_status_dq=0` -> `ct_failed_dq` |
| 65 | ct_cust_all | Command | starts workflow `wf_cust_all_to_ldg` |
| 66 | ct_failed_dq | Command | `echo "wf_data_cleansing FAILED" > /home/infadq_bsi/status_wf/wf_data_cleansing.log` |
| 67 | m_get_wf_cust_all_to_ldg_status | Mapping | runs mapping `m_get_wf_status` |
| 68 | Terminate_Event_Dq | End | ends the workflow as **terminated** |
| 69 | at_status_cust_all | Assignment | sets `v_at_status_cust_all` |
| 70 | Exclusive_Gateway4 | ExclusiveGateway | decides: default: `$var:v_at_status_cust_all=1` -> `ct_ldg_dq_mdm`; `$var:v_at_status_cust_all=0` -> `ct_failed_custall` |
| 71 | ct_ldg_dq_mdm | Command | starts workflow `wf_ldg_pt_dq_mdm` |
| 72 | ct_failed_custall | Command | `echo "wf_cust_all_to_ldg FAILED" > /home/infadq_bsi/status_wf/wf_cust_all_to_ldg.log` |
| 73 | m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| 74 | Terminate_Event_Custall | End | ends the workflow as **terminated** |
| 75 | at_status_dq_mdm | Assignment | sets `v_at_status_ldg_dq_mdm` |
| 76 | Exclusive_Gateway7 | ExclusiveGateway | decides: `$var:v_at_status_ldg_dq_mdm=0` -> `ct_failed_dq_mdm`; default: `$var:v_at_status_ldg_dq_mdm=1` -> `Inclusive_Gateway1` |
| 77 | ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| 78 | Inclusive_Gateway1 | ParallelAndGateway | runs in parallel: always -> `ct_profiling_n_table_analisa`; default: always -> `ct_run_job_mdm` |
| 79 | Terminate_Event_Ldg_dq_mdm | End | ends the workflow as **terminated** |
| 80 | ct_profiling_n_table_analisa | Command | starts workflow `wf_profiling` |
| 81 | ct_run_job_mdm | Command | starts workflow `wf_run_job_mdm` |
| 82 | Exclusive_Gateway11 | ExclusiveGateway | decides: always -> `End_Event` |
| 83 | m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| 84 | End_Event | End | ends the workflow |
| 85 | ct_profiling_customer360 | Command | `/app/Informatica/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -pd *** -msn ${var:v...` |

### `wf_main_independent`

Page: [workflows/wf_main_independent.md](workflows/wf_main_independent.md). Started by: (no workflow starts it). Application: App_Main_Independent. Findings that name it: "infacmd calls name an application or a workflow that is not in this export"; "289 workflow variables are declared but never read or written"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `ct_run_wise`; always -> `ct_run_nos_cicil_emas`; always -> `ct_run_nos_gadai`; always -> `ct_run_nos_prapen`; always -> `ct_run_nos_migol`; always -> `ct_run_nos_migol_top_up`; always -> `ct_run_nos_sla_realtime`; always -> `ct_run_nos_medina`; always -> `ct_run_hc_asscend`; always -> `ct_run_hc_fcos`; always -> `ct_run_appik`; always -> `ct_run_byond`; always -> `ct_run_bsi_smart`; always -> `ct_run_exa`; always -> `ct_run_jfast` |
| 3 | ct_run_wise | Command | starts workflow `wf_source_wise` |
| 4 | ct_run_nos_cicil_emas | Command | starts workflow `wf_source_nos_cicil_emas` |
| 5 | ct_run_nos_gadai | Command | starts workflow `wf_source_nos_gadai` |
| 6 | ct_run_nos_prapen | Command | starts workflow `wf_source_nos_prapen` |
| 7 | ct_run_nos_migol | Command | starts workflow `wf_source_nos_migol` |
| 8 | ct_run_nos_migol_top_up | Command | starts workflow `wf_source_nos_migol_top_up` |
| 9 | ct_run_nos_sla_realtime | Command | starts workflow `wf_source_nos_sla_realtime` |
| 10 | ct_run_nos_medina | Command | starts workflow `wf_source_nos_medina` |
| 11 | ct_run_hc_asscend | Command | starts workflow `wf_source_hc_asscend` |
| 12 | ct_run_hc_fcos | Command | starts workflow `wf_source_fcos` |
| 13 | ct_run_appik | Command | starts workflow `wf_source_appik` |
| 14 | ct_run_byond | Command | starts workflow `wf_source_byond` |
| 15 | ct_run_bsi_smart | Command | starts workflow `wf_source_bsi_smart` |
| 16 | ct_run_exa | Command | starts workflow `wf_source_exa` |
| 17 | ct_run_jfast | Command | starts workflow `wf_source_jfast` |
| 18 | m_get_wf_wise_status | Mapping | runs mapping `m_get_wf_status` |
| 19 | m_get_wf_nos_cicil_emas_status | Mapping | runs mapping `m_get_wf_status` |
| 20 | m_get_wf_nos_gadai_status | Mapping | runs mapping `m_get_wf_status` |
| 21 | m_get_wf_nos_prapen_status | Mapping | runs mapping `m_get_wf_status` |
| 22 | m_get_wf_nos_migol_status | Mapping | runs mapping `m_get_wf_status` |
| 23 | m_get_wf_nos_migol_top_up_status | Mapping | runs mapping `m_get_wf_status` |
| 24 | m_get_wf_nos_sla_realtime_status | Mapping | runs mapping `m_get_wf_status` |
| 25 | m_get_wf_nos_medina_status | Mapping | runs mapping `m_get_wf_status` |
| 26 | m_get_wf_hc_asscend_status | Mapping | runs mapping `m_get_wf_status` |
| 27 | m_get_wf_hc_fcos_status | Mapping | runs mapping `m_get_wf_status` |
| 28 | m_get_wf_appik_status | Mapping | runs mapping `m_get_wf_status` |
| 29 | m_get_wf_byond_status | Mapping | runs mapping `m_get_wf_status` |
| 30 | m_get_wf_bsi_smart_status | Mapping | runs mapping `m_get_wf_status` |
| 31 | m_get_wf_exa_status | Mapping | runs mapping `m_get_wf_status` |
| 32 | m_get_wf_jfast_status | Mapping | runs mapping `m_get_wf_status` |
| 33 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `at_status_surr` |
| 34 | at_status_surr | Assignment | sets `v_at_status_surr` |
| 35 | Exclusive_Gateway2 | ExclusiveGateway | decides: `$var:v_at_status_surr=0` -> `ct_failed_surr`; default: `$var:v_at_status_surr=1` -> `ct_hist_surrounding` |
| 36 | ct_failed_surr | Command | `echo "wf_main FAILED" > /home/infadq_bsi/status_wf/wf_main.log` |
| 37 | ct_hist_surrounding | Command | starts workflow `wf_hist_surrounding` |
| 38 | Terminate_Event_Surr | End | ends the workflow as **terminated** |
| 39 | ct_data_cleansing | Command | starts workflow `wf_data_cleansing` |
| 40 | m_get_wf_data_cleansing_status | Mapping | runs mapping `m_get_wf_status` |
| 41 | at_status_dq | Assignment | sets `v_at_status_dq` |
| 42 | Exclusive_Gateway3 | ExclusiveGateway | decides: default: `$var:v_at_status_dq=1` -> `ct_cust_all`; `$var:v_at_status_dq=0` -> `ct_failed_dq` |
| 43 | ct_cust_all | Command | starts workflow `wf_cust_all_to_ldg` |
| 44 | ct_failed_dq | Command | `echo "wf_data_cleansing FAILED" > /home/infadq_bsi/status_wf/wf_data_cleansing.log` |
| 45 | m_get_wf_cust_all_to_ldg_status | Mapping | runs mapping `m_get_wf_status` |
| 46 | Terminate_Event_Dq | End | ends the workflow as **terminated** |
| 47 | at_status_cust_all | Assignment | sets `v_at_status_cust_all` |
| 48 | Exclusive_Gateway4 | ExclusiveGateway | decides: default: `$var:v_at_status_cust_all=1` -> `ct_ldg_dq_mdm`; `$var:v_at_status_cust_all=0` -> `ct_failed_custall` |
| 49 | ct_ldg_dq_mdm | Command | starts workflow `wf_ldg_pt_dq_mdm` |
| 50 | ct_failed_custall | Command | `echo "wf_cust_all_to_ldg FAILED" > /home/infadq_bsi/status_wf/wf_cust_all_to_ldg.log` |
| 51 | m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| 52 | Terminate_Event_Custall | End | ends the workflow as **terminated** |
| 53 | at_status_dq_mdm | Assignment | sets `v_at_status_ldg_dq_mdm` |
| 54 | Exclusive_Gateway7 | ExclusiveGateway | decides: `$var:v_at_status_ldg_dq_mdm=0` -> `ct_failed_dq_mdm`; default: `$var:v_at_status_ldg_dq_mdm=1` -> `Inclusive_Gateway1` |
| 55 | ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| 56 | Inclusive_Gateway1 | ParallelAndGateway | runs in parallel: always -> `ct_profiling_n_table_analisa`; default: always -> `ct_run_job_mdm` |
| 57 | Terminate_Event_Ldg_dq_mdm | End | ends the workflow as **terminated** |
| 58 | ct_profiling_n_table_analisa | Command | starts workflow `wf_profiling` |
| 59 | ct_run_job_mdm | Command | starts workflow `wf_run_job_mdm` |
| 60 | Exclusive_Gateway11 | ExclusiveGateway | decides: always -> `End_Event` |
| 61 | m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| 62 | End_Event | End | ends the workflow |
| 63 | ct_profiling_customer360 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |

### `wf_main_pll`

Page: [workflows/wf_main_pll.md](workflows/wf_main_pll.md). Started by: (no workflow starts it). Application: App_Main_Process. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_cek_status_dwh_repl | Mapping | runs mapping `m_cek_status_dwh_repl` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_jumlah=2` -> `ct_pause_sch_run_wf_main`; `$var:v_jumlah<>2` -> `m_write_status` |
| 4 | ct_pause_sch_run_wf_main | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 5 | m_write_status | Mapping | runs mapping `m_write_status` |
| 6 | ct_hist_surrounding | Command | starts workflow `wf_hist_surrounding` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_data_cleansing | Command | starts workflow `wf_data_cleansing` |
| 9 | m_get_wf_data_cleansing_status | Mapping | runs mapping `m_get_wf_status` |
| 10 | at_status_dq | Assignment | sets `v_at_status_dq` |
| 11 | Exclusive_Gateway3 | ExclusiveGateway | decides: default: `$var:v_at_status_dq=1` -> `ct_cust_all`; `$var:v_at_status_dq=0` -> `ct_failed_dq` |
| 12 | ct_cust_all | Command | starts workflow `wf_cust_all_to_ldg` |
| 13 | ct_failed_dq | Command | `echo "wf_data_cleansing FAILED" > /home/infadq_bsi/status_wf/wf_data_cleansing.log` |
| 14 | m_get_wf_cust_all_to_ldg_status | Mapping | runs mapping `m_get_wf_status` |
| 15 | Terminate_Event_Dq | End | ends the workflow as **terminated** |
| 16 | at_status_cust_all | Assignment | sets `v_at_status_cust_all` |
| 17 | Exclusive_Gateway4 | ExclusiveGateway | decides: default: `$var:v_at_status_cust_all=1` -> `ct_ldg_dq_mdm`; `$var:v_at_status_cust_all=0` -> `ct_failed_custall` |
| 18 | ct_ldg_dq_mdm | Command | starts workflow `wf_ldg_pt_dq_mdm` |
| 19 | ct_failed_custall | Command | `echo "wf_cust_all_to_ldg FAILED" > /home/infadq_bsi/status_wf/wf_cust_all_to_ldg.log` |
| 20 | m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| 21 | Terminate_Event_Custall | End | ends the workflow as **terminated** |
| 22 | at_status_dq_mdm | Assignment | sets `v_at_status_ldg_dq_mdm` |
| 23 | Exclusive_Gateway7 | ExclusiveGateway | decides: `$var:v_at_status_ldg_dq_mdm=0` -> `ct_failed_dq_mdm`; default: `$var:v_at_status_ldg_dq_mdm=1` -> `Inclusive_Gateway` |
| 24 | ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| 25 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: always -> `ct_profiling_n_table_analisa`; default: always -> `ct_run_job_mdm` |
| 26 | Terminate_Event_Ldg_dq_mdm | End | ends the workflow as **terminated** |
| 27 | ct_profiling_n_table_analisa | Command | starts workflow `wf_profiling` |
| 28 | ct_run_job_mdm | Command | starts workflow `wf_run_job_mdm` |
| 29 | Exclusive_Gateway8 | ExclusiveGateway | decides: always -> `End_Event` |
| 30 | m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| 31 | End_Event | End | ends the workflow |
| 32 | ct_profiling_customer360 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |

### `wf_main_pll_cleansing`

Page: [workflows/wf_main_pll_cleansing.md](workflows/wf_main_pll_cleansing.md). Started by: (no workflow starts it). Application: App_Main_Process. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | ct_data_cleansing | Command | starts workflow `wf_data_cleansing` |
| 3 | m_get_wf_data_cleansing_status | Mapping | runs mapping `m_get_wf_status` |
| 4 | at_status_dq | Assignment | sets `v_at_status_dq` |
| 5 | Exclusive_Gateway3 | ExclusiveGateway | decides: default: `$var:v_at_status_dq=1` -> `ct_cust_all`; `$var:v_at_status_dq=0` -> `ct_failed_dq` |
| 6 | ct_cust_all | Command | starts workflow `wf_cust_all_to_ldg` |
| 7 | ct_failed_dq | Command | `echo "wf_data_cleansing FAILED" > /home/infadq_bsi/status_wf/wf_data_cleansing.log` |
| 8 | m_get_wf_cust_all_to_ldg_status | Mapping | runs mapping `m_get_wf_status` |
| 9 | Terminate_Event_Dq | End | ends the workflow as **terminated** |
| 10 | at_status_cust_all | Assignment | sets `v_at_status_cust_all` |
| 11 | Exclusive_Gateway4 | ExclusiveGateway | decides: default: `$var:v_at_status_cust_all=1` -> `ct_ldg_dq_mdm`; `$var:v_at_status_cust_all=0` -> `ct_failed_custall` |
| 12 | ct_ldg_dq_mdm | Command | starts workflow `wf_ldg_pt_dq_mdm` |
| 13 | ct_failed_custall | Command | `echo "wf_cust_all_to_ldg FAILED" > /home/infadq_bsi/status_wf/wf_cust_all_to_ldg.log` |
| 14 | m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| 15 | Terminate_Event_Custall | End | ends the workflow as **terminated** |
| 16 | at_status_dq_mdm | Assignment | sets `v_at_status_ldg_dq_mdm` |
| 17 | Exclusive_Gateway7 | ExclusiveGateway | decides: `$var:v_at_status_ldg_dq_mdm=0` -> `ct_failed_dq_mdm`; default: `$var:v_at_status_ldg_dq_mdm=1` -> `ct_run_job_mdm` |
| 18 | ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| 19 | ct_run_job_mdm | Command | starts workflow `wf_run_job_mdm` |
| 20 | Terminate_Event_Ldg_dq_mdm | End | ends the workflow as **terminated** |
| 21 | m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| 22 | ct_profiling_customer360 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 23 | End_Event | End | ends the workflow |

### `wf_main_pll_customer_all`

Page: [workflows/wf_main_pll_customer_all.md](workflows/wf_main_pll_customer_all.md). Started by: (no workflow starts it). Application: App_Main_Process. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | ct_cust_all | Command | starts workflow `wf_cust_all_to_ldg` |
| 3 | m_get_wf_cust_all_to_ldg_status | Mapping | runs mapping `m_get_wf_status` |
| 4 | at_status_cust_all | Assignment | sets `v_at_status_cust_all` |
| 5 | Exclusive_Gateway4 | ExclusiveGateway | decides: default: `$var:v_at_status_cust_all=1` -> `ct_ldg_dq_mdm`; `$var:v_at_status_cust_all=0` -> `ct_failed_custall` |
| 6 | ct_ldg_dq_mdm | Command | starts workflow `wf_ldg_pt_dq_mdm` |
| 7 | ct_failed_custall | Command | `echo "wf_cust_all_to_ldg FAILED" > /home/infadq_bsi/status_wf/wf_cust_all_to_ldg.log` |
| 8 | m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| 9 | Terminate_Event_Custall | End | ends the workflow as **terminated** |
| 10 | at_status_dq_mdm | Assignment | sets `v_at_status_ldg_dq_mdm` |
| 11 | Exclusive_Gateway7 | ExclusiveGateway | decides: `$var:v_at_status_ldg_dq_mdm=0` -> `ct_failed_dq_mdm`; default: `$var:v_at_status_ldg_dq_mdm=1` -> `ct_run_job_mdm` |
| 12 | ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| 13 | ct_run_job_mdm | Command | starts workflow `wf_run_job_mdm` |
| 14 | Terminate_Event_Ldg_dq_mdm | End | ends the workflow as **terminated** |
| 15 | m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| 16 | ct_profiling_customer360 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 17 | End_Event | End | ends the workflow |

### `wf_main_pll_ldq_dq_mdm`

Page: [workflows/wf_main_pll_ldq_dq_mdm.md](workflows/wf_main_pll_ldq_dq_mdm.md). Started by: (no workflow starts it). Application: App_Main_Process. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | ct_ldg_dq_mdm | Command | starts workflow `wf_ldg_pt_dq_mdm` |
| 3 | m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| 4 | at_status_dq_mdm | Assignment | sets `v_at_status_ldg_dq_mdm` |
| 5 | Exclusive_Gateway7 | ExclusiveGateway | decides: `$var:v_at_status_ldg_dq_mdm=0` -> `ct_failed_dq_mdm`; default: `$var:v_at_status_ldg_dq_mdm=1` -> `ct_run_job_mdm` |
| 6 | ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| 7 | ct_run_job_mdm | Command | starts workflow `wf_run_job_mdm` |
| 8 | Terminate_Event_Ldg_dq_mdm | End | ends the workflow as **terminated** |
| 9 | m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| 10 | ct_profiling_customer360 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 11 | End_Event | End | ends the workflow |

### `wf_main_pll_run_job_mdm`

Page: [workflows/wf_main_pll_run_job_mdm.md](workflows/wf_main_pll_run_job_mdm.md). Started by: (no workflow starts it). Application: App_Main_Process. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | ct_run_job_mdm | Command | starts workflow `wf_run_job_mdm` |
| 3 | m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| 4 | ct_profiling_customer360 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 5 | End_Event | End | ends the workflow |

### `wf_p_clone_account_short`

Page: [workflows/wf_p_clone_account_short.md](workflows/wf_p_clone_account_short.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status1` |
| 4 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_account_short1`; `$var:v_status_clone=0` -> `ct_pause_sch_clone_account_short` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_pause_sch_clone_account_short1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 9 | ct_pause_sch_clone_account_short | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 10 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 11 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 12 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 13 | m_ds_account_short | Mapping | runs mapping `m_ds_account_short`; status -> `v_mapping_status` |
| 14 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 15 | Assignment_Task | Assignment | sets `v_status` |
| 16 | m_write_status | Mapping | runs mapping `m_write_status` |
| 17 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 18 | End_Event | End | ends the workflow |

### `wf_p_clone_az_account_n`

Page: [workflows/wf_p_clone_az_account_n.md](workflows/wf_p_clone_az_account_n.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status1` |
| 4 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_az_account_n1`; `$var:v_status_clone=0` -> `ct_pause_sch_clone_az_account_n` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_pause_sch_clone_az_account_n1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 9 | ct_pause_sch_clone_az_account_n | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 10 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 11 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 12 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 13 | m_ds_az_account_n | Mapping | runs mapping `m_ds_az_account_n`; status -> `v_mapping_status` |
| 14 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 15 | Assignment_Task | Assignment | sets `v_status` |
| 16 | m_write_status | Mapping | runs mapping `m_write_status` |
| 17 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 18 | End_Event | End | ends the workflow |

### `wf_p_clone_cif_dup`

Page: [workflows/wf_p_clone_cif_dup.md](workflows/wf_p_clone_cif_dup.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_ds_cif_dup_exists | Mapping | runs mapping `m_ds_cif_dup_exists` |
| 3 | Exclusive_Gateway2 | ExclusiveGateway | decides: default: `$var:v_status_cif_dup=0` -> `m_job_log_customer_status`; `$var:v_status_cif_dup=1` -> `m_write_status1` |
| 4 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status2` |
| 7 | Terminate_Event2 | End | ends the workflow as **terminated** |
| 8 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 9 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 10 | Exclusive_Gateway1 | ExclusiveGateway | decides: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_p_cif_dup`; default: `$var:v_status_clone=0` -> `ct_pause_sch_clone_p_cif_dup_1` |
| 11 | Terminate_Event | End | ends the workflow as **terminated** |
| 12 | ct_pause_sch_clone_p_cif_dup | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 13 | ct_pause_sch_clone_p_cif_dup_1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 14 | m_write_status3 | Mapping | runs mapping `m_write_status` |
| 15 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 16 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 17 | m_ds_cif_dup | Mapping | runs mapping `m_ds_cif_dup`; status -> `v_mapping_status` |
| 18 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 19 | Assignment_Task | Assignment | sets `v_status` |
| 20 | m_write_status | Mapping | runs mapping `m_write_status` |
| 21 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 22 | End_Event | End | ends the workflow |

### `wf_p_clone_customer`

Page: [workflows/wf_p_clone_customer.md](workflows/wf_p_clone_customer.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status1` |
| 4 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway1 | ExclusiveGateway | decides: `$var:v_status_clone=0` -> `ct_pause_sch_clone_customer`; default: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_customer1` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_pause_sch_clone_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 9 | ct_pause_sch_clone_customer1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 10 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 11 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 12 | m_ds_customer_master_part | Mapping | runs mapping `m_ds_customer_master_part`; status -> `v_mapping_status` |
| 13 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 14 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 15 | Assignment_Task | Assignment | sets `v_status` |
| 16 | m_write_status | Mapping | runs mapping `m_write_status` |
| 17 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 18 | End_Event | End | ends the workflow |

### `wf_p_clone_customer_ben_owner`

Page: [workflows/wf_p_clone_customer_ben_owner.md](workflows/wf_p_clone_customer_ben_owner.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status1` |
| 4 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_cust_ben_owner1`; `$var:v_status_clone=0` -> `ct_pause_sch_clone_cust_ben_owner` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_pause_sch_clone_cust_ben_owner1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 9 | ct_pause_sch_clone_cust_ben_owner | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 10 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 11 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 12 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 13 | m_ds_customer_ben_owner | Mapping | runs mapping `m_ds_customer_ben_owner`; status -> `v_mapping_status` |
| 14 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 15 | Assignment_Task | Assignment | sets `v_status` |
| 16 | m_write_status | Mapping | runs mapping `m_write_status` |
| 17 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 18 | End_Event | End | ends the workflow |

### `wf_p_clone_customer_board`

Page: [workflows/wf_p_clone_customer_board.md](workflows/wf_p_clone_customer_board.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status1` |
| 4 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_cust_board1`; `$var:v_status_clone=0` -> `ct_pause_sch_clone_cust_board` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_pause_sch_clone_cust_board1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 9 | ct_pause_sch_clone_cust_board | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 10 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 11 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 12 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 13 | m_ds_customer_board | Mapping | runs mapping `m_ds_customer_board`; status -> `v_mapping_status` |
| 14 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 15 | Assignment_Task | Assignment | sets `v_status` |
| 16 | m_write_status | Mapping | runs mapping `m_write_status` |
| 17 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 18 | End_Event | End | ends the workflow |

### `wf_p_clone_customer_partner`

Page: [workflows/wf_p_clone_customer_partner.md](workflows/wf_p_clone_customer_partner.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status1` |
| 4 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_cust_partner1`; `$var:v_status_clone=0` -> `ct_pause_sch_clone_cust_partner` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_pause_sch_clone_cust_partner1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 9 | ct_pause_sch_clone_cust_partner | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 10 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 11 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 12 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 13 | m_ds_customer_partner | Mapping | runs mapping `m_ds_customer_partner`; status -> `v_mapping_status` |
| 14 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 15 | Assignment_Task | Assignment | sets `v_status` |
| 16 | m_write_status | Mapping | runs mapping `m_write_status` |
| 17 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 18 | End_Event | End | ends the workflow |

### `wf_p_clone_ld_loans_deposits_n`

Page: [workflows/wf_p_clone_ld_loans_deposits_n.md](workflows/wf_p_clone_ld_loans_deposits_n.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_dwh=1` -> `m_clone_status`; `$var:v_status_dwh=0` -> `m_write_status1` |
| 4 | m_clone_status | Mapping | runs mapping `m_clone_status` |
| 5 | m_write_status1 | Mapping | runs mapping `m_write_status` |
| 6 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_clone<>0` -> `ct_pause_sch_clone_loan_deposit1`; `$var:v_status_clone=0` -> `ct_pause_sch_clone_loan_deposit` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | ct_pause_sch_clone_loan_deposit1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 9 | ct_pause_sch_clone_loan_deposit | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 10 | m_write_status2 | Mapping | runs mapping `m_write_status` |
| 11 | m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| 12 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 13 | m_ds_ld_loans_deposits_n | Mapping | runs mapping `m_ds_ld_loans_deposits_n`; status -> `v_mapping_status` |
| 14 | m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| 15 | Assignment_Task | Assignment | sets `v_status` |
| 16 | m_write_status | Mapping | runs mapping `m_write_status` |
| 17 | ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 18 | End_Event | End | ends the workflow |

### `wf_profiling`

Page: [workflows/wf_profiling.md](workflows/wf_profiling.md). Started by: `wf_main`, `wf_main_independent`, `wf_main_pll`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_prf_appel`; always -> `m_prf_bsi_smart`; always -> `m_prf_byond`; always -> `m_prf_core_banking`; always -> `m_prf_exa`; always -> `m_prf_hc_asscend`; always -> `m_prf_hc_fcos`; always -> `m_prf_jfast` |
| 3 | m_prf_appel | Mapping | runs mapping `m_prf_appel` |
| 4 | m_prf_bsi_smart | Mapping | runs mapping `m_prf_bsi_smart` |
| 5 | m_prf_byond | Mapping | runs mapping `m_prf_byond` |
| 6 | m_prf_core_banking | Mapping | runs mapping `m_prf_core_banking` |
| 7 | m_prf_exa | Mapping | runs mapping `m_prf_exa` |
| 8 | m_prf_hc_asscend | Mapping | runs mapping `m_prf_hc_asscend` |
| 9 | m_prf_hc_fcos | Mapping | runs mapping `m_prf_hc_fcos` |
| 10 | m_prf_jfast | Mapping | runs mapping `m_prf_jfast` |
| 11 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `Inclusive_Gateway1` |
| 12 | Inclusive_Gateway1 | ParallelAndGateway | runs in parallel: default: always -> `m_prf_nos_classic_cilem`; always -> `m_prf_nos_classic_gadai`; always -> `m_prf_nos_classic_migol`; always -> `m_prf_nos_classic_migol_topup`; always -> `m_prf_nos_classic_prapen`; always -> `m_prf_nos_medina`; always -> `m_prf_nos_classic_realtime`; always -> `m_prf_wise` |
| 13 | m_prf_nos_classic_cilem | Mapping | runs mapping `m_prf_nos_classic_cilem` |
| 14 | m_prf_nos_classic_gadai | Mapping | runs mapping `m_prf_nos_classic_gadai` |
| 15 | m_prf_nos_classic_migol | Mapping | runs mapping `m_prf_nos_classic_migol` |
| 16 | m_prf_nos_classic_migol_topup | Mapping | runs mapping `m_prf_nos_classic_migol_topup` |
| 17 | m_prf_nos_classic_prapen | Mapping | runs mapping `m_prf_nos_classic_prapen` |
| 18 | m_prf_nos_medina | Mapping | runs mapping `m_prf_nos_medina` |
| 19 | m_prf_nos_classic_realtime | Mapping | runs mapping `m_prf_nos_classic_realtime` |
| 20 | m_prf_wise | Mapping | runs mapping `m_prf_wise` |
| 21 | Exclusive_Gateway1 | ExclusiveGateway | decides: always -> `ct_prf_appel_ikurma` |
| 22 | ct_prf_appel_ikurma | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 23 | ct_prf_bsi_smart | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 24 | ct_prf_byond | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 25 | ct_prf_core_banking | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 26 | ct_prf_exa | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 27 | ct_prf_hc_asscend | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 28 | ct_prf_hc_fcos | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 29 | ct_prf_jfast | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 30 | ct_prf_nos_cilem | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 31 | ct_prf_nos_gadai | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 32 | ct_prf_nos_medina | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 33 | ct_prf_nos_migol | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 34 | ct_prf_nos_migol_topup | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 35 | ct_prf_nos_prapen | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 36 | ct_prf_sla_realtime | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 37 | ct_prf_wise | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -ms...` |
| 38 | End_Event | End | ends the workflow |

### `wf_recover`

Page: [workflows/wf_recover.md](workflows/wf_recover.md). Started by: (no workflow starts it). Application: App_Recover_Data. Findings that name it: "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway2 | ParallelAndGateway | runs in parallel: always -> `m_wise_clone_rec`; always -> `m_int_nos_migol_top_up_rec`; default: always -> `m_CORE_BANKING` |
| 3 | m_wise_clone_rec | Mapping | runs mapping `m_wise_clone_rec` |
| 4 | m_int_nos_migol_top_up_rec | Mapping | runs mapping `m_int_nos_migol_top_up_rec` |
| 5 | m_CORE_BANKING | Mapping | runs mapping `m_CORE_BANKING` |
| 6 | m_int_wise | Mapping | runs mapping `m_int_wise` |
| 7 | m_NOS_CLASSIC_MIGOL_TOPUP | Mapping | runs mapping `m_NOS_CLASSIC_MIGOL_TOPUP` |
| 8 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `m_cust_all_rec` |
| 9 | m_WISE | Mapping | runs mapping `m_WISE` |
| 10 | m_cust_all_rec | Mapping | runs mapping `m_cust_all_rec` |
| 11 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_cust_all_to_ldg_nos_rec`; always -> `m_cust_all_to_ldg_wise` |
| 12 | m_cust_all_to_ldg_nos_rec | Mapping | runs mapping `m_cust_all_to_ldg_nos_rec` |
| 13 | m_cust_all_to_ldg_wise | Mapping | runs mapping `m_cust_all_to_ldg_wise` |
| 14 | Exclusive_Gateway1 | ExclusiveGateway | decides: always -> `m_cust_all_to_ldg_core_banking` |
| 15 | m_cust_all_to_ldg_core_banking | Mapping | runs mapping `m_cust_all_to_ldg_core_banking` |
| 16 | End_Event | End | ends the workflow |

### `wf_recover_supercif`

Page: [workflows/wf_recover_supercif.md](workflows/wf_recover_supercif.md). Started by: (no workflow starts it). Application: App_Recover_Data. Findings that name it: "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_SUPERCIF | Mapping | runs mapping `m_SUPERCIF` |
| 3 | m_cust_all_superif | Mapping | runs mapping `m_cust_all_superif` |
| 4 | m_cust_all_to_ldg_supercif | Mapping | runs mapping `m_cust_all_to_ldg_supercif` |
| 5 | Command_Task | Command | starts workflow `wf_ldg_pt_dq_mdm_rec` |
| 6 | End_Event | End | ends the workflow |

### `wf_ref_mdm_dq`

Page: [workflows/wf_ref_mdm_dq.md](workflows/wf_ref_mdm_dq.md). Started by: `wf_main`, `wf_repl_surrounding`. Application: App_Main_Process. Findings that name it: "Early stages have no shared data but still run in sequence"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_ref_business_type`; always -> `m_ref_contact_relation`; always -> `m_ref_country`; always -> `m_ref_district`; always -> `m_ref_economy_sector`; always -> `m_ref_education`; always -> `m_ref_gender`; always -> `m_ref_jobtitle`; always -> `m_ref_lbus_type`; always -> `m_ref_legal_type`; always -> `m_ref_position`; always -> `m_ref_province`; always -> `m_ref_range_of_fund`; always -> `m_jenis_product`; always -> `m_ref_customer_approve`; always -> `m_ref_sub_district`; always -> `m_ref_employer_business`; always -> `m_ref_sector`; always -> `m_ref_risk_level`; always -> `m_ref_religion`; always -> `m_ref_guarantor_code`; always -> `m_ref_marital_status`; always -> `m_ref_source_of_fund`; always -> `m_ref_sid_relation_bank`; always -> `m_ref_management_board` |
| 3 | m_ref_business_type | Mapping | runs mapping `m_ref_business_type`; status -> `v_status_21` |
| 4 | m_ref_contact_relation | Mapping | runs mapping `m_ref_contact_relation`; status -> `v_status_20` |
| 5 | m_ref_country | Mapping | runs mapping `m_ref_country`; status -> `v_status_19` |
| 6 | m_ref_district | Mapping | runs mapping `m_ref_district`; status -> `v_status_22` |
| 7 | m_ref_economy_sector | Mapping | runs mapping `m_ref_economy_sector`; status -> `v_status_18` |
| 8 | m_ref_education | Mapping | runs mapping `m_ref_education`; status -> `v_status_17` |
| 9 | m_ref_gender | Mapping | runs mapping `m_ref_gender`; status -> `v_status_16` |
| 10 | m_ref_jobtitle | Mapping | runs mapping `m_ref_jobtitle`; status -> `v_status_15` |
| 11 | m_ref_lbus_type | Mapping | runs mapping `m_ref_lbus_type`; status -> `v_status_14` |
| 12 | m_ref_legal_type | Mapping | runs mapping `m_ref_legal_type`; status -> `v_status_13` |
| 13 | m_ref_position | Mapping | runs mapping `m_ref_position`; status -> `v_status_12` |
| 14 | m_ref_province | Mapping | runs mapping `m_ref_province`; status -> `v_status_23` |
| 15 | m_ref_range_of_fund | Mapping | runs mapping `m_ref_range_of_fund`; status -> `v_status_11` |
| 16 | m_jenis_product | Mapping | runs mapping `m_jenis_product`; status -> `v_status_10` |
| 17 | m_ref_customer_approve | Mapping | runs mapping `m_ref_customer_approve`; status -> `v_status_9` |
| 18 | m_ref_sub_district | Mapping | runs mapping `m_ref_sub_district`; status -> `v_status_3` |
| 19 | m_ref_employer_business | Mapping | runs mapping `m_ref_employer_business`; status -> `v_status_8` |
| 20 | m_ref_sector | Mapping | runs mapping `m_ref_sector`; status -> `v_status_4` |
| 21 | m_ref_risk_level | Mapping | runs mapping `m_ref_risk_level`; status -> `v_status_5` |
| 22 | m_ref_religion | Mapping | runs mapping `m_ref_religion`; status -> `v_status_6` |
| 23 | m_ref_guarantor_code | Mapping | runs mapping `m_ref_guarantor_code`; status -> `v_status_7` |
| 24 | m_ref_marital_status | Mapping | runs mapping `m_ref_marital_status`; status -> `v_status_1` |
| 25 | m_ref_source_of_fund | Mapping | runs mapping `m_ref_source_of_fund`; status -> `v_status_2` |
| 26 | m_ref_sid_relation_bank | Mapping | runs mapping `m_ref_sid_relation_bank`; status -> `v_status_24` |
| 27 | m_ref_management_board | Mapping | runs mapping `m_ref_management_board` |
| 28 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `at_get_status` |
| 29 | at_get_status | Assignment | sets `v_status` |
| 30 | m_write_status | Mapping | runs mapping `m_write_status` |
| 31 | End_Event | End | ends the workflow |

### `wf_repl_surrounding`

Page: [workflows/wf_repl_surrounding.md](workflows/wf_repl_surrounding.md). Started by: (no workflow starts it). Application: App_Main_Process. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | ct_run_wf_reference | Command | starts workflow `wf_ref_mdm_dq` |
| 3 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `ct_run_wise`; always -> `ct_run_nos_cicil_emas`; always -> `ct_run_nos_gadai`; always -> `ct_run_nos_prapen`; always -> `ct_run_nos_migol`; always -> `ct_run_nos_migol_top_up`; always -> `ct_run_nos_sla_realtime`; always -> `ct_run_nos_medina`; always -> `ct_run_hc_asscend`; always -> `ct_run_hc_fcos`; always -> `ct_run_appik`; always -> `ct_run_byond`; always -> `ct_run_bsi_smart`; always -> `ct_run_exa`; always -> `ct_run_jfast` |
| 4 | ct_run_wise | Command | starts workflow `wf_source_wise` |
| 5 | ct_run_nos_cicil_emas | Command | starts workflow `wf_source_nos_cicil_emas` |
| 6 | ct_run_nos_gadai | Command | starts workflow `wf_source_nos_gadai` |
| 7 | ct_run_nos_prapen | Command | starts workflow `wf_source_nos_prapen` |
| 8 | ct_run_nos_migol | Command | starts workflow `wf_source_nos_migol` |
| 9 | ct_run_nos_migol_top_up | Command | starts workflow `wf_source_nos_migol_top_up` |
| 10 | ct_run_nos_sla_realtime | Command | starts workflow `wf_source_nos_sla_realtime` |
| 11 | ct_run_nos_medina | Command | starts workflow `wf_source_nos_medina` |
| 12 | ct_run_hc_asscend | Command | starts workflow `wf_source_hc_asscend` |
| 13 | ct_run_hc_fcos | Command | starts workflow `wf_source_fcos` |
| 14 | ct_run_appik | Command | starts workflow `wf_source_appik` |
| 15 | ct_run_byond | Command | starts workflow `wf_source_byond` |
| 16 | ct_run_bsi_smart | Command | starts workflow `wf_source_bsi_smart` |
| 17 | ct_run_exa | Command | starts workflow `wf_source_exa` |
| 18 | ct_run_jfast | Command | starts workflow `wf_source_jfast` |
| 19 | m_get_wf_wise_status | Mapping | runs mapping `m_get_wf_status` |
| 20 | m_get_wf_nos_cicil_emas_status | Mapping | runs mapping `m_get_wf_status` |
| 21 | m_get_wf_nos_gadai_status | Mapping | runs mapping `m_get_wf_status` |
| 22 | m_get_wf_nos_prapen_status | Mapping | runs mapping `m_get_wf_status` |
| 23 | m_get_wf_nos_migol_status | Mapping | runs mapping `m_get_wf_status` |
| 24 | m_get_wf_nos_migol_top_up_status | Mapping | runs mapping `m_get_wf_status` |
| 25 | m_get_wf_nos_sla_realtime_status | Mapping | runs mapping `m_get_wf_status` |
| 26 | m_get_wf_nos_medina_status | Mapping | runs mapping `m_get_wf_status` |
| 27 | m_get_wf_hc_asscend_status | Mapping | runs mapping `m_get_wf_status` |
| 28 | m_get_wf_hc_fcos_status | Mapping | runs mapping `m_get_wf_status` |
| 29 | m_get_wf_appik_status | Mapping | runs mapping `m_get_wf_status` |
| 30 | m_get_wf_byond_status | Mapping | runs mapping `m_get_wf_status` |
| 31 | m_get_wf_bsi_smart_status | Mapping | runs mapping `m_get_wf_status` |
| 32 | m_get_wf_exa_status | Mapping | runs mapping `m_get_wf_status` |
| 33 | m_get_wf_jfast_status | Mapping | runs mapping `m_get_wf_status` |
| 34 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `End_Event` |
| 35 | End_Event | End | ends the workflow |

### `wf_resume_sch_clone`

Page: [workflows/wf_resume_sch_clone.md](workflows/wf_resume_sch_clone.md). Started by: (no workflow starts it). Application: App_Main_Process. Findings that name it: "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `ct_resume_sch_clone_p_account_short`; always -> `ct_resume_sch_clone_p_az_account_n`; always -> `ct_resume_sch_clone_p_cif_dup`; always -> `ct_resume_sch_clone_p_customer`; always -> `ct_resume_sch_clone_p_customer_ben_owner`; always -> `ct_resume_sch_clone_p_customer_board`; always -> `ct_resume_sch_clone_p_customer_partner`; always -> `ct_resume_sch_clone_p_ld_loans_deposits_n` |
| 3 | ct_resume_sch_clone_p_account_short | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 4 | ct_resume_sch_clone_p_az_account_n | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 5 | ct_resume_sch_clone_p_cif_dup | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 6 | ct_resume_sch_clone_p_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 7 | ct_resume_sch_clone_p_customer_ben_owner | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 8 | ct_resume_sch_clone_p_customer_board | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 9 | ct_resume_sch_clone_p_customer_partner | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 10 | ct_resume_sch_clone_p_ld_loans_deposits_n | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 11 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `End_Event` |
| 12 | End_Event | End | ends the workflow |

### `wf_run_job_mdm`

Page: [workflows/wf_run_job_mdm.md](workflows/wf_run_job_mdm.md). Started by: `wf_main`, `wf_main_independent`, `wf_main_pll`, `wf_main_pll_cleansing`, `wf_main_pll_customer_all`, `wf_main_pll_ldq_dq_mdm`, `wf_main_pll_run_job_mdm`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Command_Task | Command | `cd /home/infadq_bsi/script; sh customer_job_steps_script.sh` |
| 3 | End_Event | End | ends the workflow |

### `wf_run_maping`

Page: [workflows/wf_run_maping.md](workflows/wf_run_maping.md). Started by: (no workflow starts it). Application: App_Rerun_Mapping. Findings that name it: "Environment markers are inconsistent (workflows point at more than one environment)"; "infacmd calls name an application or a workflow that is not in this export"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Command_Task | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ms runMapping -sn ${var:v_service_name} -dn ${var:v_domai...` |
| 3 | End_Event | End | ends the workflow |

### `wf_source_appik`

Page: [workflows/wf_source_appik.md](workflows/wf_source_appik.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_get_last_update_date_appik_ind`; always -> `m_get_last_update_date_appik_bu` |
| 3 | m_get_last_update_date_appik_ind | Mapping | runs mapping `m_get_last_update_date` |
| 4 | m_get_last_update_date_appik_bu | Mapping | runs mapping `m_get_last_update_date` |
| 5 | at_convert_date_appik_ind | Assignment | sets `v_last_update_appik_str` |
| 6 | at_convert_date_appik_bu | Assignment | sets `v_last_update_appik_bu_str` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `m_int_appel_ikurma` |
| 8 | m_int_appel_ikurma | Mapping | runs mapping `m_int_appel_ikurma`; status -> `v_status_1` |
| 9 | at_get_status | Assignment | sets `v_status` |
| 10 | m_write_status | Mapping | runs mapping `m_write_status` |
| 11 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 12 | Terminate_Event | End | ends the workflow as **terminated** |
| 13 | Command_Task | Command | `echo "SUKSES"` |
| 14 | End_Event | End | ends the workflow |

### `wf_source_bsi_smart`

Page: [workflows/wf_source_bsi_smart.md](workflows/wf_source_bsi_smart.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "289 workflow variables are declared but never read or written"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_customer_bsi_smart | Mapping | runs mapping `m_customer_bsi_smart` |
| 3 | m_region_city | Mapping | runs mapping `m_region_city` |
| 4 | m_region_province | Mapping | runs mapping `m_region_province` |
| 5 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 6 | at_convert_date | Assignment | sets `v_last_update_bsi_smart_str` |
| 7 | m_int_bsi_smart_clone | Mapping | runs mapping `m_int_bsi_smart`; status -> `v_status_1` |
| 8 | at_get_status | Assignment | sets `v_status` |
| 9 | m_write_status | Mapping | runs mapping `m_write_status` |
| 10 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 11 | Terminate_Event | End | ends the workflow as **terminated** |
| 12 | Command_Task | Command | `echo "SUKSES"` |
| 13 | End_Event | End | ends the workflow |

### `wf_source_bsi_smart_old`

Page: [workflows/wf_source_bsi_smart_old.md](workflows/wf_source_bsi_smart_old.md). Started by: (no workflow starts it). Application: **none**. Findings that name it: "Workflows that are not part of any application (cannot be deployed/started by infacmd wfs)"; "289 workflow variables are declared but never read or written"; "Recovery is not enabled on 16 of 49 workflows".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date | Assignment | sets `v_last_update_bsi_smart_str` |
| 4 | m_int_bsi_smart | Mapping | runs mapping `None`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_byond`

Page: [workflows/wf_source_byond.md](workflows/wf_source_byond.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date | Assignment | sets `v_last_update_byond_str` |
| 4 | m_int_byond | Mapping | runs mapping `m_int_byond`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_customer`

Page: [workflows/wf_source_customer.md](workflows/wf_source_customer.md). Started by: (no workflow starts it). Application: App_Main_Process, App_p_clone_dwh. Findings that name it: "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_wf_clone_status | Mapping | runs mapping `m_get_wf_clone_status` |
| 3 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_clone_status=1` -> `ct_pause_sch_source_customer`; `$var:v_clone_status=0` -> `m_write_status` |
| 4 | ct_pause_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_us...` |
| 5 | m_write_status | Mapping | runs mapping `m_write_status` |
| 6 | ct_run_wf_customer | Command | starts workflow `wf_customer` |
| 7 | Terminate_Event | End | ends the workflow as **terminated** |
| 8 | m_get_wf_customer_status | Mapping | runs mapping `m_get_wf_status` |
| 9 | at_status_wf_customer | Assignment | sets `v_at_status_wf_customer` |
| 10 | ct_run_wf_core_banking | Command | starts workflow `wf_core_banking` |
| 11 | m_get_wf_core_banking_status | Mapping | runs mapping `m_get_wf_status` |
| 12 | at_status_core_banking | Assignment | sets `v_at_status_wf_customer` |
| 13 | m_customer_status | Mapping | runs mapping `m_customer_status` |
| 14 | Exclusive_Gateway7 | ExclusiveGateway | decides: `$var:v_status_dwh<>48` -> `m_insert_wf_status`; default: `$var:v_status_dwh=48` -> `m_insert_wf_status1` |
| 15 | m_insert_wf_status | Mapping | runs mapping `m_insert_wf_status` |
| 16 | m_insert_wf_status1 | Mapping | runs mapping `m_insert_wf_status` |
| 17 | Terminate_Event1 | End | ends the workflow as **terminated** |
| 18 | ct_resume_sch_run_wf_main | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_u...` |
| 19 | End_Event | End | ends the workflow |

### `wf_source_exa`

Page: [workflows/wf_source_exa.md](workflows/wf_source_exa.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date | Assignment | sets `v_last_update_exa_str` |
| 4 | m_int_exa | Mapping | runs mapping `m_int_exa`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_fcos`

Page: [workflows/wf_source_fcos.md](workflows/wf_source_fcos.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date | Assignment | sets `v_last_update_fcos_str` |
| 4 | m_int_fcos | Mapping | runs mapping `m_int_fcos`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_hc_asscend`

Page: [workflows/wf_source_hc_asscend.md](workflows/wf_source_hc_asscend.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date | Assignment | sets `v_last_update_asscend_str` |
| 4 | m_int_hc_asscend1 | Mapping | runs mapping `m_int_hc_asscend`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_jfast`

Page: [workflows/wf_source_jfast.md](workflows/wf_source_jfast.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_get_last_update_date_ind`; always -> `m_get_last_update_date_bu` |
| 3 | m_get_last_update_date_ind | Mapping | runs mapping `m_get_last_update_date` |
| 4 | m_get_last_update_date_bu | Mapping | runs mapping `m_get_last_update_date` |
| 5 | at_convert_date_ind | Assignment | sets `v_last_update_jfast_str` |
| 6 | at_convert_date_bu | Assignment | sets `v_last_update_jfast_bu_str` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `m_int_jfast` |
| 8 | m_int_jfast | Mapping | runs mapping `m_int_jfast`; status -> `v_status_1` |
| 9 | at_get_status | Assignment | sets `v_status` |
| 10 | m_write_status | Mapping | runs mapping `m_write_status` |
| 11 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 12 | Terminate_Event | End | ends the workflow as **terminated** |
| 13 | Command_Task | Command | `echo "SUKSES"` |
| 14 | End_Event | End | ends the workflow |

### `wf_source_nos_cicil_emas`

Page: [workflows/wf_source_nos_cicil_emas.md](workflows/wf_source_nos_cicil_emas.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | Inclusive_Gateway | ParallelAndGateway | runs in parallel: default: always -> `m_get_last_update_date_cilem`; always -> `m_get_last_update_date_tr_app` |
| 3 | m_get_last_update_date_cilem | Mapping | runs mapping `m_get_last_update_date` |
| 4 | m_get_last_update_date_tr_app | Mapping | runs mapping `m_get_last_update_date` |
| 5 | at_convert_date_nos_classic_cilem | Assignment | sets `v_last_update_nos_cicil_emas_str` |
| 6 | at_convert_date_nos_classic_tr_app | Assignment | sets `v_last_update_nos_tr_app_str` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: always -> `m_int_nos_classic_cilem` |
| 8 | m_int_nos_classic_cilem | Mapping | runs mapping `m_int_nos_classic_cilem`; status -> `v_status_1` |
| 9 | at_get_status | Assignment | sets `v_status` |
| 10 | m_write_status | Mapping | runs mapping `m_write_status` |
| 11 | Exclusive_Gateway1 | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 12 | Terminate_Event | End | ends the workflow as **terminated** |
| 13 | Command_Task | Command | `echo "SUKSES"` |
| 14 | End_Event | End | ends the workflow |

### `wf_source_nos_gadai`

Page: [workflows/wf_source_nos_gadai.md](workflows/wf_source_nos_gadai.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date_nos_gadai | Assignment | sets `v_last_update_nos_gadai_str` |
| 4 | m_int_nos_gadai | Mapping | runs mapping `m_int_nos_gadai`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_nos_medina`

Page: [workflows/wf_source_nos_medina.md](workflows/wf_source_nos_medina.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date_nos_medina | Assignment | sets `v_last_update_nos_medina_str` |
| 4 | m_int_nos_medina | Mapping | runs mapping `m_int_nos_medina`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_nos_migol`

Page: [workflows/wf_source_nos_migol.md](workflows/wf_source_nos_migol.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date_nos_migol | Assignment | sets `v_last_update_nos_migol_str` |
| 4 | m_int_nos_migol | Mapping | runs mapping `m_int_nos_migol`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_nos_migol_top_up`

Page: [workflows/wf_source_nos_migol_top_up.md](workflows/wf_source_nos_migol_top_up.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date_nos_migol_top_up | Assignment | sets `v_last_update_nos_migol_top_up_str` |
| 4 | m_int_nos_migol_top_up | Mapping | runs mapping `m_int_nos_migol_top_up`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_nos_prapen`

Page: [workflows/wf_source_nos_prapen.md](workflows/wf_source_nos_prapen.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date_nos_prapen | Assignment | sets `v_last_update_nos_prapen_str` |
| 4 | m_int_nos_prapen | Mapping | runs mapping `m_int_nos_prapen`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_nos_sla_realtime`

Page: [workflows/wf_source_nos_sla_realtime.md](workflows/wf_source_nos_sla_realtime.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| 3 | at_convert_date_nos_sla_realtime | Assignment | sets `v_last_update_nos_sla_realtime_str` |
| 4 | m_int_nos_sla_realtime | Mapping | runs mapping `m_int_nos_sla_realtime`; status -> `v_status_1` |
| 5 | at_get_status | Assignment | sets `v_status` |
| 6 | m_write_status | Mapping | runs mapping `m_write_status` |
| 7 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 8 | Terminate_Event | End | ends the workflow as **terminated** |
| 9 | Command_Task | Command | `echo "SUKSES"` |
| 10 | End_Event | End | ends the workflow |

### `wf_source_wise`

Page: [workflows/wf_source_wise.md](workflows/wf_source_wise.md). Started by: `wf_main`, `wf_main_independent`, `wf_repl_surrounding`. Application: App_Main_Independent, App_Main_Process. Findings that name it: "Recovery is on, but some mapping tasks are marked not restartable"; "289 workflow variables are declared but never read or written".

| # | Task | Type | What it does |
|---|---|---|---|
| 1 | Start_Event | Start |  |
| 2 | m_get_last_update_date_ms | Mapping | runs mapping `m_get_last_update_date_ms` |
| 3 | ct_get_lastupdate_wise | Command | `cat /home/infadq_bsi/script/LAST_UPDATE_WISE.csv` |
| 4 | m_wise_clone | Mapping | runs mapping `m_wise_clone`; status -> `v_status_1` |
| 5 | m_int_wise | Mapping | runs mapping `m_int_wise`; status -> `v_status_2` |
| 6 | at_get_status | Assignment | sets `v_status` |
| 7 | m_write_status | Mapping | runs mapping `m_write_status` |
| 8 | Exclusive_Gateway | ExclusiveGateway | decides: default: `$var:v_status_1=0` -> `Terminate_Event`; `$var:v_status_1=1` -> `Command_Task` |
| 9 | Terminate_Event | End | ends the workflow as **terminated** |
| 10 | Command_Task | Command | `echo "SUKSES"` |
| 11 | End_Event | End | ends the workflow |

## By table

Find a table to see which mappings write and read it, and which workflow runs each mapping. Tables used only as DUMMY placeholders are left out.

| Table | Written by | Run by workflow | Read by |
|---|---|---|---|
| `APPL_CUST_IND` | - | - | [m_int_jfast](mappings/m_int_jfast.md) |
| `APP_STATUS_WEBSERVICE` | - | - | [CopyOf_m_int_appel_ikurma1](mappings/CopyOf_m_int_appel_ikurma1.md), [m_int_appel_ikurma](mappings/m_int_appel_ikurma.md) |
| `BELUM_CAIR_APPEL` | - | - | [Mapping](mappings/Mapping__rtCppg.md) |
| `BELUM_CAIR_APPEL_CMX` | [Mapping](mappings/Mapping__rtCppg.md) | **no workflow** | - |
| `CLONE_DWH_STATUS` | - | - | [m_clone_status](mappings/m_clone_status.md), [m_count_dwh_clone](mappings/m_count_dwh_clone.md) |
| `CORE_JABATAN_PENGURUS` | - | - | [Mapping](mappings/Mapping__rtCppg.md) |
| `CUST` | - | - | [m_int_fcos](mappings/m_int_fcos.md) |
| `customer` | - | - | [m_customer_bsi_smart](mappings/m_customer_bsi_smart.md), [m_int_bsi_smart_old](mappings/m_int_bsi_smart_old.md) |
| `CUSTOMER_ALL` | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md), [m_cust_all_nvl](mappings/m_cust_all_nvl.md), [m_cust_all_nvl_ASSCEND](mappings/m_cust_all_nvl_ASSCEND.md) (+5) | **no workflow**; wf_cust_all_to_ldg; wf_recover; wf_recover_supercif | [m_cust_all_bkp](mappings/m_cust_all_bkp.md), [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md), [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md), [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) (+13) |
| `CUSTOMER_ALL_BAK` | [Mapping](mappings/Mapping__rtCppg.md) | **no workflow** | - |
| `CUSTOMER_ALL_BKP` | - | - | [m_cust_all_nvl_ASSCEND](mappings/m_cust_all_nvl_ASSCEND.md), [m_cust_all_nvl_FCOS](mappings/m_cust_all_nvl_FCOS.md) |
| `CUSTOMER_ALL_BKP1` | - | - | [m_cust_all_nvl](mappings/m_cust_all_nvl.md), [m_cust_all_nvl_asscend_lagi](mappings/m_cust_all_nvl_asscend_lagi.md), [m_cust_all_nvl_fcos_lagi](mappings/m_cust_all_nvl_fcos_lagi.md) |
| `CUSTOMER_ALL_BKP_LAGI` | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all_bkp_lagi](mappings/m_cust_all_bkp_lagi.md), [m_recover_lagi](mappings/m_recover_lagi.md) | **no workflow** | [Mapping](mappings/Mapping__rtCppg.md) |
| `CUSTOMER_ALL_BU` | - | - | [m_cust_all_bkp_lagi](mappings/m_cust_all_bkp_lagi.md) |
| `CUSTOMER_ALL_LAGI` | [m_cust_all_bkp](mappings/m_cust_all_bkp.md) | **no workflow** | - |
| `CUSTOMER_BEN_OWNER` | - | - | [m_ds_customer_ben_owner](mappings/m_ds_customer_ben_owner.md) |
| `CUSTOMER_BOARD` | - | - | [m_ds_customer_board](mappings/m_ds_customer_board.md) |
| `CUSTOMER_BSI_SMART` | [m_customer_bsi_smart](mappings/m_customer_bsi_smart.md) | wf_source_bsi_smart | [m_int_bsi_smart](mappings/m_int_bsi_smart.md) |
| `CUSTOMER_PARTNER` | - | - | [m_ds_customer_partner](mappings/m_ds_customer_partner.md) |
| `C_BO_BUSINESS_TYPE` | - | - | [m_ref_business_type](mappings/m_ref_business_type.md) |
| `C_BO_BUSINESS_TYPE_DQ` | [m_ref_business_type](mappings/m_ref_business_type.md) | wf_ref_mdm_dq | - |
| `C_BO_CONTACT_RELATION` | - | - | [m_ref_contact_relation](mappings/m_ref_contact_relation.md) |
| `C_BO_CONTACT_RELATION_DQ` | [m_ref_contact_relation](mappings/m_ref_contact_relation.md) | wf_ref_mdm_dq | - |
| `C_BO_COUNTRY` | - | - | [m_ref_country](mappings/m_ref_country.md) |
| `C_BO_COUNTRY_DQ` | [m_ref_country](mappings/m_ref_country.md) | wf_ref_mdm_dq | - |
| `C_BO_CUSTOMER_APPROVE` | - | - | [m_ref_customer_approve](mappings/m_ref_customer_approve.md) |
| `C_BO_CUSTOMER_APPROVE_DQ` | [m_ref_customer_approve](mappings/m_ref_customer_approve.md) | wf_ref_mdm_dq | - |
| `C_BO_DISTRICT` | - | - | [m_ref_district](mappings/m_ref_district.md) |
| `C_BO_DISTRICT_DQ` | [m_ref_district](mappings/m_ref_district.md) | wf_ref_mdm_dq | - |
| `C_BO_ECONOMY_SECTOR` | - | - | [m_ref_economy_sector](mappings/m_ref_economy_sector.md) |
| `C_BO_ECONOMY_SECTOR_DQ` | [m_ref_economy_sector](mappings/m_ref_economy_sector.md) | wf_ref_mdm_dq | - |
| `C_BO_EDUCATION` | - | - | [m_ref_education](mappings/m_ref_education.md) |
| `C_BO_EDUCATION_DQ` | [m_ref_education](mappings/m_ref_education.md) | wf_ref_mdm_dq | - |
| `C_BO_EMPLOYER_BUSINESS` | - | - | [m_ref_employer_business](mappings/m_ref_employer_business.md) |
| `C_BO_EMPLOYER_BUSINESS_DQ` | [m_ref_employer_business](mappings/m_ref_employer_business.md) | wf_ref_mdm_dq | - |
| `C_BO_GENDER` | - | - | [m_ref_gender](mappings/m_ref_gender.md) |
| `C_BO_GENDER_DQ` | [m_ref_gender](mappings/m_ref_gender.md) | wf_ref_mdm_dq | - |
| `C_BO_GUARANTOR_CODE` | - | - | [m_ref_guarantor_code](mappings/m_ref_guarantor_code.md) |
| `C_BO_GUARANTOR_CODE_DQ` | [m_ref_guarantor_code](mappings/m_ref_guarantor_code.md) | wf_ref_mdm_dq | - |
| `C_BO_JENIS_PRODUCT` | [m_jenis_product](mappings/m_jenis_product.md) | wf_ref_mdm_dq | - |
| `C_BO_JENIS_PRODUK` | - | - | [m_jenis_product](mappings/m_jenis_product.md) |
| `C_BO_JOBTITLE` | - | - | [m_ref_jobtitle](mappings/m_ref_jobtitle.md) |
| `C_BO_JOBTITLE_DQ` | [m_ref_jobtitle](mappings/m_ref_jobtitle.md) | wf_ref_mdm_dq | - |
| `C_BO_LBUS_TYPE` | - | - | [m_ref_lbus_type](mappings/m_ref_lbus_type.md) |
| `C_BO_LBUS_TYPE_DQ` | [m_ref_lbus_type](mappings/m_ref_lbus_type.md) | wf_ref_mdm_dq | - |
| `C_BO_LEGAL_TYPE` | - | - | [m_ref_legal_type](mappings/m_ref_legal_type.md) |
| `C_BO_LEGAL_TYPE_DQ` | [m_ref_legal_type](mappings/m_ref_legal_type.md) | wf_ref_mdm_dq | - |
| `C_BO_MANAGEMENT_BOARD` | - | - | [m_ref_management_board](mappings/m_ref_management_board.md) |
| `C_BO_MANAGEMENT_BOARD_DQ` | [m_ref_management_board](mappings/m_ref_management_board.md) | wf_ref_mdm_dq | - |
| `C_BO_MARITAL_STATUS` | - | - | [m_ref_marital_status](mappings/m_ref_marital_status.md) |
| `C_BO_MARITAL_STATUS_DQ` | [m_ref_marital_status](mappings/m_ref_marital_status.md) | wf_ref_mdm_dq | - |
| `C_BO_POSITION` | - | - | [m_ref_position](mappings/m_ref_position.md) |
| `C_BO_POSITION_DQ` | [m_ref_position](mappings/m_ref_position.md) | wf_ref_mdm_dq | - |
| `C_BO_PROVINCE` | - | - | [m_ref_province](mappings/m_ref_province.md) |
| `C_BO_PROVINCE_DQ` | [m_ref_province](mappings/m_ref_province.md) | wf_ref_mdm_dq | - |
| `C_BO_RANGE_OF_FUND` | - | - | [m_ref_range_of_fund](mappings/m_ref_range_of_fund.md) |
| `C_BO_RANGE_OF_FUND_DQ` | [m_ref_range_of_fund](mappings/m_ref_range_of_fund.md) | wf_ref_mdm_dq | - |
| `C_BO_RELIGION` | - | - | [m_ref_religion](mappings/m_ref_religion.md) |
| `C_BO_RELIGION_DQ` | [m_ref_religion](mappings/m_ref_religion.md) | wf_ref_mdm_dq | - |
| `C_BO_RISK_LEVEL` | - | - | [m_ref_risk_level](mappings/m_ref_risk_level.md) |
| `C_BO_RISK_LEVEL_DQ` | [m_ref_risk_level](mappings/m_ref_risk_level.md) | wf_ref_mdm_dq | - |
| `C_BO_SECTOR` | - | - | [m_ref_sector](mappings/m_ref_sector.md) |
| `C_BO_SECTOR_DQ` | [m_ref_sector](mappings/m_ref_sector.md) | wf_ref_mdm_dq | - |
| `C_BO_SID_RELATION_BANK` | - | - | [m_ref_sid_relation_bank](mappings/m_ref_sid_relation_bank.md) |
| `C_BO_SID_RELATION_BANK_DQ` | [m_ref_sid_relation_bank](mappings/m_ref_sid_relation_bank.md) | wf_ref_mdm_dq | - |
| `C_BO_SOURCE_OF_FUND` | - | - | [m_ref_source_of_fund](mappings/m_ref_source_of_fund.md) |
| `C_BO_SOURCE_OF_FUND_DQ` | [m_ref_source_of_fund](mappings/m_ref_source_of_fund.md) | wf_ref_mdm_dq | - |
| `C_BO_SUB_DISTRICT` | - | - | [m_ref_sub_district](mappings/m_ref_sub_district.md) |
| `C_BO_SUB_DISTRICT_DQ` | [m_ref_sub_district](mappings/m_ref_sub_district.md) | wf_ref_mdm_dq | - |
| `C_LDG_BENEFICIAL_APPIK` | [m_ldg_beneficial_appik](mappings/m_ldg_beneficial_appik.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_BENEFICIAL_APPIK_STG` | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_beneficial_appik](mappings/m_ldg_beneficial_appik.md) |
| `C_LDG_BENEFICIAL_BYOND` | [m_ldg_beneficial_byond](mappings/m_ldg_beneficial_byond.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_BENEFICIAL_BYOND_STG` | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_beneficial_byond](mappings/m_ldg_beneficial_byond.md) |
| `C_LDG_BENEFICIAL_B_SMART` | [m_ldg_beneficial_b_smart](mappings/m_ldg_beneficial_b_smart.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_BENEFICIAL_B_SMART_STG` | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_beneficial_b_smart](mappings/m_ldg_beneficial_b_smart.md) |
| `C_LDG_BENEFICIAL_CORE` | [m_ldg_beneficial_core](mappings/m_ldg_beneficial_core.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_BENEFICIAL_CORE_STG` | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_beneficial_core](mappings/m_ldg_beneficial_core.md) |
| `C_LDG_BENEFICIAL_DPST` | [m_ldg_beneficial_dpst](mappings/m_ldg_beneficial_dpst.md) | **no workflow** | - |
| `C_LDG_BENEFICIAL_DPST_STG` | - | - | [m_ldg_beneficial_dpst](mappings/m_ldg_beneficial_dpst.md) |
| `C_LDG_BENEFICIAL_EXA` | [m_ldg_beneficial_exa](mappings/m_ldg_beneficial_exa.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_BENEFICIAL_EXA_STG` | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_beneficial_exa](mappings/m_ldg_beneficial_exa.md) |
| `C_LDG_BENEFICIAL_HC` | [m_ldg_beneficial_hc](mappings/m_ldg_beneficial_hc.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_BENEFICIAL_HC_STG` | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_beneficial_hc](mappings/m_ldg_beneficial_hc.md) |
| `C_LDG_BENEFICIAL_JFAST` | [m_ldg_beneficial_jfast](mappings/m_ldg_beneficial_jfast.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_BENEFICIAL_JFAST_STG` | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_beneficial_jfast](mappings/m_ldg_beneficial_jfast.md) |
| `C_LDG_BENEFICIAL_NOS` | [m_ldg_beneficial_nos](mappings/m_ldg_beneficial_nos.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_BENEFICIAL_NOSM` | [m_ldg_beneficial_nosm](mappings/m_ldg_beneficial_nosm.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_BENEFICIAL_NOSM_STG` | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_beneficial_nosm](mappings/m_ldg_beneficial_nosm.md) |
| `C_LDG_BENEFICIAL_NOS_STG` | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md), [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg; wf_recover | [m_ldg_beneficial_nos](mappings/m_ldg_beneficial_nos.md) |
| `C_LDG_BENEFICIAL_PMBYN` | [m_ldg_beneficial_pembiayaan](mappings/m_ldg_beneficial_pembiayaan.md) | **no workflow** | - |
| `C_LDG_BENEFICIAL_PMBYN_STG` | - | - | [m_ldg_beneficial_pembiayaan](mappings/m_ldg_beneficial_pembiayaan.md) |
| `C_LDG_BENEFICIAL_SCIF` | [m_ldg_beneficial_scif](mappings/m_ldg_beneficial_scif.md) | **no workflow** | - |
| `C_LDG_BENEFICIAL_SCIF_STG` | - | - | [m_ldg_beneficial_scif](mappings/m_ldg_beneficial_scif.md) |
| `C_LDG_BENEFICIAL_TABGIRO` | [m_ldg_beneficial_tabungan](mappings/m_ldg_beneficial_tabungan.md) | **no workflow** | - |
| `C_LDG_BENEFICIAL_TABGIRO_STG` | - | - | [m_ldg_beneficial_tabungan](mappings/m_ldg_beneficial_tabungan.md) |
| `C_LDG_BENEFICIAL_WISE` | [m_ldg_beneficial_wise](mappings/m_ldg_beneficial_wise.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_BENEFICIAL_WISE_STG` | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_beneficial_wise](mappings/m_ldg_beneficial_wise.md) |
| `C_LDG_CONTACT_APPIK` | [m_ldg_contact_appik](mappings/m_ldg_contact_appik.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CONTACT_APPIK_STG` | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_contact_appik](mappings/m_ldg_contact_appik.md) |
| `C_LDG_CONTACT_BYOND` | [m_ldg_contact_byond](mappings/m_ldg_contact_byond.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CONTACT_BYOND_STG` | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_contact_byond](mappings/m_ldg_contact_byond.md) |
| `C_LDG_CONTACT_B_SMART` | [m_ldg_contact_b_smart](mappings/m_ldg_contact_b_smart.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CONTACT_B_SMART_STG` | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_contact_b_smart](mappings/m_ldg_contact_b_smart.md) |
| `C_LDG_CONTACT_CORE` | [m_ldg_contact_core](mappings/m_ldg_contact_core.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_CONTACT_CORE_STG` | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_contact_core](mappings/m_ldg_contact_core.md) |
| `C_LDG_CONTACT_DPST` | [m_ldg_contact_dpst](mappings/m_ldg_contact_dpst.md) | **no workflow** | - |
| `C_LDG_CONTACT_DPST_STG` | - | - | [m_ldg_contact_dpst](mappings/m_ldg_contact_dpst.md) |
| `C_LDG_CONTACT_EXA` | [m_ldg_contact_exa](mappings/m_ldg_contact_exa.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CONTACT_EXA_STG` | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_contact_exa](mappings/m_ldg_contact_exa.md) |
| `C_LDG_CONTACT_HC` | [m_ldg_contact_hc](mappings/m_ldg_contact_hc.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CONTACT_HC_STG` | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_contact_hc](mappings/m_ldg_contact_hc.md) |
| `C_LDG_CONTACT_JFAST` | [m_ldg_contact_jfast](mappings/m_ldg_contact_jfast.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CONTACT_JFAST_STG` | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_contact_jfast](mappings/m_ldg_contact_jfast.md) |
| `C_LDG_CONTACT_NOS` | [m_ldg_contact_nos](mappings/m_ldg_contact_nos.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_CONTACT_NOSM` | [m_ldg_contact_nosm](mappings/m_ldg_contact_nosm.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CONTACT_NOSM_STG` | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_contact_nosm](mappings/m_ldg_contact_nosm.md) |
| `C_LDG_CONTACT_NOS_STG` | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md), [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg; wf_recover | [m_ldg_contact_nos](mappings/m_ldg_contact_nos.md) |
| `C_LDG_CONTACT_PMBYN` | [m_ldg_contact_pembiayaan](mappings/m_ldg_contact_pembiayaan.md) | **no workflow** | - |
| `C_LDG_CONTACT_PMBYN_STG` | - | - | [m_ldg_contact_pembiayaan](mappings/m_ldg_contact_pembiayaan.md) |
| `C_LDG_CONTACT_SCIF` | [m_ldg_contact_scif](mappings/m_ldg_contact_scif.md) | **no workflow** | - |
| `C_LDG_CONTACT_SCIF_STG` | - | - | [m_ldg_contact_scif](mappings/m_ldg_contact_scif.md) |
| `C_LDG_CONTACT_TABGIRO` | [m_ldg_contact_tabungan](mappings/m_ldg_contact_tabungan.md) | **no workflow** | - |
| `C_LDG_CONTACT_TABGIRO_STG` | - | - | [m_ldg_contact_tabungan](mappings/m_ldg_contact_tabungan.md) |
| `C_LDG_CONTACT_WISE` | [m_ldg_contact_wise](mappings/m_ldg_contact_wise.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_CONTACT_WISE_STG` | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_contact_wise](mappings/m_ldg_contact_wise.md) |
| `C_LDG_CUSTOMER_APPIK` | [m_ldg_customer_appik](mappings/m_ldg_customer_appik.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_APPIK_STG` | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_customer_appik](mappings/m_ldg_customer_appik.md) |
| `C_LDG_CUSTOMER_BYOND` | [m_ldg_customer_byond](mappings/m_ldg_customer_byond.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_BYOND_STG` | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_customer_byond](mappings/m_ldg_customer_byond.md) |
| `C_LDG_CUSTOMER_B_SMART` | [m_ldg_customer_b_smart](mappings/m_ldg_customer_b_smart.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_B_SMART_STG` | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_customer_b_smart](mappings/m_ldg_customer_b_smart.md) |
| `C_LDG_CUSTOMER_CORE` | [m_ldg_customer_core](mappings/m_ldg_customer_core.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_CUSTOMER_CORE_STG` | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_customer_core](mappings/m_ldg_customer_core.md) |
| `C_LDG_CUSTOMER_DPST` | [m_ldg_customer_dpst](mappings/m_ldg_customer_dpst.md) | wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_DPST_STG` | [m_cust_all_to_ldg_deposito](mappings/m_cust_all_to_ldg_deposito.md) | wf_cust_all_to_ldg | [m_ldg_customer_dpst](mappings/m_ldg_customer_dpst.md) |
| `C_LDG_CUSTOMER_EXA` | [m_ldg_customer_exa](mappings/m_ldg_customer_exa.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_EXA_STG` | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_customer_exa](mappings/m_ldg_customer_exa.md) |
| `C_LDG_CUSTOMER_HC` | [m_ldg_customer_hc](mappings/m_ldg_customer_hc.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_HC_STG` | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_customer_hc](mappings/m_ldg_customer_hc.md) |
| `C_LDG_CUSTOMER_JFAST` | [m_ldg_customer_jfast](mappings/m_ldg_customer_jfast.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_JFAST_STG` | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_customer_jfast](mappings/m_ldg_customer_jfast.md) |
| `C_LDG_CUSTOMER_NOS` | [m_ldg_customer_nos](mappings/m_ldg_customer_nos.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_CUSTOMER_NOSM` | [m_ldg_customer_nosm](mappings/m_ldg_customer_nosm.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_NOSM_STG` | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_customer_nosm](mappings/m_ldg_customer_nosm.md) |
| `C_LDG_CUSTOMER_NOS_STG` | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md), [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg; wf_recover | [m_ldg_customer_nos](mappings/m_ldg_customer_nos.md) |
| `C_LDG_CUSTOMER_PMBYN` | [m_ldg_customer_pembiayaan](mappings/m_ldg_customer_pembiayaan.md) | wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_PMBYN_STG` | [m_cust_all_to_ldg_pmbyn](mappings/m_cust_all_to_ldg_pmbyn.md) | wf_cust_all_to_ldg | [m_ldg_customer_pembiayaan](mappings/m_ldg_customer_pembiayaan.md) |
| `C_LDG_CUSTOMER_SCIF1` | [m_ldg_customer_scif](mappings/m_ldg_customer_scif.md) | wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_CUSTOMER_SCIF_STG2` | [m_cust_all_to_ldg_supercif](mappings/m_cust_all_to_ldg_supercif.md) | wf_cust_all_to_ldg, wf_recover_supercif | [m_ldg_customer_scif](mappings/m_ldg_customer_scif.md) |
| `C_LDG_CUSTOMER_TABGIRO` | [m_ldg_customer_tabungan](mappings/m_ldg_customer_tabungan.md) | wf_ldg_pt_dq_mdm | - |
| `C_LDG_CUSTOMER_TABGIRO_STG` | [m_cust_all_to_ldg_tabungan](mappings/m_cust_all_to_ldg_tabungan.md) | wf_cust_all_to_ldg | [m_ldg_customer_tabungan](mappings/m_ldg_customer_tabungan.md) |
| `C_LDG_CUSTOMER_WISE` | [m_ldg_customer_wise](mappings/m_ldg_customer_wise.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_CUSTOMER_WISE_STG` | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_customer_wise](mappings/m_ldg_customer_wise.md) |
| `C_LDG_PASANGAN_APPIK` | [m_ldg_pasangan_appik](mappings/m_ldg_pasangan_appik.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PASANGAN_APPIK_STG` | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pasangan_appik](mappings/m_ldg_pasangan_appik.md) |
| `C_LDG_PASANGAN_BYOND` | [m_ldg_pasangan_byond](mappings/m_ldg_pasangan_byond.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PASANGAN_BYOND_STG` | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pasangan_byond](mappings/m_ldg_pasangan_byond.md) |
| `C_LDG_PASANGAN_B_SMART` | [m_ldg_pasangan_b_smart](mappings/m_ldg_pasangan_b_smart.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PASANGAN_B_SMART_STG` | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pasangan_b_smart](mappings/m_ldg_pasangan_b_smart.md) |
| `C_LDG_PASANGAN_CORE` | [m_ldg_pasangan_core](mappings/m_ldg_pasangan_core.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PASANGAN_CORE_STG` | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_pasangan_core](mappings/m_ldg_pasangan_core.md) |
| `C_LDG_PASANGAN_DPST` | [m_ldg_pasangan_dpst](mappings/m_ldg_pasangan_dpst.md) | **no workflow** | - |
| `C_LDG_PASANGAN_DPST_STG` | - | - | [m_ldg_pasangan_dpst](mappings/m_ldg_pasangan_dpst.md) |
| `C_LDG_PASANGAN_EXA` | [m_ldg_pasangan_exa](mappings/m_ldg_pasangan_exa.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PASANGAN_EXA_STG` | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pasangan_exa](mappings/m_ldg_pasangan_exa.md) |
| `C_LDG_PASANGAN_HC` | [m_ldg_pasangan_hc](mappings/m_ldg_pasangan_hc.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PASANGAN_HC_STG` | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pasangan_hc](mappings/m_ldg_pasangan_hc.md) |
| `C_LDG_PASANGAN_JFAST` | [m_ldg_pasangan_jfast](mappings/m_ldg_pasangan_jfast.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PASANGAN_JFAST_STG` | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pasangan_jfast](mappings/m_ldg_pasangan_jfast.md) |
| `C_LDG_PASANGAN_NOS` | [m_ldg_pasangan_nos](mappings/m_ldg_pasangan_nos.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PASANGAN_NOSM` | [m_ldg_pasangan_nosm](mappings/m_ldg_pasangan_nosm.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PASANGAN_NOSM_STG` | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pasangan_nosm](mappings/m_ldg_pasangan_nosm.md) |
| `C_LDG_PASANGAN_NOS_STG` | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md), [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg; wf_recover | [m_ldg_pasangan_nos](mappings/m_ldg_pasangan_nos.md) |
| `C_LDG_PASANGAN_PMBYN` | [m_ldg_pasangan_pembiayaan](mappings/m_ldg_pasangan_pembiayaan.md) | **no workflow** | - |
| `C_LDG_PASANGAN_PMBYN_STG` | - | - | [m_ldg_pasangan_pembiayaan](mappings/m_ldg_pasangan_pembiayaan.md) |
| `C_LDG_PASANGAN_SCIF` | [m_ldg_pasangan_scif](mappings/m_ldg_pasangan_scif.md) | **no workflow** | - |
| `C_LDG_PASANGAN_SCIF_STG` | - | - | [m_ldg_pasangan_scif](mappings/m_ldg_pasangan_scif.md) |
| `C_LDG_PASANGAN_TABGIRO` | [m_ldg_pasangan_tabunga](mappings/m_ldg_pasangan_tabunga.md) | **no workflow** | - |
| `C_LDG_PASANGAN_TABGIRO_STG` | - | - | [m_ldg_pasangan_tabunga](mappings/m_ldg_pasangan_tabunga.md) |
| `C_LDG_PASANGAN_WISE` | [m_ldg_pasangan_wise](mappings/m_ldg_pasangan_wise.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PASANGAN_WISE_STG` | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_pasangan_wise](mappings/m_ldg_pasangan_wise.md) |
| `C_LDG_PENGURUS_APPIK` | [m_ldg_pengurus_appik](mappings/m_ldg_pengurus_appik.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PENGURUS_APPIK_STG` | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pengurus_appik](mappings/m_ldg_pengurus_appik.md) |
| `C_LDG_PENGURUS_BYOND` | [m_ldg_pengurus_byond](mappings/m_ldg_pengurus_byond.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PENGURUS_BYOND_STG` | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pengurus_byond](mappings/m_ldg_pengurus_byond.md) |
| `C_LDG_PENGURUS_B_SMART` | [m_ldg_pengurus_b_smart](mappings/m_ldg_pengurus_b_smart.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PENGURUS_B_SMART_STG` | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pengurus_b_smart](mappings/m_ldg_pengurus_b_smart.md) |
| `C_LDG_PENGURUS_CORE` | [m_ldg_pengurus_core](mappings/m_ldg_pengurus_core.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PENGURUS_CORE_STG` | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_pengurus_core](mappings/m_ldg_pengurus_core.md) |
| `C_LDG_PENGURUS_DPST` | [m_ldg_pengurus_dpst](mappings/m_ldg_pengurus_dpst.md) | **no workflow** | - |
| `C_LDG_PENGURUS_DPST_STG` | - | - | [m_ldg_pengurus_dpst](mappings/m_ldg_pengurus_dpst.md) |
| `C_LDG_PENGURUS_EXA` | [m_ldg_pengurus_exa](mappings/m_ldg_pengurus_exa.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PENGURUS_EXA_STG` | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pengurus_exa](mappings/m_ldg_pengurus_exa.md) |
| `C_LDG_PENGURUS_HC` | [m_ldg_pengurus_hc](mappings/m_ldg_pengurus_hc.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PENGURUS_HC_STG` | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pengurus_hc](mappings/m_ldg_pengurus_hc.md) |
| `C_LDG_PENGURUS_JFAST` | [m_ldg_pengurus_jfast](mappings/m_ldg_pengurus_jfast.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PENGURUS_JFAST_STG` | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pengurus_jfast](mappings/m_ldg_pengurus_jfast.md) |
| `C_LDG_PENGURUS_NOS` | [m_ldg_pengurus_nos](mappings/m_ldg_pengurus_nos.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PENGURUS_NOSM` | [m_ldg_pengurus_nosm](mappings/m_ldg_pengurus_nosm.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PENGURUS_NOSM_STG` | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_pengurus_nosm](mappings/m_ldg_pengurus_nosm.md) |
| `C_LDG_PENGURUS_NOS_STG` | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md), [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg; wf_recover | [m_ldg_pengurus_nos](mappings/m_ldg_pengurus_nos.md) |
| `C_LDG_PENGURUS_PMBYN` | [m_ldg_pengurus_pembiayaan](mappings/m_ldg_pengurus_pembiayaan.md) | **no workflow** | - |
| `C_LDG_PENGURUS_PMBYN_STG` | - | - | [m_ldg_pengurus_pembiayaan](mappings/m_ldg_pengurus_pembiayaan.md) |
| `C_LDG_PENGURUS_SCIF` | [m_ldg_pengurus_scif](mappings/m_ldg_pengurus_scif.md) | **no workflow** | - |
| `C_LDG_PENGURUS_SCIF_STG` | - | - | [m_ldg_pengurus_scif](mappings/m_ldg_pengurus_scif.md) |
| `C_LDG_PENGURUS_TABGIRO` | [m_ldg_pengurus_tabungan](mappings/m_ldg_pengurus_tabungan.md) | **no workflow** | - |
| `C_LDG_PENGURUS_TABGIRO_STG` | - | - | [m_ldg_pengurus_tabungan](mappings/m_ldg_pengurus_tabungan.md) |
| `C_LDG_PENGURUS_WISE` | [m_ldg_pengurus_wise](mappings/m_ldg_pengurus_wise.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PENGURUS_WISE_STG` | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_pengurus_wise](mappings/m_ldg_pengurus_wise.md) |
| `C_LDG_PERUSAHAAN_APPIK` | [m_ldg_perusahaan_appik](mappings/m_ldg_perusahaan_appik.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PERUSAHAAN_APPIK_STG` | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_perusahaan_appik](mappings/m_ldg_perusahaan_appik.md) |
| `C_LDG_PERUSAHAAN_BYOND` | [m_ldg_perusahaan_byond](mappings/m_ldg_perusahaan_byond.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PERUSAHAAN_BYOND_STG` | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_perusahaan_byond](mappings/m_ldg_perusahaan_byond.md) |
| `C_LDG_PERUSAHAAN_B_SMART` | [m_ldg_perusahaan_b_smart](mappings/m_ldg_perusahaan_b_smart.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PERUSAHAAN_B_SMART_STG` | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_perusahaan_b_smart](mappings/m_ldg_perusahaan_b_smart.md) |
| `C_LDG_PERUSAHAAN_CORE` | [m_ldg_perusahaan_core](mappings/m_ldg_perusahaan_core.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PERUSAHAAN_CORE_STG` | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_perusahaan_core](mappings/m_ldg_perusahaan_core.md) |
| `C_LDG_PERUSAHAAN_DPST` | [m_ldg_perusahaan_dpst](mappings/m_ldg_perusahaan_dpst.md) | **no workflow** | - |
| `C_LDG_PERUSAHAAN_DPST_STG` | - | - | [m_ldg_perusahaan_dpst](mappings/m_ldg_perusahaan_dpst.md) |
| `C_LDG_PERUSAHAAN_EXA` | [m_ldg_perusahaan_exa](mappings/m_ldg_perusahaan_exa.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PERUSAHAAN_EXA_STG` | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_perusahaan_exa](mappings/m_ldg_perusahaan_exa.md) |
| `C_LDG_PERUSAHAAN_HC` | [m_ldg_perusahaan_hc](mappings/m_ldg_perusahaan_hc.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PERUSAHAAN_HC_STG` | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_perusahaan_hc](mappings/m_ldg_perusahaan_hc.md) |
| `C_LDG_PERUSAHAAN_JFAST` | [m_ldg_perusahaan_jfast](mappings/m_ldg_perusahaan_jfast.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PERUSAHAAN_JFAST_STG` | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_perusahaan_jfast](mappings/m_ldg_perusahaan_jfast.md) |
| `C_LDG_PERUSAHAAN_NOS` | [m_ldg_perusahaan_nos](mappings/m_ldg_perusahaan_nos.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PERUSAHAAN_NOSM` | [m_ldg_perusahaan_nosm](mappings/m_ldg_perusahaan_nosm.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_PERUSAHAAN_NOSM_STG` | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_perusahaan_nosm](mappings/m_ldg_perusahaan_nosm.md) |
| `C_LDG_PERUSAHAAN_NOS_STG` | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md), [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg; wf_recover | [m_ldg_perusahaan_nos](mappings/m_ldg_perusahaan_nos.md) |
| `C_LDG_PERUSAHAAN_PMBYN` | [m_ldg_perusahaan_pembiayaan](mappings/m_ldg_perusahaan_pembiayaan.md) | **no workflow** | - |
| `C_LDG_PERUSAHAAN_PMBYN_STG` | - | - | [m_ldg_perusahaan_pembiayaan](mappings/m_ldg_perusahaan_pembiayaan.md) |
| `C_LDG_PERUSAHAAN_SCIF` | [m_ldg_perusahaan_scif](mappings/m_ldg_perusahaan_scif.md) | **no workflow** | - |
| `C_LDG_PERUSAHAAN_SCIF_STG` | - | - | [m_ldg_perusahaan_scif](mappings/m_ldg_perusahaan_scif.md) |
| `C_LDG_PERUSAHAAN_TABGIRO` | [m_ldg_perusahaan_tabungan](mappings/m_ldg_perusahaan_tabungan.md) | **no workflow** | - |
| `C_LDG_PERUSAHAAN_TABGIRO_STG` | - | - | [m_ldg_perusahaan_tabungan](mappings/m_ldg_perusahaan_tabungan.md) |
| `C_LDG_PERUSAHAAN_WISE` | [m_ldg_perusahaan_wise](mappings/m_ldg_perusahaan_wise.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_PERUSAHAAN_WISE_STG` | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_perusahaan_wise](mappings/m_ldg_perusahaan_wise.md) |
| `C_LDG_SUPERCIF_APPIK` | [m_ldg_supercif_appik](mappings/m_ldg_supercif_appik.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_APPIK_STG` | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_supercif_appik](mappings/m_ldg_supercif_appik.md) |
| `C_LDG_SUPERCIF_BYOND` | [m_ldg_supercif_byond](mappings/m_ldg_supercif_byond.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_BYOND_STG` | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_supercif_byond](mappings/m_ldg_supercif_byond.md) |
| `C_LDG_SUPERCIF_B_SMART` | [m_ldg_supercif_b_smart](mappings/m_ldg_supercif_b_smart.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_B_SMART_STG` | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_supercif_b_smart](mappings/m_ldg_supercif_b_smart.md) |
| `C_LDG_SUPERCIF_CORE` | [m_ldg_supercif_core](mappings/m_ldg_supercif_core.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_SUPERCIF_CORE_STG` | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_supercif_core](mappings/m_ldg_supercif_core.md) |
| `C_LDG_SUPERCIF_DPST` | [m_ldg_supercif_dpst](mappings/m_ldg_supercif_dpst.md) | wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_DPST_STG` | [m_cust_all_to_ldg_deposito](mappings/m_cust_all_to_ldg_deposito.md) | wf_cust_all_to_ldg | [m_ldg_supercif_dpst](mappings/m_ldg_supercif_dpst.md) |
| `C_LDG_SUPERCIF_EXA` | [m_ldg_supercif_exa](mappings/m_ldg_supercif_exa.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_EXA_STG` | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_supercif_exa](mappings/m_ldg_supercif_exa.md) |
| `C_LDG_SUPERCIF_HC` | [m_ldg_supercif_hc](mappings/m_ldg_supercif_hc.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_HC_STG` | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_supercif_hc](mappings/m_ldg_supercif_hc.md) |
| `C_LDG_SUPERCIF_JFAST` | [m_ldg_supercif_jfast](mappings/m_ldg_supercif_jfast.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_JFAST_STG` | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_supercif_jfast](mappings/m_ldg_supercif_jfast.md) |
| `C_LDG_SUPERCIF_NOS` | [m_ldg_supercif_nos](mappings/m_ldg_supercif_nos.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_SUPERCIF_NOSM` | [m_ldg_supercif_nosm](mappings/m_ldg_supercif_nosm.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_NOSM_STG` | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | [m_ldg_supercif_nosm](mappings/m_ldg_supercif_nosm.md) |
| `C_LDG_SUPERCIF_NOS_STG` | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md), [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg; wf_recover | [m_ldg_supercif_nos](mappings/m_ldg_supercif_nos.md) |
| `C_LDG_SUPERCIF_PMBYN` | [m_ldg_supercif_pembiayaan](mappings/m_ldg_supercif_pembiayaan.md) | wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_PMBYN_STG` | [m_cust_all_to_ldg_pmbyn](mappings/m_cust_all_to_ldg_pmbyn.md) | wf_cust_all_to_ldg | [m_ldg_supercif_pembiayaan](mappings/m_ldg_supercif_pembiayaan.md) |
| `C_LDG_SUPERCIF_SCIF` | [m_ldg_supercif_scif](mappings/m_ldg_supercif_scif.md) | wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_SUPERCIF_SCIF_STG` | [m_cust_all_to_ldg_supercif](mappings/m_cust_all_to_ldg_supercif.md) | wf_cust_all_to_ldg, wf_recover_supercif | [m_ldg_supercif_scif](mappings/m_ldg_supercif_scif.md) |
| `C_LDG_SUPERCIF_TABGIRO` | [m_ldg_supercif_tabungan](mappings/m_ldg_supercif_tabungan.md) | wf_ldg_pt_dq_mdm | - |
| `C_LDG_SUPERCIF_TABGIRO_STG` | [m_cust_all_to_ldg_tabungan](mappings/m_cust_all_to_ldg_tabungan.md) | wf_cust_all_to_ldg | [m_ldg_supercif_tabungan](mappings/m_ldg_supercif_tabungan.md) |
| `C_LDG_SUPERCIF_WISE` | [m_ldg_supercif_wise](mappings/m_ldg_supercif_wise.md) | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | - |
| `C_LDG_SUPERCIF_WISE_STG` | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | [m_ldg_supercif_wise](mappings/m_ldg_supercif_wise.md) |
| `DS_ACCOUNT_SHORT` | - | - | [m_ds_account_short](mappings/m_ds_account_short.md) |
| `DS_AZ_ACCOUNT_N` | - | - | [m_ds_az_account_n](mappings/m_ds_az_account_n.md) |
| `DS_AZ_ACCOUNT_N_CLONE` | [m_ds_az_account_n](mappings/m_ds_az_account_n.md) | wf_p_clone_az_account_n | [m_int_deposito](mappings/m_int_deposito.md) |
| `DS_CIF_DUP1` | [m_ds_cif_dup](mappings/m_ds_cif_dup.md) | wf_p_clone_cif_dup | [m_int_supercif](mappings/m_int_supercif.md) |
| `DS_CIF_DUP_SINGLE` | - | - | [m_ds_cif_dup](mappings/m_ds_cif_dup.md) |
| `DS_CUSTOMER_BEN_OWNER_CLONE` | [m_ds_customer_ben_owner](mappings/m_ds_customer_ben_owner.md) | wf_p_clone_customer_ben_owner | - |
| `DS_CUSTOMER_BOARD_CLONE` | [m_ds_customer_board](mappings/m_ds_customer_board.md) | wf_p_clone_customer_board | - |
| `DS_CUSTOMER_MASTER` | - | - | [m_ds_customer_master_part](mappings/m_ds_customer_master_part.md), [m_ds_customer_master_part_except](mappings/m_ds_customer_master_part_except.md) |
| `DS_CUSTOMER_MASTER_EXISTS` | - | - | [m_ds_customer_master_check_row](mappings/m_ds_customer_master_check_row.md) |
| `DS_CUSTOMER_PARTNER_CLONE` | [m_ds_customer_partner](mappings/m_ds_customer_partner.md) | wf_p_clone_customer_partner | - |
| `DS_CUST_MSTR_CLONE_PARTITION` | [m_ds_customer_master_part](mappings/m_ds_customer_master_part.md) | wf_p_clone_customer | [Mapping](mappings/Mapping__rtCppg.md) |
| `DS_CUST_MSTR_EXCEPT` | [m_ds_customer_master_part_except](mappings/m_ds_customer_master_part_except.md) | **no workflow** | - |
| `DS_LD_LOANS_DEPOSITS_N` | - | - | [m_ds_ld_loans_deposits_n](mappings/m_ds_ld_loans_deposits_n.md) |
| `DS_LD_LOANS_DEPOSITS_N_CLONE` | [m_ds_ld_loans_deposits_n](mappings/m_ds_ld_loans_deposits_n.md) | wf_p_clone_ld_loans_deposits_n | [m_int_loan](mappings/m_int_loan.md) |
| `HIST_APPEL` | [m_repl_hist_appik](mappings/m_repl_hist_appik.md) | wf_hist_surrounding | [Mapping](mappings/Mapping__rtCppg.md), [m_prf_appel](mappings/m_prf_appel.md) |
| `HIST_BSI_SMART` | [m_repl_hist_bsi_smart](mappings/m_repl_hist_bsi_smart.md) | wf_hist_surrounding | [m_prf_bsi_smart](mappings/m_prf_bsi_smart.md) |
| `HIST_BYOND` | [m_repl_hist_byond](mappings/m_repl_hist_byond.md) | wf_hist_surrounding | [m_prf_byond](mappings/m_prf_byond.md) |
| `HIST_CORE_BANKING` | - | - | [Mapping](mappings/Mapping__rtCppg.md), [m_prf_core_banking](mappings/m_prf_core_banking.md) |
| `HIST_CORE_BANKING_2` | [Mapping](mappings/Mapping__rtCppg.md) | **no workflow** | [m_cust_all_bkp](mappings/m_cust_all_bkp.md) |
| `HIST_DEPOSITO` | [m_repl_hist_deposito](mappings/m_repl_hist_deposito.md) | wf_core_banking | - |
| `HIST_EXA` | [m_repl_hist_exa](mappings/m_repl_hist_exa.md) | wf_hist_surrounding | [Mapping](mappings/Mapping__rtCppg.md), [m_prf_exa](mappings/m_prf_exa.md) |
| `HIST_HC_ASSCEND` | [m_repl_hist_hc_asscend](mappings/m_repl_hist_hc_asscend.md) | wf_hist_surrounding | [m_prf_hc_asscend](mappings/m_prf_hc_asscend.md) |
| `HIST_HC_FCOS` | [m_repl_hist_hc_fcos](mappings/m_repl_hist_hc_fcos.md) | wf_hist_surrounding | [m_prf_hc_fcos](mappings/m_prf_hc_fcos.md) |
| `HIST_JFAST` | [m_repl_hist_jfast](mappings/m_repl_hist_jfast.md) | wf_hist_surrounding | [Mapping](mappings/Mapping__rtCppg.md), [m_prf_jfast](mappings/m_prf_jfast.md) |
| `HIST_LOAN` | [m_repl_hist_loan](mappings/m_repl_hist_loan.md) | wf_core_banking | - |
| `HIST_NOS_CILEM` | [m_repl_hist_nos_classic_cilem](mappings/m_repl_hist_nos_classic_cilem.md) | wf_hist_surrounding | [m_prf_nos_classic_cilem](mappings/m_prf_nos_classic_cilem.md) |
| `HIST_NOS_GADAI` | [m_repl_hist_nos_gadai](mappings/m_repl_hist_nos_gadai.md) | wf_hist_surrounding | [m_prf_nos_classic_gadai](mappings/m_prf_nos_classic_gadai.md) |
| `HIST_NOS_MEDINA` | [m_repl_hist_nos_medina](mappings/m_repl_hist_nos_medina.md) | wf_hist_surrounding | [m_prf_nos_medina](mappings/m_prf_nos_medina.md) |
| `HIST_NOS_MIGOL` | [m_repl_hist_nos_migol](mappings/m_repl_hist_nos_migol.md) | wf_hist_surrounding | [m_prf_nos_classic_migol](mappings/m_prf_nos_classic_migol.md) |
| `HIST_NOS_MIGOL_TOPUP` | [m_repl_hist_nos_migol_top_up](mappings/m_repl_hist_nos_migol_top_up.md) | wf_hist_surrounding | [m_prf_nos_classic_migol_topup](mappings/m_prf_nos_classic_migol_topup.md) |
| `HIST_NOS_PRAPEN` | [m_repl_hist_nos_prapen](mappings/m_repl_hist_nos_prapen.md) | wf_hist_surrounding | [m_prf_nos_classic_prapen](mappings/m_prf_nos_classic_prapen.md) |
| `HIST_NOS_SLA_REALTIME` | [m_repl_hist_sla_realtime](mappings/m_repl_hist_sla_realtime.md) | wf_hist_surrounding | [m_prf_nos_classic_realtime](mappings/m_prf_nos_classic_realtime.md) |
| `HIST_TAB_ACCOUNT` | [m_repl_hist_tabungan](mappings/m_repl_hist_tabungan.md) | **no workflow** | - |
| `HIST_WISE` | [m_repl_hist_wise](mappings/m_repl_hist_wise.md) | wf_hist_surrounding | [m_cek_wise_belum_cair](mappings/m_cek_wise_belum_cair.md), [m_prf_wise](mappings/m_prf_wise.md) |
| `JOB_LOG` | - | - | [m_job_log_status](mappings/m_job_log_status.md) |
| `LAST_UPDATE_WISE` | [m_get_last_update_date_ms](mappings/m_get_last_update_date_ms.md) | wf_source_wise | - |
| `LAS_T_APLIKASI` | - | - | [CopyOf_m_int_appel_ikurma1](mappings/CopyOf_m_int_appel_ikurma1.md), [m_int_appel_ikurma](mappings/m_int_appel_ikurma.md), [m_int_appel_ikurma_bak](mappings/m_int_appel_ikurma_bak.md) |
| `OPEN_ACCOUNT_USER` | - | - | [m_int_byond](mappings/m_int_byond.md) |
| `OSUSR_0AD_NOS_APP_DATA_PEMBIAYAAN1` | - | - | [CopyOf_m_int_nos_prapen](mappings/CopyOf_m_int_nos_prapen.md), [m_int_nos_prapen](mappings/m_int_nos_prapen.md) |
| `OSUSR_1FE_CUSTOMER` | - | - | [m_int_nos_sla_realtime](mappings/m_int_nos_sla_realtime.md) |
| `OSUSR_4DY_CUSTOMER1` | - | - | [CopyOf_m_int_nos_migol](mappings/CopyOf_m_int_nos_migol.md), [m_int_nos_migol](mappings/m_int_nos_migol.md) |
| `OSUSR_8D4_APLIKASIGADAI` | - | - | [m_int_nos_gadai](mappings/m_int_nos_gadai.md) |
| `OSUSR_L2P_APPLICA4` | - | - | [m_int_nos_medina](mappings/m_int_nos_medina.md) |
| `OSUSR_R41_APLIKASICICILEMAS` | - | - | [CopyOf_m_int_nos_classic_cilem](mappings/CopyOf_m_int_nos_classic_cilem.md), [m_int_nos_classic_cilem](mappings/m_int_nos_classic_cilem.md) |
| `OSUSR_STE_MGT_TR_CUSTOMER_PROFILE` | - | - | [m_int_nos_migol_top_up](mappings/m_int_nos_migol_top_up.md), [m_int_nos_migol_top_up_rec](mappings/m_int_nos_migol_top_up_rec.md) |
| `PRF_APPEL` | [m_prf_appel](mappings/m_prf_appel.md) | wf_profiling | - |
| `PRF_BSI_SMART` | [m_prf_bsi_smart](mappings/m_prf_bsi_smart.md) | wf_profiling | - |
| `PRF_BYOND` | [m_prf_byond](mappings/m_prf_byond.md) | wf_profiling | - |
| `PRF_CORE_BANKING` | [m_prf_core_banking](mappings/m_prf_core_banking.md) | wf_profiling | - |
| `PRF_CUSTOMER360` | [m_prf_view_customer_360_bak](mappings/m_prf_view_customer_360_bak.md) | **no workflow** | - |
| `PRF_CUSTOMER361` | [m_prf_view_customer_360](mappings/m_prf_view_customer_360.md) | wf_main, wf_main_independent, wf_main_pll ... | - |
| `PRF_EXA` | [m_prf_exa](mappings/m_prf_exa.md) | wf_profiling | - |
| `PRF_HC_ASSCEND` | [m_prf_hc_asscend](mappings/m_prf_hc_asscend.md) | wf_profiling | - |
| `PRF_HC_FCOS` | [m_prf_hc_fcos](mappings/m_prf_hc_fcos.md) | wf_profiling | - |
| `PRF_JFAST` | [m_prf_jfast](mappings/m_prf_jfast.md) | wf_profiling | - |
| `PRF_NOS_CLASSIC_CILEM` | [m_prf_nos_classic_cilem](mappings/m_prf_nos_classic_cilem.md) | wf_profiling | - |
| `PRF_NOS_CLASSIC_GADAI` | [m_prf_nos_classic_gadai](mappings/m_prf_nos_classic_gadai.md) | wf_profiling | - |
| `PRF_NOS_CLASSIC_MIGOL` | [m_prf_nos_classic_migol](mappings/m_prf_nos_classic_migol.md) | wf_profiling | - |
| `PRF_NOS_CLASSIC_MIGOL_TOPUP` | [m_prf_nos_classic_migol_topup](mappings/m_prf_nos_classic_migol_topup.md) | wf_profiling | - |
| `PRF_NOS_CLASSIC_PRAPEN` | [m_prf_nos_classic_prapen](mappings/m_prf_nos_classic_prapen.md) | wf_profiling | - |
| `PRF_NOS_CLASSIC_REALTIME` | [m_prf_nos_classic_realtime](mappings/m_prf_nos_classic_realtime.md) | wf_profiling | - |
| `PRF_NOS_MEDINA` | [m_prf_nos_medina](mappings/m_prf_nos_medina.md) | wf_profiling | - |
| `PRF_WISE` | [m_prf_wise](mappings/m_prf_wise.md) | wf_profiling | - |
| `P_GLOBAL_PARAM` | - | - | [m_ds_cif_dup_exists](mappings/m_ds_cif_dup_exists.md) |
| `region_city` | - | - | [m_region_city](mappings/m_region_city.md) |
| `REGION_CITY_BSI_SMART` | [m_region_city](mappings/m_region_city.md) | wf_source_bsi_smart | - |
| `region_province` | - | - | [m_region_province](mappings/m_region_province.md) |
| `REGION_PROVINCE_BSI_SMART` | [m_region_province](mappings/m_region_province.md) | wf_source_bsi_smart | - |
| `REG_CIF_ACCOUNT` | - | - | [m_int_exa](mappings/m_int_exa.md) |
| `REPL_APPEL` | [m_int_appel_ikurma](mappings/m_int_appel_ikurma.md), [m_int_appel_ikurma_bak](mappings/m_int_appel_ikurma_bak.md) | **no workflow**; wf_source_appik | [Mapping](mappings/Mapping__rtCppg.md), [m_APPEL](mappings/m_APPEL.md), [m_repl_hist_appik](mappings/m_repl_hist_appik.md) |
| `REPL_APPEL_CAIR` | [CopyOf_m_int_appel_ikurma1](mappings/CopyOf_m_int_appel_ikurma1.md), [Mapping](mappings/Mapping__rtCppg.md) | **no workflow** | - |
| `REPL_BSI_SMART` | [m_int_bsi_smart](mappings/m_int_bsi_smart.md), [m_int_bsi_smart_old](mappings/m_int_bsi_smart_old.md) | **no workflow**; wf_source_bsi_smart | [m_BSI_SMART](mappings/m_BSI_SMART.md), [m_repl_hist_bsi_smart](mappings/m_repl_hist_bsi_smart.md) |
| `REPL_BYOND` | [m_int_byond](mappings/m_int_byond.md) | wf_source_byond | [m_BYOND](mappings/m_BYOND.md), [m_repl_hist_byond](mappings/m_repl_hist_byond.md) |
| `REPL_CORE_BANKING` | [m_rec_wise](mappings/m_rec_wise.md) | **no workflow** | [m_CORE_BANKING](mappings/m_CORE_BANKING.md) |
| `REPL_CORE_BANKING1` | - | - | [Mapping1](mappings/Mapping1__5hrAWg.md), [m_rec_core_banking](mappings/m_rec_core_banking.md), [m_rec_wise](mappings/m_rec_wise.md) |
| `REPL_CORE_BANKING_2` | [m_rec_core_banking](mappings/m_rec_core_banking.md) | **no workflow** | - |
| `REPL_CORE_BANKING_BU` | [Mapping1](mappings/Mapping1__5hrAWg.md) | CopyOf_wf_cust_all_to_ldg | - |
| `REPL_DEPOSITO` | [m_int_deposito](mappings/m_int_deposito.md) | wf_core_banking | [m_DEPOSITO](mappings/m_DEPOSITO.md), [m_repl_hist_deposito](mappings/m_repl_hist_deposito.md) |
| `REPL_EXA` | [m_int_exa](mappings/m_int_exa.md) | wf_source_exa | [m_EXA](mappings/m_EXA.md), [m_repl_hist_exa](mappings/m_repl_hist_exa.md) |
| `REPL_HC_ASSCEND` | [CopyOf_m_int_hc_asscend](mappings/CopyOf_m_int_hc_asscend.md), [Mapping](mappings/Mapping__rtCppg.md), [m_int_hc_asscend](mappings/m_int_hc_asscend.md) | **no workflow**; wf_source_hc_asscend | [m_HC_ASSCEND](mappings/m_HC_ASSCEND.md), [m_repl_hist_hc_asscend](mappings/m_repl_hist_hc_asscend.md) |
| `REPL_HC_FCOS` | [m_int_fcos](mappings/m_int_fcos.md) | wf_source_fcos | [m_HC_FCOS](mappings/m_HC_FCOS.md), [m_repl_hist_hc_fcos](mappings/m_repl_hist_hc_fcos.md) |
| `REPL_JFAST` | [m_int_jfast](mappings/m_int_jfast.md) | wf_source_jfast | [m_JFAST](mappings/m_JFAST.md), [m_repl_hist_jfast](mappings/m_repl_hist_jfast.md) |
| `REPL_LOAN` | [m_int_loan](mappings/m_int_loan.md) | wf_core_banking | [m_LOAN](mappings/m_LOAN.md), [m_repl_hist_loan](mappings/m_repl_hist_loan.md) |
| `REPL_NOS_CILEM` | [CopyOf_m_int_nos_classic_cilem](mappings/CopyOf_m_int_nos_classic_cilem.md), [m_int_nos_classic_cilem](mappings/m_int_nos_classic_cilem.md) | **no workflow**; wf_source_nos_cicil_emas | [m_NOS_CLASSIC_CILEM](mappings/m_NOS_CLASSIC_CILEM.md), [m_repl_hist_nos_classic_cilem](mappings/m_repl_hist_nos_classic_cilem.md) |
| `REPL_NOS_GADAI` | [m_int_nos_gadai](mappings/m_int_nos_gadai.md) | wf_source_nos_gadai | [m_NOS_CLASSIC_GADAI](mappings/m_NOS_CLASSIC_GADAI.md), [m_repl_hist_nos_gadai](mappings/m_repl_hist_nos_gadai.md) |
| `REPL_NOS_MEDINA` | [m_int_nos_medina](mappings/m_int_nos_medina.md) | wf_source_nos_medina | [m_NOS_MEDINA](mappings/m_NOS_MEDINA.md), [m_repl_hist_nos_medina](mappings/m_repl_hist_nos_medina.md) |
| `REPL_NOS_MIGOL` | [CopyOf_m_int_nos_migol](mappings/CopyOf_m_int_nos_migol.md), [m_int_nos_migol](mappings/m_int_nos_migol.md) | **no workflow**; wf_source_nos_migol | [m_NOS_CLASSIC_MIGOL](mappings/m_NOS_CLASSIC_MIGOL.md), [m_repl_hist_nos_migol](mappings/m_repl_hist_nos_migol.md) |
| `REPL_NOS_MIGOL_TOPUP` | [m_int_nos_migol_top_up](mappings/m_int_nos_migol_top_up.md), [m_int_nos_migol_top_up_rec](mappings/m_int_nos_migol_top_up_rec.md) | wf_recover; wf_source_nos_migol_top_up | [m_NOS_CLASSIC_MIGOL_TOPUP](mappings/m_NOS_CLASSIC_MIGOL_TOPUP.md), [m_repl_hist_nos_migol_top_up](mappings/m_repl_hist_nos_migol_top_up.md) |
| `REPL_NOS_PRAPEN` | [CopyOf_m_int_nos_prapen](mappings/CopyOf_m_int_nos_prapen.md), [m_int_nos_prapen](mappings/m_int_nos_prapen.md) | **no workflow**; wf_source_nos_prapen | [m_NOS_CLASSIC_PRAPEN](mappings/m_NOS_CLASSIC_PRAPEN.md), [m_repl_hist_nos_prapen](mappings/m_repl_hist_nos_prapen.md) |
| `REPL_NOS_SLA_REALTIME` | [m_int_nos_sla_realtime](mappings/m_int_nos_sla_realtime.md) | wf_source_nos_sla_realtime | [m_NOS_CLASSIC_REALTIME](mappings/m_NOS_CLASSIC_REALTIME.md), [m_repl_hist_sla_realtime](mappings/m_repl_hist_sla_realtime.md) |
| `REPL_SUPERCIF` | - | - | [m_SUPERCIF](mappings/m_SUPERCIF.md) |
| `REPL_SUPERCIF_SINGLE` | [m_int_supercif](mappings/m_int_supercif.md) | wf_core_banking | - |
| `REPL_TAB_ACCOUNT` | [m_int_tabungan](mappings/m_int_tabungan.md) | wf_core_banking | [m_TAB_ACCOUNT](mappings/m_TAB_ACCOUNT.md), [m_repl_hist_tabungan](mappings/m_repl_hist_tabungan.md) |
| `REPL_WISE` | [m_int_wise](mappings/m_int_wise.md) | wf_recover, wf_source_wise | [m_WISE](mappings/m_WISE.md), [m_repl_hist_wise](mappings/m_repl_hist_wise.md) |
| `REPL_WISE_CLONE` | [m_wise_clone](mappings/m_wise_clone.md), [m_wise_clone_rec](mappings/m_wise_clone_rec.md) | wf_recover; wf_source_wise | - |
| `SCMCUSTPHC1` | - | - | [CopyOf_m_int_hc_asscend](mappings/CopyOf_m_int_hc_asscend.md), [Mapping](mappings/Mapping__rtCppg.md), [m_int_hc_asscend](mappings/m_int_hc_asscend.md) |
| `STG_APPEL` | [m_APPEL](mappings/m_APPEL.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_BSI_SMART` | [m_BSI_SMART](mappings/m_BSI_SMART.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_BYOND` | [m_BYOND](mappings/m_BYOND.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_CORE_BANKING` | [m_CORE_BANKING](mappings/m_CORE_BANKING.md) | wf_data_cleansing, wf_recover | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md), [m_cust_all_rec](mappings/m_cust_all_rec.md) |
| `STG_DEPOSITO` | [m_DEPOSITO](mappings/m_DEPOSITO.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_EXA` | [m_EXA](mappings/m_EXA.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_HC_ASSCEND` | [m_HC_ASSCEND](mappings/m_HC_ASSCEND.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_HC_FCOS` | [m_HC_FCOS](mappings/m_HC_FCOS.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_JFAST` | [m_JFAST](mappings/m_JFAST.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_LOAN` | [m_LOAN](mappings/m_LOAN.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_NOS_CLASSIC_CILEM` | [m_NOS_CLASSIC_CILEM](mappings/m_NOS_CLASSIC_CILEM.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_NOS_CLASSIC_GADAI` | [m_NOS_CLASSIC_GADAI](mappings/m_NOS_CLASSIC_GADAI.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_NOS_CLASSIC_MIGOL` | [m_NOS_CLASSIC_MIGOL](mappings/m_NOS_CLASSIC_MIGOL.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_NOS_CLASSIC_MIGOL_TOPUP` | [m_NOS_CLASSIC_MIGOL_TOPUP](mappings/m_NOS_CLASSIC_MIGOL_TOPUP.md) | wf_data_cleansing, wf_recover | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md), [m_cust_all_rec](mappings/m_cust_all_rec.md) |
| `STG_NOS_CLASSIC_PRAPEN` | [m_NOS_CLASSIC_PRAPEN](mappings/m_NOS_CLASSIC_PRAPEN.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_NOS_CLASSIC_REALTIME` | [m_NOS_CLASSIC_REALTIME](mappings/m_NOS_CLASSIC_REALTIME.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_NOS_MEDINA` | [m_NOS_MEDINA](mappings/m_NOS_MEDINA.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_SUPERCIF` | [m_SUPERCIF](mappings/m_SUPERCIF.md) | wf_data_cleansing, wf_recover_supercif | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md), [m_cust_all_superif](mappings/m_cust_all_superif.md) |
| `STG_TAB_ACCOUNT` | [m_TAB_ACCOUNT](mappings/m_TAB_ACCOUNT.md) | wf_data_cleansing | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md) |
| `STG_WISE` | [m_WISE](mappings/m_WISE.md) | wf_data_cleansing, wf_recover | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md), [m_cust_all](mappings/m_cust_all.md), [m_cust_all_rec](mappings/m_cust_all_rec.md) |
| `TABLE_REFRESH_CONTROL` | [CopyOf_m_int_hc_asscend](mappings/CopyOf_m_int_hc_asscend.md), [CopyOf_m_int_nos_prapen](mappings/CopyOf_m_int_nos_prapen.md), [m_ds_customer_master_maxdate](mappings/m_ds_customer_master_maxdate.md), [m_int_appel_ikurma](mappings/m_int_appel_ikurma.md) (+19) | **no workflow**; wf_core_banking; wf_customer; wf_source_appik; wf_source_bsi_smart; wf_so | [m_get_last_update_date](mappings/m_get_last_update_date.md), [m_get_last_update_date_ms](mappings/m_get_last_update_date_ms.md) |
| `TBL_APLIKASI` | - | - | [m_wise_clone](mappings/m_wise_clone.md), [m_wise_clone_rec](mappings/m_wise_clone_rec.md) |
| `TBL_KABUPATEN` | - | - | [m_int_wise](mappings/m_int_wise.md) |
| `TBL_KECAMATAN` | - | - | [m_int_wise](mappings/m_int_wise.md) |
| `TBL_KELURAHAN` | - | - | [m_int_wise](mappings/m_int_wise.md) |
| `TBL_LOOKUP` | - | - | [m_int_wise](mappings/m_int_wise.md) |
| `TBL_PROVINSI` | - | - | [m_int_wise](mappings/m_int_wise.md) |
| `T_MAX_UPDATE_CORE` | - | - | [m_ds_customer_master_maxdate](mappings/m_ds_customer_master_maxdate.md) |
| `VIEW_CUSTOMER360` | - | - | [m_prf_view_customer_360](mappings/m_prf_view_customer_360.md), [m_prf_view_customer_360_bak](mappings/m_prf_view_customer_360_bak.md) |
| `VW_DS_ACCOUNT_SHORT_CLONE` | [m_ds_account_short](mappings/m_ds_account_short.md) | wf_p_clone_account_short | [m_int_tabungan](mappings/m_int_tabungan.md) |
| `V_REPL_WISE_CLONE` | - | - | [m_int_wise](mappings/m_int_wise.md) |
| `V_WORKFLOW_STATUS` | - | - | [m_get_wf_clone_status](mappings/m_get_wf_clone_status.md), [m_get_wf_status](mappings/m_get_wf_status.md), [m_insert_wf_status](mappings/m_insert_wf_status.md) |
| `WF_STATUS` | [m_insert_wf_status](mappings/m_insert_wf_status.md) | wf_source_customer | [m_cek_status_dwh_repl](mappings/m_cek_status_dwh_repl.md) |
| `WISE_BELUM_CAIR` | [m_cek_wise_belum_cair](mappings/m_cek_wise_belum_cair.md) | **no workflow** | [m_wise_belum_cair](mappings/m_wise_belum_cair.md) |
| `WISE_BELUM_CAIR_CMX` | [m_wise_belum_cair](mappings/m_wise_belum_cair.md) | **no workflow** | - |
| `WORKFLOW_RUNNING_STATUS` | [m_write_status](mappings/m_write_status.md) | wf_core_banking, wf_cust_all_to_ldg, wf_data_cleansing ... | - |
| `WORKFLOW_RUNNING_STATUS_CORE` | - | - | [m_customer_status](mappings/m_customer_status.md) |

## Findings that can explain a failure

Findings are numbered by severity and renumbered on each run. Search by title in [08](08_Findings_and_Recommendations.md).

| ID | Severity | Title | Objects |
|---|---|---|---|
| F-01 | Critical | Plaintext password stored in workflow variable | wf_main |
| F-02 | High | Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables | m_cust_all, m_ldg_customer_appik, m_ldg_customer_b_smart, m_ldg_customer_byond ... |
| F-03 | High | SQL override column order differs from source port order (values bound to the wrong port) | m_NOS_CLASSIC_GADAI, m_int_bsi_smart_old |
| F-05 | High | Batch orchestration runs as the domain Administrator account | wf_main |
| F-06 | Medium | Environment markers are inconsistent (workflows point at more than one environment) | wf_main, wf_run_maping |
| F-07 | Medium | CUSTOMER_ALL.DATE_OPEN_CIF is never populated; the date is routed into TANGGAL_CIF instead | m_cust_all |
| F-08 | Medium | CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE has no source | CopyOf_m_cust_all, m_cust_all, m_cust_all_rec, m_cust_all_superif |
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) | CopyOf_mpl_alamat_new, mpl_alamat, mpl_alamat_gabungan, mpl_alamat_new ... |
| F-10 | Medium | NOT NULL ROWID_OBJECT is not mapped in 79 targets (94 mapping/target pairs) | CopyOf_m_cust_all, m_cust_all, m_cust_all_nvl, m_cust_all_nvl_ASSCEND ... |
| F-11 | Medium | Profiling column R_INDV_NMR_IDENTITAS_PSNGN has no source in 1 of 18 m_prf_* mappings | m_prf_view_customer_360_bak |
| F-12 | Medium | Source precision larger than target column precision (possible truncation) | CopyOf_m_cust_all, CopyOf_m_int_appel_ikurma1, CopyOf_m_int_nos_prapen, m_SUPERCIF ... |
| F-13 | Medium | String assigned to DATE column without an explicit TO_DATE (implicit conversion) | CopyOf_m_int_nos_classic_cilem, m_int_bsi_smart_old, m_int_exa, m_int_nos_classic_cilem ... |
| F-14 | Medium | Unconnected input ports feed downstream logic (always NULL) | CopyOf_m_cust_all, CopyOf_m_int_hc_asscend, m_cust_all, m_cust_all_rec |
| F-15 | Medium | Update-else-insert targets have no primary key defined in the table definition | m_repl_hist_appik, m_repl_hist_bsi_smart, m_repl_hist_byond, m_repl_hist_deposito ... |
| F-19 | Medium | Recovery is on, but some mapping tasks are marked not restartable | wf_customer, wf_data_cleansing, wf_source_appik, wf_source_byond ... |
| F-20 | Medium | Workflows that are not part of any application (cannot be deployed/started by infacmd wfs) | CopyOf_wf_cust_all_to_ldg, CopyOf_wf_ldg_pt_dq_mdm, wf_main, wf_source_bsi_smart_old |
| F-21 | Medium | infacmd calls name an application or a workflow that is not in this export | wf_main, wf_main_independent, wf_run_maping |

## What this guide cannot tell you

* **What happened in a run.** There are no logs, timings, row counts or error messages in the export. Read the Developer / Monitor logs on the domain.
* **What a stored procedure does.** Several steps run `CALL SP_...` from a pre/post SQL; the procedure bodies are not in the export.
* **Whether the names exist in the target domain.** Applications and workflows named in commands may be deployed elsewhere.
* **Data values.** A truncation or conversion finding says a value *could* be cut; it takes a query on the data to know.

---
_MDM_BSI-DOC-11 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
