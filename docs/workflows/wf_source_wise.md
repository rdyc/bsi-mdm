# Workflow `wf_source_wise`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_wise |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S13_Wise |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Mapping 4, Assignment 1, Command 2, ExclusiveGateway 1 |
| Sequence flows | 10 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_wise_clone[["m_wise_clone"]]
  nm_int_wise[["m_int_wise"]]
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nm_get_last_update_date_ms[["m_get_last_update_date_ms"]]
  nct_get_lastupdate_wise["ct_get_lastupdate_wise"]
  nTerminate_Event(("Terminate_Event"))
  nExclusive_Gateway{"Exclusive_Gateway"}
  nCommand_Task["Command_Task"]
  nStart_Event --> nm_get_last_update_date_ms
  nm_wise_clone --> nm_int_wise
  nm_int_wise --> nat_get_status
  nat_get_status --> nm_write_status
  nm_write_status --> nExclusive_Gateway
  nm_get_last_update_date_ms --> nct_get_lastupdate_wise
  nct_get_lastupdate_wise --> nm_wise_clone
  nExclusive_Gateway -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway -->|"v_status_1=1"| nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_wise | date | 04/15/2026:03:41:41.000 |
| v_last_update_wise_str | string | Please enter default value |
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |
| v_status_3 | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_wise_clone | Mapping | runs mapping 'm_wise_clone' |
| m_int_wise | Mapping | runs mapping 'm_int_wise' |
| at_get_status | Assignment | 'DECODE($var:v_status_1,0,'m_wise_clone FAILED','m_wise_clone SUCCESS')\\|\\|';'\\|\\|DECODE($var:v_status_2,0,'m_int_wise FAILED','m_int_wise SUCCESS')' |
| m_write_status | Mapping | runs mapping 'm_write_status' |
| m_get_last_update_date_ms | Mapping | runs mapping 'm_get_last_update_date_ms' |
| ct_get_lastupdate_wise | Command | 'cat /home/infadq_bsi/script/LAST_UPDATE_WISE.csv' |
| Terminate_Event | End |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| Command_Task | Command | 'echo "SUKSES"' |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_get_last_update_date_ms |  |  |
| m_wise_clone | m_int_wise |  |  |
| m_int_wise | at_get_status |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | Exclusive_Gateway |  |  |
| m_get_last_update_date_ms | ct_get_lastupdate_wise |  |  |
| ct_get_lastupdate_wise | m_wise_clone |  |  |
| Exclusive_Gateway | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway | Command_Task | $var:v_status_1=1 |  |
| Command_Task | End_Event |  |  |

---
_MDM_BSI-WF-wf_source_wise | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
