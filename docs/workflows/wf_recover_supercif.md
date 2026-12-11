# Workflow `wf_recover_supercif`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_recover_supercif |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | App_Recover_Data |
| Tasks | Start 1, End 1, Mapping 3, Command 1 |
| Sequence flows | 5 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | (not set) |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 0 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_SUPERCIF[["m_SUPERCIF"]]
  nm_cust_all_superif[["m_cust_all_superif"]]
  nm_cust_all_to_ldg_supercif[["m_cust_all_to_ldg_supercif"]]
  nCommand_Task["Command_Task"]
  nStart_Event --> nm_SUPERCIF
  nm_SUPERCIF --> nm_cust_all_superif
  nm_cust_all_superif --> nm_cust_all_to_ldg_supercif
  nm_cust_all_to_ldg_supercif --> nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_SUPERCIF | Mapping | runs mapping `m_SUPERCIF` |
| m_cust_all_superif | Mapping | runs mapping `m_cust_all_superif` |
| m_cust_all_to_ldg_supercif | Mapping | runs mapping `m_cust_all_to_ldg_supercif` |
| Command_Task | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn INFA_BSI_DIS_PROD -dn INFA_BSI_PROD -un Administrator -a App_Recover_Data -wf wf_ldg_pt_dq_mdm_rec -w` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 3 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 3 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (all 1 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_SUPERCIF and 2 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_SUPERCIF |  |  |
| m_SUPERCIF | m_cust_all_superif |  |  |
| m_cust_all_superif | m_cust_all_to_ldg_supercif |  |  |
| m_cust_all_to_ldg_supercif | Command_Task |  |  |
| Command_Task | End_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_recover_supercif | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
