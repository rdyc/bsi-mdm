# Workflow `wf_source_nos_migol_top_up`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_nos_migol_top_up |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S06_NOS_Migol_Top_Up |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Mapping 3, Assignment 2, ExclusiveGateway 1, Command 1 |
| Sequence flows | 9 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_get_last_update_date[["m_get_last_update_date"]]
  nat_convert_date_nos_migol_top_up("at_convert_date_nos_migol_top_up")
  nm_int_nos_migol_top_up[["m_int_nos_migol_top_up"]]
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nTerminate_Event(("Terminate_Event"))
  nCommand_Task["Command_Task"]
  nStart_Event --> nm_get_last_update_date
  nm_get_last_update_date --> nat_convert_date_nos_migol_top_up
  nat_convert_date_nos_migol_top_up --> nm_int_nos_migol_top_up
  nm_int_nos_migol_top_up --> nat_get_status
  nat_get_status --> nm_write_status
  nm_write_status --> nExclusive_Gateway
  nExclusive_Gateway -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway -->|"v_status_1=1"| nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_nos_migol_top_up | date | 04/15/2026:04:43:30.000 |
| v_last_update_nos_migol_top_up_str | string | Please enter default value |
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_get_last_update_date | Mapping | runs mapping 'm_get_last_update_date' |
| at_convert_date_nos_migol_top_up | Assignment | 'TO_CHAR($var:v_last_update_nos_migol_top_up,'YYYYMMDDHH24MISS')' |
| m_int_nos_migol_top_up | Mapping | runs mapping 'm_int_nos_migol_top_up' |
| at_get_status | Assignment | 'DECODE($var:v_status_1,0,'m_int_nos_migol_top_up FAILED','m_int_nos_migol_top_up SUCCESS')' |
| m_write_status | Mapping | runs mapping 'm_write_status' |
| Exclusive_Gateway | ExclusiveGateway |  |
| Terminate_Event | End |  |
| Command_Task | Command | 'echo "SUKSES"' |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_get_last_update_date |  |  |
| m_get_last_update_date | at_convert_date_nos_migol_top_up |  |  |
| at_convert_date_nos_migol_top_up | m_int_nos_migol_top_up |  |  |
| m_int_nos_migol_top_up | at_get_status |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | Exclusive_Gateway |  |  |
| Exclusive_Gateway | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway | Command_Task | $var:v_status_1=1 |  |
| Command_Task | End_Event |  |  |

---
_MDM_BSI-WF-wf_source_nos_migol_top_up | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
