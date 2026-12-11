# Workflow `wf_run_maping`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_run_maping |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | App_Rerun_Mapping |
| Tasks | Start 1, End 1, Command 1 |
| Sequence flows | 2 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | (not set) |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 4 / 1 |
| Parameter p_maping_name | type string, precision 1000, default `Default` |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nCommand_Task["Command_Task"]
  nStart_Event --> nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_apps_name | string | App_wf_run_maping |
| v_service_name | string | INFA_BSI_DIS_DEV |
| v_domain_name | string | INFA_BSI_DEV |
| v_user | string | Administrator |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| Command_Task | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ms runMapping -sn ${var:v_service_name} -dn ${var:v_domain_name} -un ${var:v_user} -a ${var:v_apps_name} -m ${par:p_maping_name}` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 1 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| Command_Task and 4 more | input | p_maping_name | ${par:p_maping_name} | Parameter |
| Command_Task and 3 more | input | v_apps_name | ${var:v_apps_name} | Variable |
| Command_Task and 2 more | input | v_service_name | ${var:v_service_name} | Variable |
| Command_Task and 1 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| Command_Task | input | v_user | ${var:v_user} | Variable |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Command_Task |  |  |
| Command_Task | End_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-06 | Medium | Environment markers are inconsistent (workflows point at more than one environment) |
| F-21 | Medium | infacmd calls name an application or a workflow that is not in this export |
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_run_maping | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
