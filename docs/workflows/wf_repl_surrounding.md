# Workflow `wf_repl_surrounding`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_repl_surrounding |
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
| Tasks | Start 1, End 1, Command 16, ParallelAndGateway 1, ExclusiveGateway 1, Mapping 15 |
| Sequence flows | 48 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 36 / 0 |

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
  nct_run_wf_reference["ct_run_wf_reference"]
  nStart_Event --> nct_run_wf_reference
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
  nExclusive_Gateway --> nEnd_Event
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
  nct_run_wf_reference --> nInclusive_Gateway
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

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| ct_run_wise | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_wise -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }; done...` |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| ct_run_nos_cicil_emas | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_cicil_emas -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 1...` |
| ct_run_nos_gadai | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_gadai -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; };...` |
| ct_run_nos_prapen | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_prapen -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }...` |
| ct_run_hc_fcos | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_fcos -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }; done...` |
| ct_run_nos_medina | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_medina -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }...` |
| ct_run_nos_sla_realtime | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_sla_realtime -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep...` |
| ct_run_nos_migol_top_up | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_migol_top_up -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep...` |
| ct_run_hc_asscend | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_hc_asscend -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }...` |
| ct_run_nos_migol | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_nos_migol -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; };...` |
| ct_run_appik | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_appik -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }; don...` |
| ct_run_jfast | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_jfast -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }; don...` |
| ct_run_bsi_smart | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_bsi_smart -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; };...` |
| ct_run_exa | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_exa -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }; done;` |
| ct_run_byond | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_source_byond -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }; don...` |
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
| ct_run_wf_reference | Command | `source ~/.bash_profile; for i in {1..2}; do $INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_ref_mdm_dq -w && break; [ $i -lt 2 ] && { echo "Workflow failed. Retrying ($((i+1))/2)..."; sleep 10; }; done;` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 15 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 15 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (15 mapping tasks) | Session log name differs from the task name | m_get_wf_byond_status -> m_get_wf_status, m_get_wf_exa_status -> m_get_wf_status1, m_get_wf_bsi_smart_status -> m_get_wf_status2, m_get_wf_jfast_status -> m_get_wf_status3 ... |
| (all 16 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| ct_run_wise and 1560 more | input | v_user | ${var:v_user} | Variable |
| ct_run_wise and 1312 more | input | v_service_name | ${var:v_service_name} | Variable |
| ct_run_wise and 1297 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| ct_run_wise and 1282 more | input | v_apps_name | ${var:v_apps_name} | Variable |
| m_get_wf_byond_status and 14 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_wf_byond_status | input | P_WF_NAME | wf_source_byond | Literal |
| m_get_wf_byond_status | input | p_workflow_name | wf_source_byond | Literal |
| m_get_wf_byond_status | input | p_mapping_name | m_int_byond | Literal |
| m_get_wf_byond_status | output | o_wf_status | v_status_byond | mapping output |
| m_get_wf_exa_status | input | P_WF_NAME | wf_source_exa | Literal |
| m_get_wf_exa_status | input | p_workflow_name | wf_source_exa | Literal |
| m_get_wf_exa_status | input | p_mapping_name | m_int_exa | Literal |
| m_get_wf_exa_status | output | o_wf_status | v_status_exa | mapping output |
| m_get_wf_bsi_smart_status | input | P_WF_NAME | wf_source_bsi_smart | Literal |
| m_get_wf_bsi_smart_status | input | p_workflow_name | wf_source_bsi_smart | Literal |
| m_get_wf_bsi_smart_status | input | p_mapping_name | m_int_bsi_smart | Literal |
| m_get_wf_bsi_smart_status | output | o_wf_status | v_status_bsi_smart | mapping output |
| m_get_wf_jfast_status | input | P_WF_NAME | wf_source_jfast | Literal |
| m_get_wf_jfast_status | input | p_workflow_name | wf_source_jfast | Literal |
| m_get_wf_jfast_status | input | p_mapping_name | m_int_jfast | Literal |
| m_get_wf_jfast_status | output | o_wf_status | v_status_jfast | mapping output |
| m_get_wf_appik_status | input | P_WF_NAME | wf_source_appik | Literal |
| m_get_wf_appik_status | input | p_workflow_name | wf_source_appik | Literal |
| m_get_wf_appik_status | input | p_mapping_name | m_int_appel_ikurma | Literal |
| m_get_wf_appik_status | output | o_wf_status | v_status_appik | mapping output |
| m_get_wf_nos_migol_status | input | P_WF_NAME | wf_source_nos_migol | Literal |
| m_get_wf_nos_migol_status | input | p_workflow_name | wf_source_nos_migol | Literal |
| m_get_wf_nos_migol_status | input | p_mapping_name | m_int_nos_migol | Literal |
| m_get_wf_nos_migol_status | output | o_wf_status | v_status_nos_migol | mapping output |
| m_get_wf_hc_asscend_status | input | P_WF_NAME | wf_source_hc_asscend | Literal |
| m_get_wf_hc_asscend_status | input | p_workflow_name | wf_source_hc_asscend | Literal |
| m_get_wf_hc_asscend_status | input | p_mapping_name | m_int_hc_asscend | Literal |
| m_get_wf_hc_asscend_status | output | o_wf_status | v_status_hc_asscend | mapping output |
| m_get_wf_nos_migol_top_up_status | input | P_WF_NAME | wf_source_nos_migol_top_up | Literal |
| m_get_wf_nos_migol_top_up_status | input | p_workflow_name | wf_source_nos_migol_top_up | Literal |
| m_get_wf_nos_migol_top_up_status | input | p_mapping_name | m_int_nos_migol_top_up | Literal |
| m_get_wf_nos_migol_top_up_status | output | o_wf_status | v_status_nos_migol_top | mapping output |
| m_get_wf_nos_sla_realtime_status | input | P_WF_NAME | wf_source_nos_sla_realtime | Literal |
| m_get_wf_nos_sla_realtime_status | input | p_workflow_name | wf_source_nos_sla_realtime | Literal |
| m_get_wf_nos_sla_realtime_status | input | p_mapping_name | m_int_nos_sla_realtime | Literal |
| m_get_wf_nos_sla_realtime_status | output | o_wf_status | v_status_nos_sla | mapping output |
| m_get_wf_nos_medina_status | input | P_WF_NAME | wf_source_nos_medina | Literal |
| m_get_wf_nos_medina_status | input | p_workflow_name | wf_source_nos_medina | Literal |
| m_get_wf_nos_medina_status | input | p_mapping_name | m_int_nos_medina | Literal |
| m_get_wf_nos_medina_status | output | o_wf_status | v_status_nos_medina | mapping output |
| m_get_wf_hc_fcos_status | input | P_WF_NAME | wf_source_fcos | Literal |
| m_get_wf_hc_fcos_status | input | p_workflow_name | wf_source_fcos | Literal |
| m_get_wf_hc_fcos_status | input | p_mapping_name | m_int_fcos | Literal |
| m_get_wf_hc_fcos_status | output | o_wf_status | v_status_hc_fcos | mapping output |
| m_get_wf_nos_gadai_status | input | P_WF_NAME | wf_source_nos_gadai | Literal |
| m_get_wf_nos_gadai_status | input | p_workflow_name | wf_source_nos_gadai | Literal |
| m_get_wf_nos_gadai_status | input | p_mapping_name | m_int_nos_gadai | Literal |
| m_get_wf_nos_gadai_status | output | o_wf_status | v_status_nos_gadai | mapping output |
| m_get_wf_nos_cicil_emas_status | input | P_WF_NAME | wf_source_nos_cicil_emas | Literal |
| m_get_wf_nos_cicil_emas_status | input | p_workflow_name | wf_source_nos_cicil_emas | Literal |
| m_get_wf_nos_cicil_emas_status | input | p_mapping_name | m_int_nos_classic_cilem | Literal |
| m_get_wf_nos_cicil_emas_status | output | o_wf_status | v_status_nos_cilem | mapping output |
| m_get_wf_wise_status | input | P_WF_NAME | wf_source_wise | Literal |
| m_get_wf_wise_status | input | p_workflow_name | wf_source_wise | Literal |
| m_get_wf_wise_status | input | p_mapping_name | m_int_wise | Literal |
| m_get_wf_wise_status | output | o_wf_status | v_status_wise | mapping output |
| m_get_wf_nos_prapen_status | input | P_WF_NAME | wf_source_nos_prapen | Literal |
| m_get_wf_nos_prapen_status | input | p_workflow_name | wf_source_nos_prapen | Literal |
| m_get_wf_nos_prapen_status | input | p_mapping_name | m_int_nos_prapen | Literal |
| m_get_wf_nos_prapen_status | output | o_wf_status | v_status_nos_prapen | mapping output |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | ct_run_wf_reference |  |  |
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
| Exclusive_Gateway | End_Event |  |  |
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
| ct_run_wf_reference | Inclusive_Gateway |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_repl_surrounding | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
