# Workflow `wf_source_appik`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_appik |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S11_APPiK |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Mapping 4, Assignment 3, ParallelAndGateway 1, ExclusiveGateway 2, Command 1 |
| Sequence flows | 14 |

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
| m_get_last_update_date_appik_ind | Mapping | runs mapping 'm_get_last_update_date' |
| at_convert_date_appik_ind | Assignment | 'TO_CHAR($var:v_last_update_appik,'YYYYMMDDHH24MISS')' |
| at_get_status | Assignment | 'DECODE($var:v_status_1,0,'m_int_appel_ikurma FAILED','m_int_appel_ikurma SUCCESS')' |
| m_write_status | Mapping | runs mapping 'm_write_status' |
| m_get_last_update_date_appik_bu | Mapping | runs mapping 'm_get_last_update_date' |
| Inclusive_Gateway | ParallelAndGateway |  |
| at_convert_date_appik_bu | Assignment | 'TO_CHAR($var:v_last_update_appik_bu,'YYYYMMDDHH24MISS')' |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_int_appel_ikurma | Mapping | runs mapping 'm_int_appel_ikurma' |
| Command_Task | Command | 'echo "SUKSES"' |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| Terminate_Event | End |  |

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

---
_MDM_BSI-WF-wf_source_appik | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
