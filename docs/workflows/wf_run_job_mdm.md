# Workflow `wf_run_job_mdm`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_run_job_mdm |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 1, Command 1 |
| Sequence flows | 2 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nCommand_Task["Command_Task"]
  nStart_Event --> nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| Command_Task | Command | 'cd /home/infadq_bsi/script; sh customer_job_steps_script.sh' |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Command_Task |  |  |
| Command_Task | End_Event |  |  |

---
_MDM_BSI-WF-wf_run_job_mdm | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
