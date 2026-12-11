# Workflow `wf_source_customer`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_customer |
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
| Tasks | Start 1, End 3, Command 4, Mapping 7, Assignment 2, ExclusiveGateway 2 |
| Sequence flows | 18 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 13 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nct_run_wf_core_banking["ct_run_wf_core_banking"]
  nm_get_wf_core_banking_status[["m_get_wf_core_banking_status"]]
  nat_status_core_banking("at_status_core_banking")
  nct_run_wf_customer["ct_run_wf_customer"]
  nm_get_wf_customer_status[["m_get_wf_customer_status"]]
  nat_status_wf_customer("at_status_wf_customer")
  nm_get_wf_clone_status[["m_get_wf_clone_status"]]
  nTerminate_Event(("Terminate_Event"))
  nExclusive_Gateway{"Exclusive_Gateway"}
  nct_pause_sch_source_customer["ct_pause_sch_source_customer"]
  nExclusive_Gateway7{"Exclusive_Gateway7"}
  nTerminate_Event1(("Terminate_Event1"))
  nm_customer_status[["m_customer_status"]]
  nm_insert_wf_status[["m_insert_wf_status"]]
  nm_insert_wf_status1[["m_insert_wf_status1"]]
  nct_resume_sch_run_wf_main["ct_resume_sch_run_wf_main"]
  nm_write_status[["m_write_status"]]
  nStart_Event --> nm_get_wf_clone_status
  nct_run_wf_core_banking --> nm_get_wf_core_banking_status
  nm_get_wf_core_banking_status --> nat_status_core_banking
  nat_status_core_banking --> nm_customer_status
  nct_run_wf_customer --> nm_get_wf_customer_status
  nm_get_wf_customer_status --> nat_status_wf_customer
  nat_status_wf_customer --> nct_run_wf_core_banking
  nm_get_wf_clone_status --> nExclusive_Gateway
  nExclusive_Gateway -->|"v_clone_status=1"| nct_pause_sch_source_customer
  nExclusive_Gateway -->|"v_clone_status=0"| nm_write_status
  nct_pause_sch_source_customer --> nct_run_wf_customer
  nExclusive_Gateway7 -->|"v_status_dwh<>48"| nm_insert_wf_status
  nExclusive_Gateway7 -->|"v_status_dwh=48"| nm_insert_wf_status1
  nm_customer_status --> nExclusive_Gateway7
  nm_insert_wf_status --> nTerminate_Event1
  nm_insert_wf_status1 --> nct_resume_sch_run_wf_main
  nct_resume_sch_run_wf_main --> nEnd_Event
  nm_write_status --> nTerminate_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_user | string | Administrator |
| v_apps_name | string | App_Main_Process |
| v_service_name | string | INFA_BSI_DIS_PROD |
| v_domain_name | string | INFA_BSI_PROD |
| v_stdout | string |  |
| v_mrs_name | string | INFA_BSI_MRS_PROD |
| v_clone_status | integer |  |
| v_at_status_core_banking | integer |  |
| v_at_status_wf_customer | integer |  |
| v_status_core_banking | integer |  |
| v_status_wf_customer | integer |  |
| v_at_status_all | integer |  |
| v_status_dwh | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| ct_run_wf_core_banking | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_core_banking -w` |
| m_get_wf_core_banking_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_core_banking | Assignment | `IIF($var:v_status_core_banking=1,1,0)` |
| ct_run_wf_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -wf wf_customer -w` |
| m_get_wf_customer_status | Mapping | runs mapping `m_get_wf_status` |
| at_status_wf_customer | Assignment | `IIF($var:v_status_wf_customer=1,1,0)` |
| m_get_wf_clone_status | Mapping | runs mapping `m_get_wf_clone_status` |
| Terminate_Event | End |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| ct_pause_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_source_customer` |
| Exclusive_Gateway7 | ExclusiveGateway |  |
| Terminate_Event1 | End |  |
| m_customer_status | Mapping | runs mapping `m_customer_status` |
| m_insert_wf_status | Mapping | runs mapping `m_insert_wf_status` |
| m_insert_wf_status1 | Mapping | runs mapping `m_insert_wf_status` |
| ct_resume_sch_run_wf_main | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_run_wf_main` |
| m_write_status | Mapping | runs mapping `m_write_status` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| Terminate_Event1 | End mode | TERMINATED |
| (all 7 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 7 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (2 mapping tasks) | Session log name differs from the task name | m_get_wf_core_banking_status -> m_get_wf_status, m_get_wf_customer_status -> m_get_wf_status |
| (all 4 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| ct_run_wf_core_banking and 80 more | input | v_service_name | ${var:v_service_name} | Variable |
| ct_run_wf_core_banking and 256 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| ct_run_wf_core_banking and 256 more | input | v_user | ${var:v_user} | Variable |
| ct_run_wf_core_banking and 80 more | input | v_apps_name | ${var:v_apps_name} | Variable |
| m_get_wf_core_banking_status and 6 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_wf_core_banking_status | input | P_WF_NAME | wf_core_banking | Literal |
| m_get_wf_core_banking_status | output | o_wf_status | v_status_core_banking | mapping output |
| at_status_core_banking and 1 more | output | ExpressionName | v_at_status_wf_customer | expression |
| m_get_wf_customer_status | input | P_WF_NAME | wf_customer | Literal |
| m_get_wf_customer_status | output | o_wf_status | v_status_wf_customer | mapping output |
| m_get_wf_clone_status | output | o_clone_status | v_clone_status | mapping output |
| m_customer_status | output | o_status_dwh | v_status_dwh | mapping output |
| m_insert_wf_status | input | p_status | WAITING | Literal |
| m_insert_wf_status1 | input | p_status | READY | Literal |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| m_write_status | input | p_status | ABORTED | Literal |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_get_wf_clone_status |  |  |
| ct_run_wf_core_banking | m_get_wf_core_banking_status |  |  |
| m_get_wf_core_banking_status | at_status_core_banking |  |  |
| at_status_core_banking | m_customer_status |  |  |
| ct_run_wf_customer | m_get_wf_customer_status |  |  |
| m_get_wf_customer_status | at_status_wf_customer |  |  |
| at_status_wf_customer | ct_run_wf_core_banking |  |  |
| m_get_wf_clone_status | Exclusive_Gateway |  |  |
| Exclusive_Gateway | ct_pause_sch_source_customer | $var:v_clone_status=1 | yes |
| Exclusive_Gateway | m_write_status | $var:v_clone_status=0 |  |
| ct_pause_sch_source_customer | ct_run_wf_customer |  |  |
| Exclusive_Gateway7 | m_insert_wf_status | $var:v_status_dwh<>48 |  |
| Exclusive_Gateway7 | m_insert_wf_status1 | $var:v_status_dwh=48 | yes |
| m_customer_status | Exclusive_Gateway7 |  |  |
| m_insert_wf_status | Terminate_Event1 |  |  |
| m_insert_wf_status1 | ct_resume_sch_run_wf_main |  |  |
| ct_resume_sch_run_wf_main | End_Event |  |  |
| m_write_status | Terminate_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_source_customer | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
