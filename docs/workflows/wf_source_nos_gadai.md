# Workflow `wf_source_nos_gadai`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_nos_gadai |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S03_NOS_Gadai |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Assignment 2, Mapping 3, Command 1, ExclusiveGateway 1 |
| Sequence flows | 9 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | true |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 5 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nat_convert_date_nos_gadai("at_convert_date_nos_gadai")
  nm_get_last_update_date[["m_get_last_update_date"]]
  nm_int_nos_gadai[["m_int_nos_gadai"]]
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nTerminate_Event(("Terminate_Event"))
  nCommand_Task["Command_Task"]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nStart_Event --> nm_get_last_update_date
  nat_convert_date_nos_gadai --> nm_int_nos_gadai
  nm_get_last_update_date --> nat_convert_date_nos_gadai
  nm_int_nos_gadai --> nat_get_status
  nat_get_status --> nm_write_status
  nm_write_status --> nExclusive_Gateway
  nCommand_Task --> nEnd_Event
  nExclusive_Gateway -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway -->|"v_status_1=1"| nCommand_Task
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_nos_gadai | date | 04/15/2026:04:24:29.000 |
| v_last_update_nos_gadai_str | string | Please enter default value |
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| at_convert_date_nos_gadai | Assignment | `TO_CHAR($var:v_last_update_nos_gadai,'YYYYMMDDHH24MISS')` |
| m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| m_int_nos_gadai | Mapping | runs mapping `m_int_nos_gadai` |
| at_get_status | Assignment | `DECODE($var:v_status_1,0,'m_int_nos_gadai FAILED','m_int_nos_gadai SUCCESS')` |
| m_write_status | Mapping | runs mapping `m_write_status` |
| Terminate_Event | End |  |
| Command_Task | Command | `echo "SUKSES"` |
| Exclusive_Gateway | ExclusiveGateway |  |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| (all 3 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 3 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| m_int_nos_gadai | allowtaskrestart | false |
| (all 1 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| at_convert_date_nos_gadai | output | ExpressionName | v_last_update_nos_gadai_str | expression |
| m_get_last_update_date and 2 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_last_update_date | input | p_src_system | 3 | Literal |
| m_get_last_update_date | output | o_get_last_update_date | v_last_update_nos_gadai | mapping output |
| m_int_nos_gadai | input | p_updated_at | ${var:v_last_update_nos_gadai_str} | Variable |
| m_int_nos_gadai | output | taskStatus | v_status_1 | taskStatus |
| at_get_status | output | ExpressionName | v_status | expression |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_get_last_update_date |  |  |
| at_convert_date_nos_gadai | m_int_nos_gadai |  |  |
| m_get_last_update_date | at_convert_date_nos_gadai |  |  |
| m_int_nos_gadai | at_get_status |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | Exclusive_Gateway |  |  |
| Command_Task | End_Event |  |  |
| Exclusive_Gateway | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway | Command_Task | $var:v_status_1=1 |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Medium | Recovery is on, but some mapping tasks are marked not restartable |
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_source_nos_gadai | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
