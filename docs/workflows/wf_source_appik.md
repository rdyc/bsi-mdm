# Workflow `wf_source_appik`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_appik |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S11_APPiK |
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
  nm_get_last_update_date_appik_ind[["m_get_last_update_date_appik_ind"]]
  nat_convert_date_appik_ind("at_convert_date_appik_ind")
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nm_get_last_update_date_appik_bu[["m_get_last_update_date_appik_bu"]]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nat_convert_date_appik_bu("at_convert_date_appik_bu")
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_int_appel_ikurma[["m_int_appel_ikurma"]]
  nCommand_Task["Command_Task"]
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nTerminate_Event(("Terminate_Event"))
  nStart_Event --> nInclusive_Gateway
  nm_get_last_update_date_appik_ind --> nat_convert_date_appik_ind
  nat_convert_date_appik_ind --> nExclusive_Gateway
  nat_get_status --> nm_write_status
  nm_write_status --> nExclusive_Gateway1
  nm_get_last_update_date_appik_bu --> nat_convert_date_appik_bu
  nInclusive_Gateway -->|default| nm_get_last_update_date_appik_ind
  nInclusive_Gateway --> nm_get_last_update_date_appik_bu
  nat_convert_date_appik_bu --> nExclusive_Gateway
  nExclusive_Gateway --> nm_int_appel_ikurma
  nm_int_appel_ikurma --> nat_get_status
  nCommand_Task --> nEnd_Event
  nExclusive_Gateway1 -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway1 -->|"v_status_1=1"| nCommand_Task
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_appik | date | 04/15/2026:04:19:10.000 |
| v_last_update_appik_str | string | Please enter default value |
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |
| v_last_update_appik_bu | date | 04/15/2026:04:19:10.000 |
| v_last_update_appik_bu_str | string | Please enter default value |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_get_last_update_date_appik_ind | Mapping | runs mapping `m_get_last_update_date` |
| at_convert_date_appik_ind | Assignment | `TO_CHAR($var:v_last_update_appik,'YYYYMMDDHH24MISS')` |
| at_get_status | Assignment | see **E1** below |
| m_write_status | Mapping | runs mapping `m_write_status` |
| m_get_last_update_date_appik_bu | Mapping | runs mapping `m_get_last_update_date` |
| Inclusive_Gateway | ParallelAndGateway |  |
| at_convert_date_appik_bu | Assignment | `TO_CHAR($var:v_last_update_appik_bu,'YYYYMMDDHH24MISS')` |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_int_appel_ikurma | Mapping | runs mapping `m_int_appel_ikurma` |
| Command_Task | Command | `echo "SUKSES"` |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| Terminate_Event | End |  |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE(
    $var:v_status_1,
    0,
    'm_int_appel_ikurma FAILED',
    'm_int_appel_ikurma SUCCESS'
)
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| (all 4 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 4 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (2 mapping tasks) | Session log name differs from the task name | m_get_last_update_date_appik_ind -> m_get_last_update_date, m_get_last_update_date_appik_bu -> m_get_last_update_date |
| m_int_appel_ikurma | allowtaskrestart | false |
| (all 1 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_get_last_update_date_appik_ind and 3 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_get_last_update_date_appik_ind | input | p_src_system | 11A | Literal |
| m_get_last_update_date_appik_ind | output | o_get_last_update_date | v_last_update_appik | mapping output |
| at_convert_date_appik_ind | output | ExpressionName | v_last_update_appik_str | expression |
| at_get_status | output | ExpressionName | v_status | expression |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_get_last_update_date_appik_bu | input | p_id | 11B | Literal |
| m_get_last_update_date_appik_bu | output | o_get_last_update_date | v_last_update_appik_bu | mapping output |
| at_convert_date_appik_bu | output | ExpressionName | v_last_update_appik_bu_str | expression |
| m_int_appel_ikurma | input | P_UPDATED_AT_IND | ${var:v_last_update_appik_str} | Variable |
| m_int_appel_ikurma | input | P_UPDATED_AT_BU | ${var:v_last_update_appik_bu_str} | Variable |
| m_int_appel_ikurma | output | taskStatus | v_status_1 | taskStatus |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| m_get_last_update_date_appik_ind | at_convert_date_appik_ind |  |  |
| at_convert_date_appik_ind | Exclusive_Gateway |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | Exclusive_Gateway1 |  |  |
| m_get_last_update_date_appik_bu | at_convert_date_appik_bu |  |  |
| Inclusive_Gateway | m_get_last_update_date_appik_ind |  | yes |
| Inclusive_Gateway | m_get_last_update_date_appik_bu |  |  |
| at_convert_date_appik_bu | Exclusive_Gateway |  |  |
| Exclusive_Gateway | m_int_appel_ikurma |  |  |
| m_int_appel_ikurma | at_get_status |  |  |
| Command_Task | End_Event |  |  |
| Exclusive_Gateway1 | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway1 | Command_Task | $var:v_status_1=1 |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Medium | Recovery is on, but some mapping tasks are marked not restartable |
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_source_appik | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
