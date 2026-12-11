# Workflow `wf_main`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_main |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | **none** |
| Tasks | Start 1, End 9, Command 33, ParallelAndGateway 2, ExclusiveGateway 10, Mapping 23, Assignment 7 |
| Sequence flows | 99 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | (not set) |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 37 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nct_run_wise["ct_run_wise"]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nct_run_nos_cicil_emas["ct_run_nos_cicil_emas"]
  nct_run_nos_gadai["ct_run_nos_gadai"]
  nct_run_nos_prapen["ct_run_nos_prapen"]
  nct_run_hc_fcos["ct_run_hc_fcos"]
  nct_run_nos_medina["ct_run_nos_medina"]
  nct_run_nos_sla_realtime["ct_run_nos_sla_realtime"]
  nct_run_nos_migol_top_up["ct_run_nos_migol_top_up"]
  nct_run_hc_asscend["ct_run_hc_asscend"]
  nct_run_nos_migol["ct_run_nos_migol"]
  nct_run_appik["ct_run_appik"]
  nct_run_jfast["ct_run_jfast"]
  nct_run_bsi_smart["ct_run_bsi_smart"]
  nct_run_exa["ct_run_exa"]
  nct_run_byond["ct_run_byond"]
  nct_cust_all["ct_cust_all"]
  nct_ldg_dq_mdm["ct_ldg_dq_mdm"]
  nct_data_cleansing["ct_data_cleansing"]
  nm_get_wf_byond_status[["m_get_wf_byond_status"]]
  nm_get_wf_exa_status[["m_get_wf_exa_status"]]
  nm_get_wf_bsi_smart_status[["m_get_wf_bsi_smart_status"]]
  nm_get_wf_jfast_status[["m_get_wf_jfast_status"]]
  nm_get_wf_appik_status[["m_get_wf_appik_status"]]
  nm_get_wf_nos_migol_status[["m_get_wf_nos_migol_status"]]
  nm_get_wf_hc_asscend_status[["m_get_wf_hc_asscend_status"]]
  nm_get_wf_nos_migol_top_up_status[["m_get_wf_nos_migol_top_up_status"]]
  nm_get_wf_nos_sla_realtime_status[["m_get_wf_nos_sla_realtime_status"]]
  nm_get_wf_nos_medina_status[["m_get_wf_nos_medina_status"]]
  nm_get_wf_hc_fcos_status[["m_get_wf_hc_fcos_status"]]
  nm_get_wf_nos_gadai_status[["m_get_wf_nos_gadai_status"]]
  nm_get_wf_nos_cicil_emas_status[["m_get_wf_nos_cicil_emas_status"]]
  nm_get_wf_wise_status[["m_get_wf_wise_status"]]
  nm_get_wf_nos_prapen_status[["m_get_wf_nos_prapen_status"]]
  nat_status_surr("at_status_surr")
  nExclusive_Gateway2{"Exclusive_Gateway2"}
  nct_failed_surr["ct_failed_surr"]
  nTerminate_Event_Surr(("Terminate_Event_Surr"))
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
  nct_run_clone_dwh["ct_run_clone_dwh"]
  nm_get_wf_clone_dwh_dev_status[["m_get_wf_clone_dwh_dev_status"]]
  nat_status_clone_dwh_dev("at_status_clone_dwh_dev")
  nExclusive_Gateway5{"Exclusive_Gateway5"}
  nct_failed_clone_dwh_dev["ct_failed_clone_dwh_dev"]
  nTerminate_Event_Clone_Dwh_Dev(("Terminate_Event_Clone_Dwh_Dev"))
  nct_run_wf_core_banking["ct_run_wf_core_banking"]
  nm_get_wf_core_banking_status[["m_get_wf_core_banking_status"]]
  nat_status_core_banking("at_status_core_banking")
  nExclusive_Gateway6{"Exclusive_Gateway6"}
  nct_failed_core_banking["ct_failed_core_banking"]
  nTerminate_Event_Core_Banking(("Terminate_Event_Core_Banking"))
  nm_get_wf_status_ldg_dq_mdm[["m_get_wf_status_ldg_dq_mdm"]]
  nat_status_dq_mdm("at_status_dq_mdm")
  nExclusive_Gateway7{"Exclusive_Gateway7"}
  nct_failed_dq_mdm["ct_failed_dq_mdm"]
  nTerminate_Event_Ldg_dq_mdm(("Terminate_Event_Ldg_dq_mdm"))
  nct_run_wf_customer["ct_run_wf_customer"]
  nm_get_wf_customer_status[["m_get_wf_customer_status"]]
  nat_status_wf_customer("at_status_wf_customer")
  nExclusive_Gateway9{"Exclusive_Gateway9"}
  nct_failed_wf_customer["ct_failed_wf_customer"]
  nTerminate_Event_Customer(("Terminate_Event_Customer"))
  nct_run_ref_mdm_dq["ct_run_ref_mdm_dq"]
  nct_run_job_mdm["ct_run_job_mdm"]
  nExclusive_Gateway10{"Exclusive_Gateway10"}
  nTerminate_Event(("Terminate_Event"))
  nm_write_status[["m_write_status"]]
  nct_get_info["ct_get_info"]
  nInclusive_Gateway1{{"Inclusive_Gateway1"}}
  nct_profiling_n_table_analisa["ct_profiling_n_table_analisa"]
  nExclusive_Gateway11{"Exclusive_Gateway11"}
  nm_prf_view_customer_360[["m_prf_view_customer_360"]]
  nct_profiling_customer360["ct_profiling_customer360"]
  nStart_Event --> nct_run_clone_dwh
  nct_run_wise --> nm_get_wf_wise_status
  nInclusive_Gateway -->|default| nct_run_wise
  nInclusive_Gateway --> nct_run_nos_cicil_emas
  nInclusive_Gateway --> nct_run_nos_gadai
  nInclusive_Gateway --> nct_run_nos_prapen
  nInclusive_Gateway --> nct_run_nos_migol
  nInclusive_Gateway --> nct_run_nos_migol_top_up
  nInclusive_Gateway --> nct_run_nos_sla_realtime
  nInclusive_Gateway --> nct_run_nos_medina
  nInclusive_Gateway --> nct_run_hc_asscend
  nInclusive_Gateway --> nct_run_hc_fcos
  nInclusive_Gateway --> nct_run_appik
  nInclusive_Gateway --> nct_run_byond
  nInclusive_Gateway --> nct_run_bsi_smart
  nInclusive_Gateway --> nct_run_exa
  nInclusive_Gateway --> nct_run_jfast
  nExclusive_Gateway --> nat_status_surr
  nct_run_nos_cicil_emas --> nm_get_wf_nos_cicil_emas_status
  nct_run_nos_gadai --> nm_get_wf_nos_gadai_status
  nct_run_nos_prapen --> nm_get_wf_nos_prapen_status
  nct_run_hc_fcos --> nm_get_wf_hc_fcos_status
  nct_run_nos_medina --> nm_get_wf_nos_medina_status
  nct_run_nos_sla_realtime --> nm_get_wf_nos_sla_realtime_status
  nct_run_nos_migol_top_up --> nm_get_wf_nos_migol_top_up_status
  nct_run_hc_asscend --> nm_get_wf_hc_asscend_status
  nct_run_nos_migol --> nm_get_wf_nos_migol_status
  nct_run_appik --> nm_get_wf_appik_status
  nct_run_jfast --> nm_get_wf_jfast_status
  nct_run_bsi_smart --> nm_get_wf_bsi_smart_status
  nct_run_exa --> nm_get_wf_exa_status
  nct_run_byond --> nm_get_wf_byond_status
  nct_cust_all --> nm_get_wf_cust_all_to_ldg_status
  nct_ldg_dq_mdm --> nm_get_wf_status_ldg_dq_mdm
  nct_data_cleansing --> nm_get_wf_data_cleansing_status
  nm_get_wf_byond_status --> nExclusive_Gateway
  nm_get_wf_exa_status --> nExclusive_Gateway
  nm_get_wf_bsi_smart_status --> nExclusive_Gateway
  nm_get_wf_jfast_status --> nExclusive_Gateway
  nm_get_wf_appik_status --> nExclusive_Gateway
  nm_get_wf_nos_migol_status --> nExclusive_Gateway
  nm_get_wf_hc_asscend_status --> nExclusive_Gateway
  nm_get_wf_nos_migol_top_up_status --> nExclusive_Gateway
  nm_get_wf_nos_sla_realtime_status --> nExclusive_Gateway
  nm_get_wf_nos_medina_status --> nExclusive_Gateway
  nm_get_wf_hc_fcos_status --> nExclusive_Gateway
  nm_get_wf_nos_gadai_status --> nExclusive_Gateway
  nm_get_wf_nos_cicil_emas_status --> nExclusive_Gateway
  nm_get_wf_wise_status --> nExclusive_Gateway
  nm_get_wf_nos_prapen_status --> nExclusive_Gateway
  nat_status_surr --> nExclusive_Gateway2
  nExclusive_Gateway2 -->|"v_at_status_surr=0"| nct_failed_surr
  nExclusive_Gateway2 -->|"v_at_status_surr=1"| nct_data_cleansing
  nct_failed_surr --> nTerminate_Event_Surr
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
  nct_run_clone_dwh --> nExclusive_Gateway10
  nm_get_wf_clone_dwh_dev_status --> nat_status_clone_dwh_dev
  nat_status_clone_dwh_dev --> nExclusive_Gateway5
  nExclusive_Gateway5 -->|"v_at_status_clone_dwh_dev=0"| nct_failed_clone_dwh_dev
  nExclusive_Gateway5 -->|"v_at_status_clone_dwh_dev=1"| nct_run_ref_mdm_dq
  nct_failed_clone_dwh_dev --> nTerminate_Event_Clone_Dwh_Dev
  nct_run_wf_core_banking --> nm_get_wf_core_banking_status
  nm_get_wf_core_banking_status --> nat_status_core_banking
  nat_status_core_banking --> nExclusive_Gateway6
  nExclusive_Gateway6 -->|"v_at_status_core_banking=1"| nInclusive_Gateway
  nExclusive_Gateway6 -->|"v_at_status_core_banking=0"| nct_failed_core_banking
  nct_failed_core_banking --> nTerminate_Event_Core_Banking
  nm_get_wf_status_ldg_dq_mdm --> nat_status_dq_mdm
  nat_status_dq_mdm --> nExclusive_Gateway7
  nExclusive_Gateway7 -->|"v_at_status_ldg_dq_mdm=0"| nct_failed_dq_mdm
  nExclusive_Gateway7 -->|"v_at_status_ldg_dq_mdm=1"| nInclusive_Gateway1
  nct_failed_dq_mdm --> nTerminate_Event_Ldg_dq_mdm
  nct_run_wf_customer --> nm_get_wf_customer_status
  nm_get_wf_customer_status --> nat_status_wf_customer
  nat_status_wf_customer --> nExclusive_Gateway9
  nExclusive_Gateway9 -->|"v_at_status_wf_customer=1"| nct_run_wf_core_banking
  nExclusive_Gateway9 -->|"v_at_status_wf_customer=0"| nct_failed_wf_customer
  nct_failed_wf_customer --> nTerminate_Event_Customer
  nct_run_ref_mdm_dq --> nct_run_wf_customer
  nct_run_job_mdm --> nm_prf_view_customer_360
  nExclusive_Gateway10 -->|"v_exit_code=0"| nm_get_wf_clone_dwh_dev_status
  nExclusive_Gateway10 -->|"v_exit_code<>0"| nct_get_info
  nm_write_status --> nTerminate_Event
  nct_get_info --> nm_write_status
  nInclusive_Gateway1 --> nct_profiling_n_table_analisa
  nInclusive_Gateway1 -->|default| nct_run_job_mdm
  nct_profiling_n_table_analisa --> nExclusive_Gateway11
  nExclusive_Gateway11 --> nEnd_Event
  nm_prf_view_customer_360 --> nct_profiling_customer360
  nct_profiling_customer360 --> nExclusive_Gateway11
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_user | string | Administrator |
| v_pwd | string | ***MASKED*** (clear text in export - see F-01) |
| v_apps_name | string | App_Main |
| v_service_name | string | INFA_BSI_DIS_DEV |
| v_domain_name | string | INFA_BSI_DEV |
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
| v_mrs_name | string | INFA_BSI_MRS_DEV |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| ct_run_wise | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_wise -w` |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| ct_run_nos_cicil_emas | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_cicil_emas -w` |
| ct_run_nos_gadai | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_gadai -w` |
| ct_run_nos_prapen | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_prapen -w` |
| ct_run_hc_fcos | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_fcos -w` |
| ct_run_nos_medina | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_medina -w` |
| ct_run_nos_sla_realtime | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_sla_realtime -w` |
| ct_run_nos_migol_top_up | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_migol_top_up -w` |
| ct_run_hc_asscend | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_hc_asscend -w` |
| ct_run_nos_migol | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_migol -w` |
| ct_run_appik | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_appik -w` |
| ct_run_jfast | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_jfast -w` |
| ct_run_bsi_smart | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_bsi_smart -w` |
| ct_run_exa | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_exa -w` |
| ct_run_byond | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_byond -w` |
| ct_cust_all | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_cust_all_to_ldg -w` |
| ct_ldg_dq_mdm | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_ldg_pt_dq_mdm -w` |
| ct_data_cleansing | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_data_cleansing -w` |
| m_get_wf_byond_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_exa_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_bsi_smart_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_jfast_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_appik_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_nos_migol_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_hc_asscend_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_nos_migol_top_up_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_nos_sla_realtime_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_nos_medina_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_hc_fcos_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_nos_gadai_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_nos_cicil_emas_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_wise_status | Mapping | runs mapping `m_get_wf_status` |
| m_get_wf_nos_prapen_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_surr | Assignment | see **E1** below |
| Exclusive_Gateway2 | ExclusiveGateway |  |
| ct_failed_surr | Command | `echo "wf_main FAILED" > /home/infadq_bsi/status_wf/wf_main.log` |
| Terminate_Event_Surr | End |  |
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
| ct_run_clone_dwh | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_clone_dwh_dev -w > /app/wf_log/wf_clone_dwh_dev.log` |
| m_get_wf_clone_dwh_dev_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_clone_dwh_dev | Assignment | `IIF($var:v_status_clone_dwh_dev=1,1,0)` |
| Exclusive_Gateway5 | ExclusiveGateway |  |
| ct_failed_clone_dwh_dev | Command | `echo "wf_clone_dwh_dev FAILED" > /home/infadq_bsi/status_wf/wf_clone_dwh_dev.log` |
| Terminate_Event_Clone_Dwh_Dev | End |  |
| ct_run_wf_core_banking | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_core_banking -w` |
| m_get_wf_core_banking_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_core_banking | Assignment | `IIF($var:v_status_core_banking=1,1,0)` |
| Exclusive_Gateway6 | ExclusiveGateway |  |
| ct_failed_core_banking | Command | `echo "wf_core_banking FAILED" > /home/infadq_bsi/status_wf/wf_core_banking.log` |
| Terminate_Event_Core_Banking | End |  |
| m_get_wf_status_ldg_dq_mdm | Mapping | runs mapping `m_get_wf_status` |
| at_status_dq_mdm | Assignment | `IIF($var:v_status_ldg_dq_mdm=1,1,0)` |
| Exclusive_Gateway7 | ExclusiveGateway |  |
| ct_failed_dq_mdm | Command | `echo "wf_ldg_pt_dq_mdm FAILED" > /home/infadq_bsi/status_wf/wf_ldg_pt_dq_mdm.log` |
| Terminate_Event_Ldg_dq_mdm | End |  |
| ct_run_wf_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_customer -w` |
| m_get_wf_customer_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_wf_customer | Assignment | `IIF($var:v_status_wf_customer=1,1,0)` |
| Exclusive_Gateway9 | ExclusiveGateway |  |
| ct_failed_wf_customer | Command | `echo "wf_customer FAILED" > /home/infadq_bsi/status_wf/wf_customer.log` |
| Terminate_Event_Customer | End |  |
| ct_run_ref_mdm_dq | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_ref_mdm_dq -w` |
| ct_run_job_mdm | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_run_job_mdm -w` |
| Exclusive_Gateway10 | ExclusiveGateway |  |
| Terminate_Event | End |  |
| m_write_status | Mapping | runs mapping `m_write_status` |
| ct_get_info | Command | `head -n 1 /app/wf_log/wf_clone_dwh_dev.log \| cut -c1-4000` |
| Inclusive_Gateway1 | ParallelAndGateway |  |
| ct_profiling_n_table_analisa | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_profiling -w` |
| Exclusive_Gateway11 | ExclusiveGateway |  |
| m_prf_view_customer_360 | Mapping | runs mapping `m_prf_view_customer_360` |
| ct_profiling_customer360 | Command | `/app/Informatica/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -pd *** -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_VIEW_CUSTOMER360" -w true` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    $var:v_status_appik+$var:v_status_bsi_smart+$var:v_status_byond+$var:v_status_exa+$var:v_status_hc_asscend+$var:v_status_hc_fcos+$var:v_status_jfast+$var:v_status_nos_cilem+$var:v_status_nos_gadai+$var:v_status_nos_medina+$var:v_status_nos_migol+$var:v_status_nos_migol_top+$var:v_status_nos_prapen+$var:v_status_nos_sla+$var:v_status_wise=15,
    1,
    0
)
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event_Surr | End mode | TERMINATED |
| Terminate_Event_Dq | End mode | TERMINATED |
| Terminate_Event_Custall | End mode | TERMINATED |
| Terminate_Event_Clone_Dwh_Dev | End mode | TERMINATED |
| Terminate_Event_Core_Banking | End mode | TERMINATED |
| Terminate_Event_Ldg_dq_mdm | End mode | TERMINATED |
| Terminate_Event_Customer | End mode | TERMINATED |
| Terminate_Event | End mode | TERMINATED |
| (all 23 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 23 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (21 mapping tasks) | Session log name differs from the task name | m_get_wf_byond_status -> m_get_wf_status, m_get_wf_exa_status -> m_get_wf_status1, m_get_wf_bsi_smart_status -> m_get_wf_status2, m_get_wf_jfast_status -> m_get_wf_status3 ... |
| (all 33 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| ct_run_wise and 1845 more | input | v_user | ${var:v_user} | Variable |
| ct_run_wise and 1526 more | input | v_pwd | ${var:v_pwd} | Variable |
| ct_run_wise and 1547 more | input | v_service_name | ${var:v_service_name} | Variable |
| ct_run_wise and 1529 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| ct_run_wise and 1489 more | input | v_apps_name | ${var:v_apps_name} | Variable |
| m_get_wf_byond_status and 22 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_wf_byond_status | input | P_WF_NAME | wf_source_byond | Literal |
| m_get_wf_byond_status | output | o_wf_status | v_status_byond | mapping output |
| m_get_wf_exa_status | input | P_WF_NAME | wf_source_exa | Literal |
| m_get_wf_exa_status | output | o_wf_status | v_status_exa | mapping output |
| m_get_wf_bsi_smart_status | input | P_WF_NAME | wf_source_bsi_smart | Literal |
| m_get_wf_bsi_smart_status | output | o_wf_status | v_status_bsi_smart | mapping output |
| m_get_wf_jfast_status | input | P_WF_NAME | wf_source_jfast | Literal |
| m_get_wf_jfast_status | output | o_wf_status | v_status_jfast | mapping output |
| m_get_wf_appik_status | input | P_WF_NAME | wf_source_appik | Literal |
| m_get_wf_appik_status | output | o_wf_status | v_status_appik | mapping output |
| m_get_wf_nos_migol_status | input | P_WF_NAME | wf_source_nos_migol | Literal |
| m_get_wf_nos_migol_status | output | o_wf_status | v_status_nos_migol | mapping output |
| m_get_wf_hc_asscend_status | input | P_WF_NAME | wf_source_hc_asscend | Literal |
| m_get_wf_hc_asscend_status | output | o_wf_status | v_status_hc_asscend | mapping output |
| m_get_wf_nos_migol_top_up_status | input | P_WF_NAME | wf_source_nos_migol_top_up | Literal |
| m_get_wf_nos_migol_top_up_status | output | o_wf_status | v_status_nos_migol_top | mapping output |
| m_get_wf_nos_sla_realtime_status | input | P_WF_NAME | wf_source_nos_sla_realtime | Literal |
| m_get_wf_nos_sla_realtime_status | output | o_wf_status | v_status_nos_sla | mapping output |
| m_get_wf_nos_medina_status | input | P_WF_NAME | wf_source_nos_medina | Literal |
| m_get_wf_nos_medina_status | output | o_wf_status | v_status_nos_medina | mapping output |
| m_get_wf_hc_fcos_status | input | P_WF_NAME | wf_source_fcos | Literal |
| m_get_wf_hc_fcos_status | output | o_wf_status | v_status_hc_fcos | mapping output |
| m_get_wf_nos_gadai_status | input | P_WF_NAME | wf_source_nos_gadai | Literal |
| m_get_wf_nos_gadai_status | output | o_wf_status | v_status_nos_gadai | mapping output |
| m_get_wf_nos_cicil_emas_status | input | P_WF_NAME | wf_source_nos_cicil_emas | Literal |
| m_get_wf_nos_cicil_emas_status | output | o_wf_status | v_status_nos_cilem | mapping output |
| m_get_wf_wise_status | input | P_WF_NAME | wf_source_wise | Literal |
| m_get_wf_wise_status | output | o_wf_status | v_status_wise | mapping output |
| m_get_wf_nos_prapen_status | input | P_WF_NAME | wf_source_nos_prapen | Literal |
| m_get_wf_nos_prapen_status | output | o_wf_status | v_status_nos_prapen | mapping output |
| at_status_surr | output | ExpressionName | v_at_status_surr | expression |
| m_get_wf_data_cleansing_status | input | P_WF_NAME | wf_data_cleansing | Literal |
| m_get_wf_data_cleansing_status | output | o_wf_status | v_status_dq | mapping output |
| at_status_dq | output | ExpressionName | v_at_status_dq | expression |
| m_get_wf_cust_all_to_ldg_status | input | P_WF_NAME | wf_cust_all_to_ldg | Literal |
| m_get_wf_cust_all_to_ldg_status | output | o_wf_status | v_status_custall | mapping output |
| at_status_cust_all | output | ExpressionName | v_at_status_cust_all | expression |
| ct_run_clone_dwh | output | exitCode | v_exit_code | exitCode |
| m_get_wf_clone_dwh_dev_status | input | P_WF_NAME | wf_clone_dwh_dev | Literal |
| m_get_wf_clone_dwh_dev_status | output | o_wf_status | v_status_clone_dwh_dev | mapping output |
| at_status_clone_dwh_dev | output | ExpressionName | v_at_status_clone_dwh_dev | expression |
| m_get_wf_core_banking_status | input | P_WF_NAME | wf_core_banking | Literal |
| m_get_wf_core_banking_status | output | o_wf_status | v_status_core_banking | mapping output |
| at_status_core_banking | output | ExpressionName | v_at_status_core_banking | expression |
| m_get_wf_status_ldg_dq_mdm | input | P_WF_NAME | wf_ldg_pt_dq_mdm | Literal |
| m_get_wf_status_ldg_dq_mdm | output | o_wf_status | v_status_ldg_dq_mdm | mapping output |
| at_status_dq_mdm | output | ExpressionName | v_at_status_ldg_dq_mdm | expression |
| m_get_wf_customer_status | input | P_WF_NAME | wf_customer | Literal |
| m_get_wf_customer_status | output | o_wf_status | v_status_wf_customer | mapping output |
| at_status_wf_customer | output | ExpressionName | v_at_status_wf_customer | expression |
| m_write_status | input | p_other_info | ${var:v_stdout} | Variable |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_status | ABORT | Literal |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| ct_get_info | output | stdOut | v_stdout | stdOut |
| ct_profiling_customer360 | input | v_mrs_name | ${var:v_mrs_name} | Variable |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | ct_run_clone_dwh |  |  |
| ct_run_wise | m_get_wf_wise_status |  |  |
| Inclusive_Gateway | ct_run_wise |  | yes |
| Inclusive_Gateway | ct_run_nos_cicil_emas |  |  |
| Inclusive_Gateway | ct_run_nos_gadai |  |  |
| Inclusive_Gateway | ct_run_nos_prapen |  |  |
| Inclusive_Gateway | ct_run_nos_migol |  |  |
| Inclusive_Gateway | ct_run_nos_migol_top_up |  |  |
| Inclusive_Gateway | ct_run_nos_sla_realtime |  |  |
| Inclusive_Gateway | ct_run_nos_medina |  |  |
| Inclusive_Gateway | ct_run_hc_asscend |  |  |
| Inclusive_Gateway | ct_run_hc_fcos |  |  |
| Inclusive_Gateway | ct_run_appik |  |  |
| Inclusive_Gateway | ct_run_byond |  |  |
| Inclusive_Gateway | ct_run_bsi_smart |  |  |
| Inclusive_Gateway | ct_run_exa |  |  |
| Inclusive_Gateway | ct_run_jfast |  |  |
| Exclusive_Gateway | at_status_surr |  |  |
| ct_run_nos_cicil_emas | m_get_wf_nos_cicil_emas_status |  |  |
| ct_run_nos_gadai | m_get_wf_nos_gadai_status |  |  |
| ct_run_nos_prapen | m_get_wf_nos_prapen_status |  |  |
| ct_run_hc_fcos | m_get_wf_hc_fcos_status |  |  |
| ct_run_nos_medina | m_get_wf_nos_medina_status |  |  |
| ct_run_nos_sla_realtime | m_get_wf_nos_sla_realtime_status |  |  |
| ct_run_nos_migol_top_up | m_get_wf_nos_migol_top_up_status |  |  |
| ct_run_hc_asscend | m_get_wf_hc_asscend_status |  |  |
| ct_run_nos_migol | m_get_wf_nos_migol_status |  |  |
| ct_run_appik | m_get_wf_appik_status |  |  |
| ct_run_jfast | m_get_wf_jfast_status |  |  |
| ct_run_bsi_smart | m_get_wf_bsi_smart_status |  |  |
| ct_run_exa | m_get_wf_exa_status |  |  |
| ct_run_byond | m_get_wf_byond_status |  |  |
| ct_cust_all | m_get_wf_cust_all_to_ldg_status |  |  |
| ct_ldg_dq_mdm | m_get_wf_status_ldg_dq_mdm |  |  |
| ct_data_cleansing | m_get_wf_data_cleansing_status |  |  |
| m_get_wf_byond_status | Exclusive_Gateway |  |  |
| m_get_wf_exa_status | Exclusive_Gateway |  |  |
| m_get_wf_bsi_smart_status | Exclusive_Gateway |  |  |
| m_get_wf_jfast_status | Exclusive_Gateway |  |  |
| m_get_wf_appik_status | Exclusive_Gateway |  |  |
| m_get_wf_nos_migol_status | Exclusive_Gateway |  |  |
| m_get_wf_hc_asscend_status | Exclusive_Gateway |  |  |
| m_get_wf_nos_migol_top_up_status | Exclusive_Gateway |  |  |
| m_get_wf_nos_sla_realtime_status | Exclusive_Gateway |  |  |
| m_get_wf_nos_medina_status | Exclusive_Gateway |  |  |
| m_get_wf_hc_fcos_status | Exclusive_Gateway |  |  |
| m_get_wf_nos_gadai_status | Exclusive_Gateway |  |  |
| m_get_wf_nos_cicil_emas_status | Exclusive_Gateway |  |  |
| m_get_wf_wise_status | Exclusive_Gateway |  |  |
| m_get_wf_nos_prapen_status | Exclusive_Gateway |  |  |
| at_status_surr | Exclusive_Gateway2 |  |  |
| Exclusive_Gateway2 | ct_failed_surr | $var:v_at_status_surr=0 |  |
| Exclusive_Gateway2 | ct_data_cleansing | $var:v_at_status_surr=1 | yes |
| ct_failed_surr | Terminate_Event_Surr |  |  |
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
| ct_run_clone_dwh | Exclusive_Gateway10 |  |  |
| m_get_wf_clone_dwh_dev_status | at_status_clone_dwh_dev |  |  |
| at_status_clone_dwh_dev | Exclusive_Gateway5 |  |  |
| Exclusive_Gateway5 | ct_failed_clone_dwh_dev | $var:v_at_status_clone_dwh_dev=0 |  |
| Exclusive_Gateway5 | ct_run_ref_mdm_dq | $var:v_at_status_clone_dwh_dev=1 | yes |
| ct_failed_clone_dwh_dev | Terminate_Event_Clone_Dwh_Dev |  |  |
| ct_run_wf_core_banking | m_get_wf_core_banking_status |  |  |
| m_get_wf_core_banking_status | at_status_core_banking |  |  |
| at_status_core_banking | Exclusive_Gateway6 |  |  |
| Exclusive_Gateway6 | Inclusive_Gateway | $var:v_at_status_core_banking=1 | yes |
| Exclusive_Gateway6 | ct_failed_core_banking | $var:v_at_status_core_banking=0 |  |
| ct_failed_core_banking | Terminate_Event_Core_Banking |  |  |
| m_get_wf_status_ldg_dq_mdm | at_status_dq_mdm |  |  |
| at_status_dq_mdm | Exclusive_Gateway7 |  |  |
| Exclusive_Gateway7 | ct_failed_dq_mdm | $var:v_at_status_ldg_dq_mdm=0 |  |
| Exclusive_Gateway7 | Inclusive_Gateway1 | $var:v_at_status_ldg_dq_mdm=1 | yes |
| ct_failed_dq_mdm | Terminate_Event_Ldg_dq_mdm |  |  |
| ct_run_wf_customer | m_get_wf_customer_status |  |  |
| m_get_wf_customer_status | at_status_wf_customer |  |  |
| at_status_wf_customer | Exclusive_Gateway9 |  |  |
| Exclusive_Gateway9 | ct_run_wf_core_banking | $var:v_at_status_wf_customer=1 | yes |
| Exclusive_Gateway9 | ct_failed_wf_customer | $var:v_at_status_wf_customer=0 |  |
| ct_failed_wf_customer | Terminate_Event_Customer |  |  |
| ct_run_ref_mdm_dq | ct_run_wf_customer |  |  |
| ct_run_job_mdm | m_prf_view_customer_360 |  |  |
| Exclusive_Gateway10 | m_get_wf_clone_dwh_dev_status | $var:v_exit_code=0 | yes |
| Exclusive_Gateway10 | ct_get_info | $var:v_exit_code<>0 |  |
| m_write_status | Terminate_Event |  |  |
| ct_get_info | m_write_status |  |  |
| Inclusive_Gateway1 | ct_profiling_n_table_analisa |  |  |
| Inclusive_Gateway1 | ct_run_job_mdm |  | yes |
| ct_profiling_n_table_analisa | Exclusive_Gateway11 |  |  |
| Exclusive_Gateway11 | End_Event |  |  |
| m_prf_view_customer_360 | ct_profiling_customer360 |  |  |
| ct_profiling_customer360 | Exclusive_Gateway11 |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-01 | Critical | Plaintext password stored in workflow variable |
| F-04 | High | The main workflow runs its stages one after another |
| F-05 | High | Batch orchestration runs as the domain Administrator account |
| F-06 | Medium | Environment markers are inconsistent (workflows point at more than one environment) |
| F-20 | Medium | Workflows that are not part of any application (cannot be deployed/started by infacmd wfs) |
| F-21 | Medium | infacmd calls name an application or a workflow that is not in this export |
| F-22 | Medium | Early stages have no shared data but still run in sequence |
| F-32 | Low | 289 workflow variables are declared but never read or written |
| F-36 | Low | A command asks for more output than the task captures |
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |
| F-38 | Low | Status is exchanged through log files in hard-coded OS paths |
| F-40 | Low | Workflow status is read and written by launching a full mapping each time |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_main | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
