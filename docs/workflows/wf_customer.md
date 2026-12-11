# Workflow `wf_customer`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_customer |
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
| Tasks | Start 1, End 2, Mapping 4, ExclusiveGateway 1 |
| Sequence flows | 7 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 2 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_int_core_banking_sp[["m_int_core_banking_sp"]]
  nm_repl_hist_core_banking[["m_repl_hist_core_banking"]]
  nm_ds_customer_master_check_row[["m_ds_customer_master_check_row"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_ds_customer_master_maxdate[["m_ds_customer_master_maxdate"]]
  nTerminate_Event(("Terminate_Event"))
  nStart_Event --> nm_ds_customer_master_check_row
  nm_int_core_banking_sp --> nm_ds_customer_master_maxdate
  nm_repl_hist_core_banking --> nEnd_Event
  nm_ds_customer_master_check_row --> nExclusive_Gateway
  nExclusive_Gateway -->|"v_exists=1"| nm_int_core_banking_sp
  nExclusive_Gateway -->|"v_exists=0"| nTerminate_Event
  nm_ds_customer_master_maxdate --> nm_repl_hist_core_banking
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_core_banking | date | 04/20/2026:04:38:52.000 |
| v_exists | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_int_core_banking_sp | Mapping | runs mapping `m_int_core_banking_sp` |
| m_repl_hist_core_banking | Mapping | runs mapping `m_repl_hist_core_banking` |
| m_ds_customer_master_check_row | Mapping | runs mapping `m_ds_customer_master_check_row` |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_ds_customer_master_maxdate | Mapping | runs mapping `m_ds_customer_master_maxdate` |
| Terminate_Event | End |  |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| (all 4 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 4 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| m_int_core_banking_sp | allowtaskrestart | false |
| m_repl_hist_core_banking | allowtaskrestart | false |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_int_core_banking_sp and 3 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_ds_customer_master_check_row | output | o_exists | v_exists | mapping output |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_ds_customer_master_check_row |  |  |
| m_int_core_banking_sp | m_ds_customer_master_maxdate |  |  |
| m_repl_hist_core_banking | End_Event |  |  |
| m_ds_customer_master_check_row | Exclusive_Gateway |  |  |
| Exclusive_Gateway | m_int_core_banking_sp | $var:v_exists=1 | yes |
| Exclusive_Gateway | Terminate_Event | $var:v_exists=0 |  |
| m_ds_customer_master_maxdate | m_repl_hist_core_banking |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Medium | Recovery is on, but some mapping tasks are marked not restartable |
| F-22 | Medium | Early stages have no shared data but still run in sequence |
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_customer | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
