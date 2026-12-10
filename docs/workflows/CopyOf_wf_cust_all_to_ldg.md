# Workflow `CopyOf_wf_cust_all_to_ldg`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-CopyOf_wf_cust_all_to_ldg |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing |
| In application(s) | **none** |
| Tasks | Start 1, End 1, ParallelAndGateway 1, Mapping 11, ExclusiveGateway 1, Command 1 |
| Sequence flows | 24 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nm_cust_all_to_ldg_appik[["m_cust_all_to_ldg_appik"]]
  nm_cust_all_to_ldg_bsi_smart[["m_cust_all_to_ldg_bsi_smart"]]
  nm_cust_all_to_ldg_byond[["m_cust_all_to_ldg_byond"]]
  nm_cust_all_to_ldg_core_banking[["m_cust_all_to_ldg_core_banking"]]
  nm_cust_all_to_ldg_exa[["m_cust_all_to_ldg_exa"]]
  nm_cust_all_to_ldg_hc[["m_cust_all_to_ldg_hc"]]
  nm_cust_all_to_ldg_jfast[["m_cust_all_to_ldg_jfast"]]
  nm_cust_all_to_ldg_nos[["m_cust_all_to_ldg_nos"]]
  nm_cust_all_to_ldg_nos_medina[["m_cust_all_to_ldg_nos_medina"]]
  nm_cust_all_to_ldg_wise[["m_cust_all_to_ldg_wise"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nMapping1[["Mapping1"]]
  nCommand_Task["Command_Task"]
  nStart_Event --> nMapping1
  nInclusive_Gateway -->|default| nm_cust_all_to_ldg_appik
  nInclusive_Gateway --> nm_cust_all_to_ldg_bsi_smart
  nInclusive_Gateway --> nm_cust_all_to_ldg_byond
  nInclusive_Gateway --> nm_cust_all_to_ldg_core_banking
  nInclusive_Gateway --> nm_cust_all_to_ldg_exa
  nInclusive_Gateway --> nm_cust_all_to_ldg_hc
  nInclusive_Gateway --> nm_cust_all_to_ldg_jfast
  nInclusive_Gateway --> nm_cust_all_to_ldg_nos
  nInclusive_Gateway --> nm_cust_all_to_ldg_nos_medina
  nInclusive_Gateway --> nm_cust_all_to_ldg_wise
  nm_cust_all_to_ldg_appik --> nExclusive_Gateway
  nm_cust_all_to_ldg_bsi_smart --> nExclusive_Gateway
  nm_cust_all_to_ldg_byond --> nExclusive_Gateway
  nm_cust_all_to_ldg_core_banking --> nExclusive_Gateway
  nm_cust_all_to_ldg_exa --> nExclusive_Gateway
  nm_cust_all_to_ldg_hc --> nExclusive_Gateway
  nm_cust_all_to_ldg_jfast --> nExclusive_Gateway
  nm_cust_all_to_ldg_nos --> nExclusive_Gateway
  nm_cust_all_to_ldg_nos_medina --> nExclusive_Gateway
  nm_cust_all_to_ldg_wise --> nExclusive_Gateway
  nExclusive_Gateway --> nCommand_Task
  nMapping1 --> nInclusive_Gateway
  nCommand_Task --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_status | string | Please enter default value |
| v_status_1 | integer |  |
| v_status_2 | integer |  |
| v_status_3 | integer |  |
| v_status_4 | integer |  |
| v_status_5 | integer |  |
| v_status_6 | integer |  |
| v_status_7 | integer |  |
| v_status_8 | integer |  |
| v_status_9 | integer |  |
| v_status_10 | integer |  |
| v_status_11 | integer |  |
| v_status_12 | integer |  |
| v_status_13 | integer |  |
| v_status_14 | integer |  |
| v_status_15 | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| Inclusive_Gateway | ParallelAndGateway |  |
| m_cust_all_to_ldg_appik | Mapping | runs mapping 'm_cust_all_to_ldg_appik' |
| m_cust_all_to_ldg_bsi_smart | Mapping | runs mapping 'm_cust_all_to_ldg_bsi_smart' |
| m_cust_all_to_ldg_byond | Mapping | runs mapping 'm_cust_all_to_ldg_byond' |
| m_cust_all_to_ldg_core_banking | Mapping | runs mapping 'm_cust_all_to_ldg_core_banking' |
| m_cust_all_to_ldg_exa | Mapping | runs mapping 'm_cust_all_to_ldg_exa' |
| m_cust_all_to_ldg_hc | Mapping | runs mapping 'm_cust_all_to_ldg_hc' |
| m_cust_all_to_ldg_jfast | Mapping | runs mapping 'm_cust_all_to_ldg_jfast' |
| m_cust_all_to_ldg_nos | Mapping | runs mapping 'm_cust_all_to_ldg_nos' |
| m_cust_all_to_ldg_nos_medina | Mapping | runs mapping 'm_cust_all_to_ldg_nos_medina' |
| m_cust_all_to_ldg_wise | Mapping | runs mapping 'm_cust_all_to_ldg_wise' |
| Exclusive_Gateway | ExclusiveGateway |  |
| Mapping1 | Mapping | runs mapping 'Mapping1' |
| Command_Task | Command | 'source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh wfs startWorkflow -sn INFA_BSI_DIS_PROD -dn INFA_BSI_PROD -un Administrator -a App_Recover_Data -wf CopyOf_wf_ldg_pt_dq_mdm -w' |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Mapping1 |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_appik |  | yes |
| Inclusive_Gateway | m_cust_all_to_ldg_bsi_smart |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_byond |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_core_banking |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_exa |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_hc |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_jfast |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_nos |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_nos_medina |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_wise |  |  |
| m_cust_all_to_ldg_appik | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_bsi_smart | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_byond | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_core_banking | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_exa | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_hc | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_jfast | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_nos | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_nos_medina | Exclusive_Gateway |  |  |
| m_cust_all_to_ldg_wise | Exclusive_Gateway |  |  |
| Exclusive_Gateway | Command_Task |  |  |
| Mapping1 | Inclusive_Gateway |  |  |
| Command_Task | End_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-18 | Medium | Workflows that are not part of any application (cannot be deployed/started by infacmd wfs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-CopyOf_wf_cust_all_to_ldg | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
