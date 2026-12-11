# Workflow `wf_source_nos_sla_realtime`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_nos_sla_realtime |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S07_NOS_SLA_Realtime |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Mapping 3, Assignment 2, ExclusiveGateway 1, Command 1 |
| Sequence flows | 9 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 5 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_get_last_update_date[["m_get_last_update_date"]]
  nat_convert_date_nos_sla_realtime("at_convert_date_nos_sla_realtime")
  nm_int_nos_sla_realtime[["m_int_nos_sla_realtime"]]
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nTerminate_Event(("Terminate_Event"))
  nCommand_Task["Command_Task"]
  nStart_Event --> nm_get_last_update_date
  nm_get_last_update_date --> nat_convert_date_nos_sla_realtime
  nat_convert_date_nos_sla_realtime --> nm_int_nos_sla_realtime
  nm_int_nos_sla_realtime --> nat_get_status
  nat_get_status --> nm_write_status
  nm_write_status --> nExclusive_Gateway
  nExclusive_Gateway -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway -->|"v_status_1=1"| nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_nos_sla_realtime | date | 04/15/2026:04:48:38.000 |
| v_last_update_nos_sla_realtime_str | string | Please enter default value |
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_get_last_update_date | Mapping | runs mapping `m_get_last_update_date` |
| at_convert_date_nos_sla_realtime | Assignment | `TO_CHAR($var:v_last_update_nos_sla_realtime,'YYYYMMDDHH24MISS')` |
| m_int_nos_sla_realtime | Mapping | runs mapping `m_int_nos_sla_realtime` |
| at_get_status | Assignment | see **E1** below |
| m_write_status | Mapping | runs mapping `m_write_status` |
| Exclusive_Gateway | ExclusiveGateway |  |
| Terminate_Event | End |  |
| Command_Task | Command | `echo "SUKSES"` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE(
    $var:v_status_1,
    0,
    'm_int_nos_sla_realtime FAILED',
    'm_int_nos_sla_realtime SUCCESS'
)
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| (all 3 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 3 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| m_int_nos_sla_realtime | allowtaskrestart | false |
| (all 1 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_get_last_update_date and 2 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_last_update_date | input | p_src_system | 7 | Literal |
| m_get_last_update_date | output | o_get_last_update_date | v_last_update_nos_sla_realtime | mapping output |
| at_convert_date_nos_sla_realtime | output | ExpressionName | v_last_update_nos_sla_realtime_str | expression |
| m_int_nos_sla_realtime | input | p_updated_at | ${var:v_last_update_nos_sla_realtime_str} | Variable |
| m_int_nos_sla_realtime | output | taskStatus | v_status_1 | taskStatus |
| at_get_status | output | ExpressionName | v_status | expression |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_get_last_update_date |  |  |
| m_get_last_update_date | at_convert_date_nos_sla_realtime |  |  |
| at_convert_date_nos_sla_realtime | m_int_nos_sla_realtime |  |  |
| m_int_nos_sla_realtime | at_get_status |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | Exclusive_Gateway |  |  |
| Exclusive_Gateway | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway | Command_Task | $var:v_status_1=1 |  |
| Command_Task | End_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Medium | Recovery is on, but some mapping tasks are marked not restartable |
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_source_nos_sla_realtime | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
