# Workflow `wf_recover`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_recover |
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
| Tasks | Start 1, End 1, Mapping 10, ParallelAndGateway 2, ExclusiveGateway 2 |
| Sequence flows | 18 |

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
  nm_CORE_BANKING[["m_CORE_BANKING"]]
  nm_wise_clone_rec[["m_wise_clone_rec"]]
  nm_int_nos_migol_top_up_rec[["m_int_nos_migol_top_up_rec"]]
  nm_NOS_CLASSIC_MIGOL_TOPUP[["m_NOS_CLASSIC_MIGOL_TOPUP"]]
  nm_int_wise[["m_int_wise"]]
  nm_WISE[["m_WISE"]]
  nm_cust_all_rec[["m_cust_all_rec"]]
  nm_cust_all_to_ldg_core_banking[["m_cust_all_to_ldg_core_banking"]]
  nm_cust_all_to_ldg_nos_rec[["m_cust_all_to_ldg_nos_rec"]]
  nm_cust_all_to_ldg_wise[["m_cust_all_to_ldg_wise"]]
  nInclusive_Gateway2{{"Inclusive_Gateway2"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nStart_Event --> nInclusive_Gateway2
  nm_CORE_BANKING --> nExclusive_Gateway
  nm_wise_clone_rec --> nm_int_wise
  nm_int_nos_migol_top_up_rec --> nm_NOS_CLASSIC_MIGOL_TOPUP
  nm_NOS_CLASSIC_MIGOL_TOPUP --> nExclusive_Gateway
  nm_int_wise --> nm_WISE
  nm_WISE --> nExclusive_Gateway
  nm_cust_all_rec --> nInclusive_Gateway
  nm_cust_all_to_ldg_core_banking --> nEnd_Event
  nm_cust_all_to_ldg_nos_rec --> nExclusive_Gateway1
  nm_cust_all_to_ldg_wise --> nExclusive_Gateway1
  nInclusive_Gateway2 --> nm_wise_clone_rec
  nInclusive_Gateway2 --> nm_int_nos_migol_top_up_rec
  nInclusive_Gateway2 -->|default| nm_CORE_BANKING
  nExclusive_Gateway --> nm_cust_all_rec
  nInclusive_Gateway -->|default| nm_cust_all_to_ldg_nos_rec
  nInclusive_Gateway --> nm_cust_all_to_ldg_wise
  nExclusive_Gateway1 --> nm_cust_all_to_ldg_core_banking
```

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_CORE_BANKING | Mapping | runs mapping `m_CORE_BANKING` |
| m_wise_clone_rec | Mapping | runs mapping `m_wise_clone_rec` |
| m_int_nos_migol_top_up_rec | Mapping | runs mapping `m_int_nos_migol_top_up_rec` |
| m_NOS_CLASSIC_MIGOL_TOPUP | Mapping | runs mapping `m_NOS_CLASSIC_MIGOL_TOPUP` |
| m_int_wise | Mapping | runs mapping `m_int_wise` |
| m_WISE | Mapping | runs mapping `m_WISE` |
| m_cust_all_rec | Mapping | runs mapping `m_cust_all_rec` |
| m_cust_all_to_ldg_core_banking | Mapping | runs mapping `m_cust_all_to_ldg_core_banking` |
| m_cust_all_to_ldg_nos_rec | Mapping | runs mapping `m_cust_all_to_ldg_nos_rec` |
| m_cust_all_to_ldg_wise | Mapping | runs mapping `m_cust_all_to_ldg_wise` |
| Inclusive_Gateway2 | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway1 | ExclusiveGateway |  |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 10 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 10 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_CORE_BANKING and 9 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway2 |  |  |
| m_CORE_BANKING | Exclusive_Gateway |  |  |
| m_wise_clone_rec | m_int_wise |  |  |
| m_int_nos_migol_top_up_rec | m_NOS_CLASSIC_MIGOL_TOPUP |  |  |
| m_NOS_CLASSIC_MIGOL_TOPUP | Exclusive_Gateway |  |  |
| m_int_wise | m_WISE |  |  |
| m_WISE | Exclusive_Gateway |  |  |
| m_cust_all_rec | Inclusive_Gateway |  |  |
| m_cust_all_to_ldg_core_banking | End_Event |  |  |
| m_cust_all_to_ldg_nos_rec | Exclusive_Gateway1 |  |  |
| m_cust_all_to_ldg_wise | Exclusive_Gateway1 |  |  |
| Inclusive_Gateway2 | m_wise_clone_rec |  |  |
| Inclusive_Gateway2 | m_int_nos_migol_top_up_rec |  |  |
| Inclusive_Gateway2 | m_CORE_BANKING |  | yes |
| Exclusive_Gateway | m_cust_all_rec |  |  |
| Inclusive_Gateway | m_cust_all_to_ldg_nos_rec |  | yes |
| Inclusive_Gateway | m_cust_all_to_ldg_wise |  |  |
| Exclusive_Gateway1 | m_cust_all_to_ldg_core_banking |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_recover | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
