# Workflow `wf_p_clone_customer_ben_owner`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_p_clone_customer_ben_owner |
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
| Tasks | Start 1, End 3, Mapping 8, ExclusiveGateway 2, Command 3, Assignment 1 |
| Sequence flows | 17 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 9 / 0 |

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
  nm_ds_customer_ben_owner[["m_ds_customer_ben_owner"]]
  nct_pause_sch_clone_cust_ben_owner1["ct_pause_sch_clone_cust_ben_owner1"]
  nct_pause_sch_clone_cust_ben_owner["ct_pause_sch_clone_cust_ben_owner"]
  nAssignment_Task("Assignment_Task")
  nm_write_status[["m_write_status"]]
  nct_resume_sch_source_customer["ct_resume_sch_source_customer"]
  nm_write_status1[["m_write_status1"]]
  nm_write_status2[["m_write_status2"]]
  nStart_Event --> nm_job_log_customer_status
  nm_job_log_customer_status --> nExclusive_Gateway
  nm_clone_status --> nExclusive_Gateway1
  nExclusive_Gateway -->|"v_status_dwh=1"| nm_clone_status
  nExclusive_Gateway -->|"v_status_dwh=0"| nm_write_status1
  nExclusive_Gateway1 -->|"v_status_clone<>0"| nct_pause_sch_clone_cust_ben_owner1
  nExclusive_Gateway1 -->|"v_status_clone=0"| nct_pause_sch_clone_cust_ben_owner
  nm_update_status_clone --> nm_ds_customer_ben_owner
  nm_update_status_clone1 --> nAssignment_Task
  nm_ds_customer_ben_owner --> nm_update_status_clone1
  nct_pause_sch_clone_cust_ben_owner1 --> nm_write_status2
  nct_pause_sch_clone_cust_ben_owner --> nm_update_status_clone
  nAssignment_Task --> nm_write_status
  nm_write_status --> nct_resume_sch_source_customer
  nct_resume_sch_source_customer --> nEnd_Event
  nm_write_status1 --> nTerminate_Event
  nm_write_status2 --> nTerminate_Event1
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_status_dwh | integer |  |
| v_status_clone | integer |  |
| v_table_name | string | DS_CUSTOMER_BEN_OWNER_CLONE |
| v_user | string | Administrator |
| v_apps_name | string | App_Main_Process |
| v_service_name | string | INFA_BSI_DIS_PROD |
| v_domain_name | string | INFA_BSI_PROD |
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
| m_ds_customer_ben_owner | Mapping | runs mapping `m_ds_customer_ben_owner` |
| ct_pause_sch_clone_cust_ben_owner1 | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_customer_ben_owner` |
| ct_pause_sch_clone_cust_ben_owner | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch PauseSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_customer_ben_owner` |
| Assignment_Task | Assignment | see **E1** below |
| m_write_status | Mapping | runs mapping `m_write_status` |
| ct_resume_sch_source_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_source_customer` |
| m_write_status1 | Mapping | runs mapping `m_write_status` |
| m_write_status2 | Mapping | runs mapping `m_write_status` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE(
    $var:v_mapping_status,
    0,
    'm_ds_customer_ben_owner FAILED',
    'm_ds_customer_ben_owner SUCCESS'
)
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| Terminate_Event1 | End mode | TERMINATED |
| (all 8 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 8 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (1 mapping tasks) | Session log name differs from the task name | m_job_log_customer_status -> m_job_log_status |
| (all 3 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_job_log_customer_status and 7 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_job_log_customer_status | input | p_job_cm | MAP_CUSTOMER_BEN_OWNER | Literal |
| m_job_log_customer_status | output | o_status | v_status_dwh | mapping output |
| m_clone_status and 2 more | input | p_table_name | ${var:v_table_name} | Variable |
| m_clone_status | output | o_clone_status | v_status_clone | mapping output |
| m_update_status_clone | input | p_status | 1 | Literal |
| m_update_status_clone1 | input | p_status | 2 | Literal |
| m_ds_customer_ben_owner | output | taskStatus | v_mapping_status | taskStatus |
| ct_pause_sch_clone_cust_ben_owner1 and 25 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| ct_pause_sch_clone_cust_ben_owner1 and 25 more | input | v_user | ${var:v_user} | Variable |
| Assignment_Task | output | ExpressionName | v_status | expression |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_write_status and 2 more | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status and 2 more | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status and 2 more | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| m_write_status1 and 1 more | input | p_status | ABORTED | Literal |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_job_log_customer_status |  |  |
| m_job_log_customer_status | Exclusive_Gateway |  |  |
| m_clone_status | Exclusive_Gateway1 |  |  |
| Exclusive_Gateway | m_clone_status | $var:v_status_dwh=1 | yes |
| Exclusive_Gateway | m_write_status1 | $var:v_status_dwh=0 |  |
| Exclusive_Gateway1 | ct_pause_sch_clone_cust_ben_owner1 | $var:v_status_clone<>0 | yes |
| Exclusive_Gateway1 | ct_pause_sch_clone_cust_ben_owner | $var:v_status_clone=0 |  |
| m_update_status_clone | m_ds_customer_ben_owner |  |  |
| m_update_status_clone1 | Assignment_Task |  |  |
| m_ds_customer_ben_owner | m_update_status_clone1 |  |  |
| ct_pause_sch_clone_cust_ben_owner1 | m_write_status2 |  |  |
| ct_pause_sch_clone_cust_ben_owner | m_update_status_clone |  |  |
| Assignment_Task | m_write_status |  |  |
| m_write_status | ct_resume_sch_source_customer |  |  |
| ct_resume_sch_source_customer | End_Event |  |  |
| m_write_status1 | Terminate_Event |  |  |
| m_write_status2 | Terminate_Event1 |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_p_clone_customer_ben_owner | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
