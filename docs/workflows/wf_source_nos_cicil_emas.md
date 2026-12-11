# Workflow `wf_source_nos_cicil_emas`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_nos_cicil_emas |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S02_NOS_Cicil_Emas |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Mapping 4, Assignment 3, ParallelAndGateway 1, ExclusiveGateway 2, Command 1 |
| Sequence flows | 14 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 7 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_get_last_update_date_cilem[["m_get_last_update_date_cilem"]]
  nat_convert_date_nos_classic_cilem("at_convert_date_nos_classic_cilem")
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nm_get_last_update_date_tr_app[["m_get_last_update_date_tr_app"]]
  nat_convert_date_nos_classic_tr_app("at_convert_date_nos_classic_tr_app")
  nm_int_nos_classic_cilem[["m_int_nos_classic_cilem"]]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nTerminate_Event(("Terminate_Event"))
  nCommand_Task["Command_Task"]
  nStart_Event --> nInclusive_Gateway
  nm_get_last_update_date_cilem --> nat_convert_date_nos_classic_cilem
  nat_convert_date_nos_classic_cilem --> nExclusive_Gateway
  nat_get_status --> nm_write_status
  nm_write_status --> nExclusive_Gateway1
  nm_get_last_update_date_tr_app --> nat_convert_date_nos_classic_tr_app
  nat_convert_date_nos_classic_tr_app --> nExclusive_Gateway
  nm_int_nos_classic_cilem --> nat_get_status
  nInclusive_Gateway -->|default| nm_get_last_update_date_cilem
  nInclusive_Gateway --> nm_get_last_update_date_tr_app
  nExclusive_Gateway --> nm_int_nos_classic_cilem
  nExclusive_Gateway1 -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway1 -->|"v_status_1=1"| nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_nos_cicil_emas_str | string |  |
| v_last_update_nos_cicil_emas | date | 04/15/2026:04:20:20.000 |
| v_last_update_nos_tr_app_str | string |  |
| v_last_update_nos_tr_app | date | 04/15/2026:04:20:20.000 |
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_get_last_update_date_cilem | Mapping | runs mapping `m_get_last_update_date` |
| at_convert_date_nos_classic_cilem | Assignment | `TO_CHAR($var:v_last_update_nos_cicil_emas,'YYYYMMDDHH24MISS')` |
| at_get_status | Assignment | see **E1** below |
| m_write_status | Mapping | runs mapping `m_write_status` |
| m_get_last_update_date_tr_app | Mapping | runs mapping `m_get_last_update_date` |
| at_convert_date_nos_classic_tr_app | Assignment | `TO_CHAR($var:v_last_update_nos_tr_app,'YYYYMMDDHH24MISS')` |
| m_int_nos_classic_cilem | Mapping | runs mapping `m_int_nos_classic_cilem` |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| Terminate_Event | End |  |
| Command_Task | Command | `echo "SUKSES"` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE(
    $var:v_status_1,
    0,
    'm_int_nos_classic_cilem FAILED',
    'm_int_nos_classic_cilem SUCCESS'
)
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| (all 4 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 4 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (2 mapping tasks) | Session log name differs from the task name | m_get_last_update_date_cilem -> m_get_last_update_date, m_get_last_update_date_tr_app -> m_get_last_update_date1 |
| m_int_nos_classic_cilem | allowtaskrestart | false |
| (all 1 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_get_last_update_date_cilem and 3 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_last_update_date_cilem | input | p_src_system | 2A | Literal |
| m_get_last_update_date_cilem | output | o_get_last_update_date | v_last_update_nos_cicil_emas | mapping output |
| at_convert_date_nos_classic_cilem | output | ExpressionName | v_last_update_nos_cicil_emas_str | expression |
| at_get_status | output | ExpressionName | v_status | expression |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| m_get_last_update_date_tr_app | input | p_id | 2B | Literal |
| m_get_last_update_date_tr_app | output | o_get_last_update_date | v_last_update_nos_tr_app | mapping output |
| at_convert_date_nos_classic_tr_app | output | ExpressionName | v_last_update_nos_tr_app_str | expression |
| m_int_nos_classic_cilem | input | P_UPDATED_AT_CILEM | ${var:v_last_update_nos_cicil_emas_str} | Variable |
| m_int_nos_classic_cilem | input | P_UPDATED_AT_TR_APP | ${var:v_last_update_nos_tr_app_str} | Variable |
| m_int_nos_classic_cilem | output | taskStatus | v_status_1 | taskStatus |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| m_get_last_update_date_cilem | at_convert_date_nos_classic_cilem |  |  |
| at_convert_date_nos_classic_cilem | Exclusive_Gateway |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | Exclusive_Gateway1 |  |  |
| m_get_last_update_date_tr_app | at_convert_date_nos_classic_tr_app |  |  |
| at_convert_date_nos_classic_tr_app | Exclusive_Gateway |  |  |
| m_int_nos_classic_cilem | at_get_status |  |  |
| Inclusive_Gateway | m_get_last_update_date_cilem |  | yes |
| Inclusive_Gateway | m_get_last_update_date_tr_app |  |  |
| Exclusive_Gateway | m_int_nos_classic_cilem |  |  |
| Exclusive_Gateway1 | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway1 | Command_Task | $var:v_status_1=1 |  |
| Command_Task | End_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Medium | Recovery is on, but some mapping tasks are marked not restartable |
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_source_nos_cicil_emas | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
