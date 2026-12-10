# Workflow `wf_source_bsi_smart`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_source_bsi_smart |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S15_BSI_Smart |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 2, Mapping 6, Assignment 2, ExclusiveGateway 1, Command 1 |
| Sequence flows | 12 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_get_last_update_date[["m_get_last_update_date"]]
  nat_convert_date("at_convert_date")
  nm_write_status[["m_write_status"]]
  nat_get_status("at_get_status")
  nExclusive_Gateway{"Exclusive_Gateway"}
  nCommand_Task["Command_Task"]
  nTerminate_Event(("Terminate_Event"))
  nm_customer_bsi_smart[["m_customer_bsi_smart"]]
  nm_region_city[["m_region_city"]]
  nm_region_province[["m_region_province"]]
  nm_int_bsi_smart_clone[["m_int_bsi_smart_clone"]]
  nStart_Event --> nm_customer_bsi_smart
  nm_get_last_update_date --> nat_convert_date
  nat_convert_date --> nm_int_bsi_smart_clone
  nm_write_status --> nExclusive_Gateway
  nat_get_status --> nm_write_status
  nExclusive_Gateway -->|"v_status_1=0"| nTerminate_Event
  nExclusive_Gateway -->|"v_status_1=1"| nCommand_Task
  nCommand_Task --> nEnd_Event
  nm_customer_bsi_smart --> nm_region_city
  nm_region_city --> nm_region_province
  nm_region_province --> nm_get_last_update_date
  nm_int_bsi_smart_clone --> nat_get_status
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_bsi_smart | date | 04/15/2026:04:13:08.000 |
| v_last_update_bsi_smart_str | string | Please enter default value |
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_get_last_update_date | Mapping | runs mapping 'm_get_last_update_date' |
| at_convert_date | Assignment | 'TO_CHAR($var:v_last_update_bsi_smart,'YYYYMMDDHH24MISS')' |
| m_write_status | Mapping | runs mapping 'm_write_status' |
| at_get_status | Assignment | 'DECODE($var:v_status_1,0,'m_int_bsi_smart FAILED','m_int_bsi_smart SUCCESS')' |
| Exclusive_Gateway | ExclusiveGateway |  |
| Command_Task | Command | 'echo "SUKSES"' |
| Terminate_Event | End |  |
| m_customer_bsi_smart | Mapping | runs mapping 'm_customer_bsi_smart' |
| m_region_city | Mapping | runs mapping 'm_region_city' |
| m_region_province | Mapping | runs mapping 'm_region_province' |
| m_int_bsi_smart_clone | Mapping | runs mapping 'm_int_bsi_smart' |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | m_customer_bsi_smart |  |  |
| m_get_last_update_date | at_convert_date |  |  |
| at_convert_date | m_int_bsi_smart_clone |  |  |
| m_write_status | Exclusive_Gateway |  |  |
| at_get_status | m_write_status |  |  |
| Exclusive_Gateway | Terminate_Event | $var:v_status_1=0 | yes |
| Exclusive_Gateway | Command_Task | $var:v_status_1=1 |  |
| Command_Task | End_Event |  |  |
| m_customer_bsi_smart | m_region_city |  |  |
| m_region_city | m_region_province |  |  |
| m_region_province | m_get_last_update_date |  |  |
| m_int_bsi_smart_clone | at_get_status |  |  |

---
_MDM_BSI-WF-wf_source_bsi_smart | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
