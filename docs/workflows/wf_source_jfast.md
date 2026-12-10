# Workflow `wf_source_jfast`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_jfast |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S16_J_Fast |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Mapping 4, Assignment 3, ParallelAndGateway 1, ExclusiveGateway 2, Command 1 |
| Sequence flows | 14 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_get_last_update_date_ind[["m_get_last_update_date_ind"]]
  nat_convert_date_ind("at_convert_date_ind")
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nm_get_last_update_date_bu[["m_get_last_update_date_bu"]]
  nat_convert_date_bu("at_convert_date_bu")
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_int_jfast[["m_int_jfast"]]
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nCommand_Task["Command_Task"]
  nTerminate_Event(("Terminate_Event"))
  nStart_Event --> nInclusive_Gateway
  nm_get_last_update_date_ind --> nat_convert_date_ind
  nat_convert_date_ind --> nExclusive_Gateway
  nat_get_status --> nm_write_status
  nm_write_status --> nExclusive_Gateway1
  nm_get_last_update_date_bu --> nat_convert_date_bu
  nat_convert_date_bu --> nExclusive_Gateway
  nInclusive_Gateway -->|default| nm_get_last_update_date_ind
  nInclusive_Gateway --> nm_get_last_update_date_bu
  nExclusive_Gateway --> nm_int_jfast
  nm_int_jfast --> nat_get_status
  nExclusive_Gateway1 -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway1 -->|"v_status_1=1"| nCommand_Task
  nCommand_Task --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_jfast | date | 04/15/2026:04:08:08.000 |
| v_last_update_jfast_str | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |
| v_status | string | Please enter default value |
| v_last_update_jfast_bu | date | 04/15/2026:04:08:08.000 |
| v_last_update_jfast_bu_str | string | Please enter default value |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_get_last_update_date_ind | Mapping | runs mapping 'm_get_last_update_date' |
| at_convert_date_ind | Assignment | 'TO_CHAR($var:v_last_update_jfast,'YYYYMMDDHH24MISS')' |
| at_get_status | Assignment | 'DECODE($var:v_status_1,0,'m_int_jfast FAILED','m_int_jfast SUCCESS')' |
| m_write_status | Mapping | runs mapping 'm_write_status' |
| m_get_last_update_date_bu | Mapping | runs mapping 'm_get_last_update_date' |
| at_convert_date_bu | Assignment | 'TO_CHAR($var:v_last_update_jfast_bu,'YYYYMMDDHH24MISS')' |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_int_jfast | Mapping | runs mapping 'm_int_jfast' |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| Command_Task | Command | 'echo "SUKSES"' |
| Terminate_Event | End |  |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| m_get_last_update_date_ind | at_convert_date_ind |  |  |
| at_convert_date_ind | Exclusive_Gateway |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | Exclusive_Gateway1 |  |  |
| m_get_last_update_date_bu | at_convert_date_bu |  |  |
| at_convert_date_bu | Exclusive_Gateway |  |  |
| Inclusive_Gateway | m_get_last_update_date_ind |  | yes |
| Inclusive_Gateway | m_get_last_update_date_bu |  |  |
| Exclusive_Gateway | m_int_jfast |  |  |
| m_int_jfast | at_get_status |  |  |
| Exclusive_Gateway1 | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway1 | Command_Task | $var:v_status_1=1 |  |
| Command_Task | End_Event |  |  |

---
_MDM_BSI-WF-wf_source_jfast | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
