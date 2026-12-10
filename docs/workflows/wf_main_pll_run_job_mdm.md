# Workflow `wf_main_pll_run_job_mdm`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_main_pll_run_job_mdm |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | App_Main_Process |
| Tasks | Start 1, End 1, Command 2, Mapping 1 |
| Sequence flows | 4 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nct_run_job_mdm["ct_run_job_mdm"]
  nm_prf_view_customer_360[["m_prf_view_customer_360"]]
  nct_profiling_customer360["ct_profiling_customer360"]
  nStart_Event --> nct_run_job_mdm
  nct_run_job_mdm --> nm_prf_view_customer_360
  nm_prf_view_customer_360 --> nct_profiling_customer360
  nct_profiling_customer360 --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_user | string | Administrator |
| v_apps_name | string | App_Main_Process |
| v_service_name | string | INFA_BSI_DIS_PROD |
| v_domain_name | string | INFA_BSI_PROD |
| v_at_status_surr | integer |  |
| v_at_status_dq | integer |  |
| v_at_status_cust_all | integer |  |
| v_at_status_dq_mdm | integer |  |
| v_status_byond | integer |  |
| v_status_exa | integer |  |
| v_status_bsi_smart | integer |  |
| v_status_appik | integer |  |
| v_status_nos_migol | integer |  |
| v_status_hc_asscend | integer |  |
| v_status_nos_migol_top | integer |  |
| v_status_nos_sla | integer |  |
| v_status_nos_medina | integer |  |
| v_status_hc_fcos | integer |  |
| v_status_nos_gadai | integer |  |
| v_status_nos_cilem | integer |  |
| v_status_wise | integer |  |
| v_status_jfast | integer |  |
| v_status_nos_prapen | integer |  |
| v_status_dq | integer |  |
| v_status_custall | integer |  |
| v_status_clone_dwh_dev | integer |  |
| v_at_status_clone_dwh_dev | integer |  |
| v_status_core_banking | integer |  |
| v_at_status_core_banking | integer |  |
| v_status_ldg_dq_mdm | integer |  |
| v_at_status_ldg_dq_mdm | integer |  |
| v_status_wf_customer | integer |  |
| v_at_status_wf_customer | integer |  |
| v_exit_code | integer |  |
| v_stdout | string |  |
| v_mrs_name | string | INFA_BSI_MRS_PROD |
| v_jumlah | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| ct_run_job_mdm | Command | 'source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_run_job_mdm -w' |
| m_prf_view_customer_360 | Mapping | runs mapping 'm_prf_view_customer_360' |
| ct_profiling_customer360 | Command | 'source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_VIEW_CUSTOMER360" -w true' |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | ct_run_job_mdm |  |  |
| ct_run_job_mdm | m_prf_view_customer_360 |  |  |
| m_prf_view_customer_360 | ct_profiling_customer360 |  |  |
| ct_profiling_customer360 | End_Event |  |  |

---
_MDM_BSI-WF-wf_main_pll_run_job_mdm | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
