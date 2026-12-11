# Workflow `wf_main_pll`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_main_pll |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | App_Main_Process |
| Tasks | Start 1, End 5, Command 11, Mapping 6, Assignment 3, ExclusiveGateway 5, ParallelAndGateway 1 |
| Sequence flows | 32 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 37 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nct_cust_all["ct_cust_all"]
  nct_ldg_dq_mdm["ct_ldg_dq_mdm"]
  nct_data_cleansing["ct_data_cleansing"]
  nm_get_wf_data_cleansing_status[["m_get_wf_data_cleansing_status"]]
  nat_status_dq("at_status_dq")
  nExclusive_Gateway3{"Exclusive_Gateway3"}
  nct_failed_dq["ct_failed_dq"]
  nTerminate_Event_Dq(("Terminate_Event_Dq"))
  nm_get_wf_cust_all_to_ldg_status[["m_get_wf_cust_all_to_ldg_status"]]
  nat_status_cust_all("at_status_cust_all")
  nExclusive_Gateway4{"Exclusive_Gateway4"}
  nct_failed_custall["ct_failed_custall"]
  nTerminate_Event_Custall(("Terminate_Event_Custall"))
  nm_get_wf_status_ldg_dq_mdm[["m_get_wf_status_ldg_dq_mdm"]]
  nat_status_dq_mdm("at_status_dq_mdm")
  nExclusive_Gateway7{"Exclusive_Gateway7"}
  nct_failed_dq_mdm["ct_failed_dq_mdm"]
  nTerminate_Event_Ldg_dq_mdm(("Terminate_Event_Ldg_dq_mdm"))
  nct_run_job_mdm["ct_run_job_mdm"]
  nm_prf_view_customer_360[["m_prf_view_customer_360"]]
  nct_profiling_customer360["ct_profiling_customer360"]
  nct_hist_surrounding["ct_hist_surrounding"]
  nm_cek_status_dwh_repl[["m_cek_status_dwh_repl"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nTerminate_Event(("Terminate_Event"))
  nct_pause_sch_run_wf_main["ct_pause_sch_run_wf_main"]
  nm_write_status[["m_write_status"]]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nct_profiling_n_table_analisa["ct_profiling_n_table_analisa"]
  nExclusive_Gateway8{"Exclusive_Gateway8"}
  nStart_Event --> nm_cek_status_dwh_repl
  nct_cust_all --> nm_get_wf_cust_all_to_ldg_status
  nct_ldg_dq_mdm --> nm_get_wf_status_ldg_dq_mdm
  nct_data_cleansing --> nm_get_wf_data_cleansing_status
  nm_get_wf_data_cleansing_status --> nat_status_dq
  nat_status_dq --> nExclusive_Gateway3
  nExclusive_Gateway3 -->|"v_at_status_dq=1"| nct_cust_all
  nExclusive_Gateway3 -->|"v_at_status_dq=0"| nct_failed_dq
  nct_failed_dq --> nTerminate_Event_Dq
  nm_get_wf_cust_all_to_ldg_status --> nat_status_cust_all
  nat_status_cust_all --> nExclusive_Gateway4
  nExclusive_Gateway4 -->|"v_at_status_cust_all=1"| nct_ldg_dq_mdm
  nExclusive_Gateway4 -->|"v_at_status_cust_all=0"| nct_failed_custall
  nct_failed_custall --> nTerminate_Event_Custall
  nm_get_wf_status_ldg_dq_mdm --> nat_status_dq_mdm
  nat_status_dq_mdm --> nExclusive_Gateway7
  nExclusive_Gateway7 -->|"v_at_status_ldg_dq_mdm=0"| nct_failed_dq_mdm
  nExclusive_Gateway7 -->|"v_at_status_ldg_dq_mdm=1"| nInclusive_Gateway
  nct_failed_dq_mdm --> nTerminate_Event_Ldg_dq_mdm
  nct_run_job_mdm --> nm_prf_view_customer_360
  nm_prf_view_customer_360 --> nct_profiling_customer360
  nct_profiling_customer360 --> nExclusive_Gateway8
  nct_hist_surrounding --> nct_data_cleansing
  nm_cek_status_dwh_repl --> nExclusive_Gateway
  nExclusive_Gateway -->|"v_jumlah=2"| nct_pause_sch_run_wf_main
  nExclusive_Gateway -->|"v_jumlah<>2"| nm_write_status
  nct_pause_sch_run_wf_main --> nct_hist_surrounding
  nm_write_status --> nTerminate_Event
  nInclusive_Gateway --> nct_profiling_n_table_analisa
  nInclusive_Gateway -->|default| nct_run_job_mdm
  nct_profiling_n_table_analisa --> nExclusive_Gateway8
  nExclusive_Gateway8 --> nEnd_Event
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
| ct_cust_all | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_cust_all_to_ldg -w` |
| ct_ldg_dq_mdm | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_ldg_pt_dq_mdm -w` |
| ct_data_cleansing | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_data_cleansing -w` |
| m_get_wf_data_cleansing_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_dq | Assignment | `IIF($var:v_status_dq=1,1,0)` |
| Exclusive_Gateway3 | ExclusiveGateway |  |
| ct_failed_dq | Command | `echo "wf_data_cleansing FAILED" > /home/infadq_bsi/status_wf/wf_data_cleansing.log` |
| Terminate_Event_Dq | End |  |
| m_get_wf_cust_all_to_ldg_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_cust_all | Assignment | `IIF($var:v_status_custall=1,1,0)` |
| Exclusive_Gateway4 | ExclusiveGateway |  |
| ct_failed_custall | Command | `echo "wf_cust_all_to_ldg FAILED" > /home/infadq_bsi/status_wf/wf_cust_all_to_ldg.log` |
| Terminate_Event_Custall | End |  |
| m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| at_status_dq_mdm | Assignment | `IIF($var:v_status_ldg_dq_mdm=1,1,0)` |
| Exclusive_Gateway7 | ExclusiveGateway |  |
| ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| Terminate_Event_Ldg_dq_mdm | End |  |
| ct_run_job_mdm | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_run_job_mdm -w` |
| m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| ct_profiling_customer360 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_VIEW_CUSTOMER360" -w true` |
| ct_hist_surrounding | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_hist_surrounding -w` |
| m_cek_status_dwh_repl | Mapping | runs mapping `m_cek_status_dwh_repl` |
| Exclusive_Gateway | ExclusiveGateway |  |
| Terminate_Event | End |  |
| ct_pause_sch_run_wf_main | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_run_wf_main` |
| m_write_status | Mapping | runs mapping `m_write_status` |
| Inclusive_Gateway | ParallelAndGateway |  |
| ct_profiling_n_table_analisa | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_profiling -w` |
| Exclusive_Gateway8 | ExclusiveGateway |  |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event_Dq | End mode | TERMINATED |
| Terminate_Event_Custall | End mode | TERMINATED |
| Terminate_Event_Ldg_dq_mdm | End mode | TERMINATED |
| Terminate_Event | End mode | TERMINATED |
| (all 6 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 6 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (3 mapping tasks) | Session log name differs from the task name | m_get_wf_data_cleansing_status -> m_get_wf_status, m_get_wf_cust_all_to_ldg_status -> m_get_wf_status, m_get_wf_status_ldg_dq_mdm -> m_get_wf_status |
| (all 11 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| ct_cust_all and 389 more | input | v_user | ${var:v_user} | Variable |
| ct_cust_all and 323 more | input | v_service_name | ${var:v_service_name} | Variable |
| ct_cust_all and 336 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| ct_cust_all and 285 more | input | v_apps_name | ${var:v_apps_name} | Variable |
| m_get_wf_data_cleansing_status and 5 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_wf_data_cleansing_status | input | P_WF_NAME | wf_data_cleansing | Literal |
| m_get_wf_data_cleansing_status | output | o_wf_status | v_status_dq | mapping output |
| at_status_dq | output | ExpressionName | v_at_status_dq | expression |
| m_get_wf_cust_all_to_ldg_status | input | P_WF_NAME | wf_cust_all_to_ldg | Literal |
| m_get_wf_cust_all_to_ldg_status | output | o_wf_status | v_status_custall | mapping output |
| at_status_cust_all | output | ExpressionName | v_at_status_cust_all | expression |
| m_get_wf_status_ldg_dq_mdm | input | P_WF_NAME | wf_ldg_pt_dq_mdm | Literal |
| m_get_wf_status_ldg_dq_mdm | output | o_wf_status | v_status_ldg_dq_mdm | mapping output |
| at_status_dq_mdm | output | ExpressionName | v_at_status_ldg_dq_mdm | expression |
| ct_profiling_customer360 and 10 more | input | v_mrs_name | ${var:v_mrs_name} | Variable |
| m_cek_status_dwh_repl | output | o_jumlah | v_jumlah | mapping output |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| m_write_status | input | p_status | ABORTED | Literal |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_cek_status_dwh_repl |  |  |
| ct_cust_all | m_get_wf_cust_all_to_ldg_status |  |  |
| ct_ldg_dq_mdm | m_get_wf_status_ldg_dq_mdm |  |  |
| ct_data_cleansing | m_get_wf_data_cleansing_status |  |  |
| m_get_wf_data_cleansing_status | at_status_dq |  |  |
| at_status_dq | Exclusive_Gateway3 |  |  |
| Exclusive_Gateway3 | ct_cust_all | $var:v_at_status_dq=1 | yes |
| Exclusive_Gateway3 | ct_failed_dq | $var:v_at_status_dq=0 |  |
| ct_failed_dq | Terminate_Event_Dq |  |  |
| m_get_wf_cust_all_to_ldg_status | at_status_cust_all |  |  |
| at_status_cust_all | Exclusive_Gateway4 |  |  |
| Exclusive_Gateway4 | ct_ldg_dq_mdm | $var:v_at_status_cust_all=1 | yes |
| Exclusive_Gateway4 | ct_failed_custall | $var:v_at_status_cust_all=0 |  |
| ct_failed_custall | Terminate_Event_Custall |  |  |
| m_get_wf_status_ldg_dq_mdm | at_status_dq_mdm |  |  |
| at_status_dq_mdm | Exclusive_Gateway7 |  |  |
| Exclusive_Gateway7 | ct_failed_dq_mdm | $var:v_at_status_ldg_dq_mdm=0 |  |
| Exclusive_Gateway7 | Inclusive_Gateway | $var:v_at_status_ldg_dq_mdm=1 | yes |
| ct_failed_dq_mdm | Terminate_Event_Ldg_dq_mdm |  |  |
| ct_run_job_mdm | m_prf_view_customer_360 |  |  |
| m_prf_view_customer_360 | ct_profiling_customer360 |  |  |
| ct_profiling_customer360 | Exclusive_Gateway8 |  |  |
| ct_hist_surrounding | ct_data_cleansing |  |  |
| m_cek_status_dwh_repl | Exclusive_Gateway |  |  |
| Exclusive_Gateway | ct_pause_sch_run_wf_main | $var:v_jumlah=2 | yes |
| Exclusive_Gateway | m_write_status | $var:v_jumlah<>2 |  |
| ct_pause_sch_run_wf_main | ct_hist_surrounding |  |  |
| m_write_status | Terminate_Event |  |  |
| Inclusive_Gateway | ct_profiling_n_table_analisa |  |  |
| Inclusive_Gateway | ct_run_job_mdm |  | yes |
| ct_profiling_n_table_analisa | Exclusive_Gateway8 |  |  |
| Exclusive_Gateway8 | End_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_main_pll | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
