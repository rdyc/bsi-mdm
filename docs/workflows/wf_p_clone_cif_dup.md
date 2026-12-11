# Workflow `wf_p_clone_cif_dup`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_p_clone_cif_dup |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| In application(s) | App_Main_Process, App_p_clone_dwh |
| Tasks | Start 1, End 4, Mapping 10, ExclusiveGateway 3, Assignment 1, Command 3 |
| Sequence flows | 21 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 10 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_job_log_customer_status[["m_job_log_customer_status"]]
  nm_clone_status[["m_clone_status"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nTerminate_Event(("Terminate_Event"))
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nTerminate_Event1(("Terminate_Event1"))
  nm_update_status_clone[["m_update_status_clone"]]
  nm_update_status_clone1[["m_update_status_clone1"]]
  nm_ds_cif_dup[["m_ds_cif_dup"]]
  nm_ds_cif_dup_exists[["m_ds_cif_dup_exists"]]
  nExclusive_Gateway2{"Exclusive_Gateway2"}
  nTerminate_Event2(("Terminate_Event2"))
  nAssignment_Task("Assignment_Task")
  nm_write_status[["m_write_status"]]
  nct_resume_sch_source_customer["ct_resume_sch_source_customer"]
  nct_pause_sch_clone_p_cif_dup["ct_pause_sch_clone_p_cif_dup"]
  nct_pause_sch_clone_p_cif_dup_1["ct_pause_sch_clone_p_cif_dup_1"]
  nm_write_status1[["m_write_status1"]]
  nm_write_status2[["m_write_status2"]]
  nm_write_status3[["m_write_status3"]]
  nStart_Event --> nm_ds_cif_dup_exists
  nm_job_log_customer_status --> nExclusive_Gateway
  nm_clone_status --> nExclusive_Gateway1
  nExclusive_Gateway -->|"v_status_dwh=1"| nm_clone_status
  nExclusive_Gateway -->|"v_status_dwh=0"| nm_write_status2
  nExclusive_Gateway1 -->|"v_status_clone<>0"| nct_pause_sch_clone_p_cif_dup
  nExclusive_Gateway1 -->|"v_status_clone=0"| nct_pause_sch_clone_p_cif_dup_1
  nm_update_status_clone --> nm_ds_cif_dup
  nm_update_status_clone1 --> nAssignment_Task
  nm_ds_cif_dup --> nm_update_status_clone1
  nm_ds_cif_dup_exists --> nExclusive_Gateway2
  nExclusive_Gateway2 -->|"v_status_cif_dup=0"| nm_job_log_customer_status
  nExclusive_Gateway2 -->|"v_status_cif_dup=1"| nm_write_status1
  nAssignment_Task --> nm_write_status
  nm_write_status --> nct_resume_sch_source_customer
  nct_resume_sch_source_customer --> nEnd_Event
  nct_pause_sch_clone_p_cif_dup --> nm_write_status3
  nct_pause_sch_clone_p_cif_dup_1 --> nm_update_status_clone
  nm_write_status1 --> nTerminate_Event2
  nm_write_status2 --> nTerminate_Event
  nm_write_status3 --> nTerminate_Event1
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_status_dwh | integer |  |
| v_status_clone | integer |  |
| v_table_name | string | DS_CIF_DUP_CLONE |
| v_user | string | Administrator |
| v_apps_name | string | App_Main_Process |
| v_service_name | string | INFA_BSI_DIS_PROD |
| v_domain_name | string | INFA_BSI_PROD |
| v_status_cif_dup | integer |  |
| v_mapping_status | integer |  |
| v_status | string | Please enter default value |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_job_log_customer_status | Mapping | runs mapping `m_job_log_status` |
| m_clone_status | Mapping | runs mapping `m_clone_status` |
| Exclusive_Gateway | ExclusiveGateway |  |
| Terminate_Event | End |  |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| Terminate_Event1 | End |  |
| m_update_status_clone | Mapping | runs mapping `m_update_status_clone` |
| m_update_status_clone1 | Mapping | runs mapping `m_update_status_clone` |
| m_ds_cif_dup | Mapping | runs mapping `m_ds_cif_dup` |
| m_ds_cif_dup_exists | Mapping | runs mapping `m_ds_cif_dup_exists` |
| Exclusive_Gateway2 | ExclusiveGateway |  |
| Terminate_Event2 | End |  |
| Assignment_Task | Assignment | `DECODE($var:v_mapping_status,0,'m_ds_cif_dup FAILED','m_ds_cif_dup SUCCESS')` |
| m_write_status | Mapping | runs mapping `m_write_status` |
| ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_source_customer` |
| ct_pause_sch_clone_p_cif_dup | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_cif_dup` |
| ct_pause_sch_clone_p_cif_dup_1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_cif_dup` |
| m_write_status1 | Mapping | runs mapping `m_write_status` |
| m_write_status2 | Mapping | runs mapping `m_write_status` |
| m_write_status3 | Mapping | runs mapping `m_write_status` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| Terminate_Event1 | End mode | TERMINATED |
| Terminate_Event2 | End mode | TERMINATED |
| (all 10 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 10 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (1 mapping tasks) | Session log name differs from the task name | m_job_log_customer_status -> m_job_log_status |
| (all 3 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_job_log_customer_status and 9 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_job_log_customer_status | input | p_job_cm | DS_CIF_DUP_SINGLE | Literal |
| m_job_log_customer_status | output | o_status | v_status_dwh | mapping output |
| m_clone_status and 2 more | input | p_table_name | ${var:v_table_name} | Variable |
| m_clone_status | output | o_clone_status | v_status_clone | mapping output |
| m_update_status_clone | input | p_status | 1 | Literal |
| m_update_status_clone1 | input | p_status | 2 | Literal |
| m_ds_cif_dup | output | taskStatus | v_mapping_status | taskStatus |
| m_ds_cif_dup_exists | output | o_status_clone_cif_dup | v_status_cif_dup | mapping output |
| Assignment_Task | output | ExpressionName | v_status | expression |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_write_status and 3 more | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status and 3 more | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status and 3 more | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| ct_resume_sch_source_customer and 4 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| ct_resume_sch_source_customer and 4 more | input | v_user | ${var:v_user} | Variable |
| m_write_status1 and 2 more | input | p_status | ABORTED | Literal |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_ds_cif_dup_exists |  |  |
| m_job_log_customer_status | Exclusive_Gateway |  |  |
| m_clone_status | Exclusive_Gateway1 |  |  |
| Exclusive_Gateway | m_clone_status | $var:v_status_dwh=1 | yes |
| Exclusive_Gateway | m_write_status2 | $var:v_status_dwh=0 |  |
| Exclusive_Gateway1 | ct_pause_sch_clone_p_cif_dup | $var:v_status_clone<>0 |  |
| Exclusive_Gateway1 | ct_pause_sch_clone_p_cif_dup_1 | $var:v_status_clone=0 | yes |
| m_update_status_clone | m_ds_cif_dup |  |  |
| m_update_status_clone1 | Assignment_Task |  |  |
| m_ds_cif_dup | m_update_status_clone1 |  |  |
| m_ds_cif_dup_exists | Exclusive_Gateway2 |  |  |
| Exclusive_Gateway2 | m_job_log_customer_status | $var:v_status_cif_dup=0 | yes |
| Exclusive_Gateway2 | m_write_status1 | $var:v_status_cif_dup=1 |  |
| Assignment_Task | m_write_status |  |  |
| m_write_status | ct_resume_sch_source_customer |  |  |
| ct_resume_sch_source_customer | End_Event |  |  |
| ct_pause_sch_clone_p_cif_dup | m_write_status3 |  |  |
| ct_pause_sch_clone_p_cif_dup_1 | m_update_status_clone |  |  |
| m_write_status1 | Terminate_Event2 |  |  |
| m_write_status2 | Terminate_Event |  |  |
| m_write_status3 | Terminate_Event1 |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_p_clone_cif_dup | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
