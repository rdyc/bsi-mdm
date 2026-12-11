# Workflow `wf_hist_surrounding`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_hist_surrounding |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 1, Mapping 15, ParallelAndGateway 1, ExclusiveGateway 1 |
| Sequence flows | 32 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 0 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_repl_hist_nos_gadai[["m_repl_hist_nos_gadai"]]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nm_repl_hist_nos_classic_cilem[["m_repl_hist_nos_classic_cilem"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_repl_hist_nos_prapen[["m_repl_hist_nos_prapen"]]
  nm_repl_hist_nos_migol[["m_repl_hist_nos_migol"]]
  nm_repl_hist_nos_migol_top_up[["m_repl_hist_nos_migol_top_up"]]
  nm_repl_hist_sla_realtime[["m_repl_hist_sla_realtime"]]
  nm_repl_hist_nos_medina[["m_repl_hist_nos_medina"]]
  nm_repl_hist_hc_asscend[["m_repl_hist_hc_asscend"]]
  nm_repl_hist_hc_fcos[["m_repl_hist_hc_fcos"]]
  nm_repl_hist_appik[["m_repl_hist_appik"]]
  nm_repl_hist_byond[["m_repl_hist_byond"]]
  nm_repl_hist_wise[["m_repl_hist_wise"]]
  nm_repl_hist_exa[["m_repl_hist_exa"]]
  nm_repl_hist_bsi_smart[["m_repl_hist_bsi_smart"]]
  nm_repl_hist_jfast[["m_repl_hist_jfast"]]
  nStart_Event --> nInclusive_Gateway
  nm_repl_hist_nos_gadai --> nExclusive_Gateway
  nInclusive_Gateway -->|default| nm_repl_hist_nos_gadai
  nInclusive_Gateway --> nm_repl_hist_nos_classic_cilem
  nInclusive_Gateway --> nm_repl_hist_sla_realtime
  nInclusive_Gateway --> nm_repl_hist_nos_migol_top_up
  nInclusive_Gateway --> nm_repl_hist_nos_migol
  nInclusive_Gateway --> nm_repl_hist_hc_asscend
  nInclusive_Gateway --> nm_repl_hist_byond
  nInclusive_Gateway --> nm_repl_hist_nos_prapen
  nInclusive_Gateway --> nm_repl_hist_appik
  nInclusive_Gateway --> nm_repl_hist_nos_medina
  nInclusive_Gateway --> nm_repl_hist_wise
  nInclusive_Gateway --> nm_repl_hist_hc_fcos
  nInclusive_Gateway --> nm_repl_hist_exa
  nInclusive_Gateway --> nm_repl_hist_jfast
  nInclusive_Gateway --> nm_repl_hist_bsi_smart
  nm_repl_hist_nos_classic_cilem --> nExclusive_Gateway
  nExclusive_Gateway --> nEnd_Event
  nm_repl_hist_nos_prapen --> nExclusive_Gateway
  nm_repl_hist_nos_migol --> nExclusive_Gateway
  nm_repl_hist_nos_migol_top_up --> nExclusive_Gateway
  nm_repl_hist_sla_realtime --> nExclusive_Gateway
  nm_repl_hist_nos_medina --> nExclusive_Gateway
  nm_repl_hist_hc_asscend --> nExclusive_Gateway
  nm_repl_hist_hc_fcos --> nExclusive_Gateway
  nm_repl_hist_appik --> nExclusive_Gateway
  nm_repl_hist_byond --> nExclusive_Gateway
  nm_repl_hist_wise --> nExclusive_Gateway
  nm_repl_hist_exa --> nExclusive_Gateway
  nm_repl_hist_bsi_smart --> nExclusive_Gateway
  nm_repl_hist_jfast --> nExclusive_Gateway
```

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_repl_hist_nos_gadai | Mapping | runs mapping `m_repl_hist_nos_gadai` |
| Inclusive_Gateway | ParallelAndGateway |  |
| m_repl_hist_nos_classic_cilem | Mapping | runs mapping `m_repl_hist_nos_classic_cilem` |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_repl_hist_nos_prapen | Mapping | runs mapping `m_repl_hist_nos_prapen` |
| m_repl_hist_nos_migol | Mapping | runs mapping `m_repl_hist_nos_migol` |
| m_repl_hist_nos_migol_top_up | Mapping | runs mapping `m_repl_hist_nos_migol_top_up` |
| m_repl_hist_sla_realtime | Mapping | runs mapping `m_repl_hist_sla_realtime` |
| m_repl_hist_nos_medina | Mapping | runs mapping `m_repl_hist_nos_medina` |
| m_repl_hist_hc_asscend | Mapping | runs mapping `m_repl_hist_hc_asscend` |
| m_repl_hist_hc_fcos | Mapping | runs mapping `m_repl_hist_hc_fcos` |
| m_repl_hist_appik | Mapping | runs mapping `m_repl_hist_appik` |
| m_repl_hist_byond | Mapping | runs mapping `m_repl_hist_byond` |
| m_repl_hist_wise | Mapping | runs mapping `m_repl_hist_wise` |
| m_repl_hist_exa | Mapping | runs mapping `m_repl_hist_exa` |
| m_repl_hist_bsi_smart | Mapping | runs mapping `m_repl_hist_bsi_smart` |
| m_repl_hist_jfast | Mapping | runs mapping `m_repl_hist_jfast` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 15 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 15 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_repl_hist_nos_gadai and 14 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| m_repl_hist_nos_gadai | Exclusive_Gateway |  |  |
| Inclusive_Gateway | m_repl_hist_nos_gadai |  | yes |
| Inclusive_Gateway | m_repl_hist_nos_classic_cilem |  |  |
| Inclusive_Gateway | m_repl_hist_sla_realtime |  |  |
| Inclusive_Gateway | m_repl_hist_nos_migol_top_up |  |  |
| Inclusive_Gateway | m_repl_hist_nos_migol |  |  |
| Inclusive_Gateway | m_repl_hist_hc_asscend |  |  |
| Inclusive_Gateway | m_repl_hist_byond |  |  |
| Inclusive_Gateway | m_repl_hist_nos_prapen |  |  |
| Inclusive_Gateway | m_repl_hist_appik |  |  |
| Inclusive_Gateway | m_repl_hist_nos_medina |  |  |
| Inclusive_Gateway | m_repl_hist_wise |  |  |
| Inclusive_Gateway | m_repl_hist_hc_fcos |  |  |
| Inclusive_Gateway | m_repl_hist_exa |  |  |
| Inclusive_Gateway | m_repl_hist_jfast |  |  |
| Inclusive_Gateway | m_repl_hist_bsi_smart |  |  |
| m_repl_hist_nos_classic_cilem | Exclusive_Gateway |  |  |
| Exclusive_Gateway | End_Event |  |  |
| m_repl_hist_nos_prapen | Exclusive_Gateway |  |  |
| m_repl_hist_nos_migol | Exclusive_Gateway |  |  |
| m_repl_hist_nos_migol_top_up | Exclusive_Gateway |  |  |
| m_repl_hist_sla_realtime | Exclusive_Gateway |  |  |
| m_repl_hist_nos_medina | Exclusive_Gateway |  |  |
| m_repl_hist_hc_asscend | Exclusive_Gateway |  |  |
| m_repl_hist_hc_fcos | Exclusive_Gateway |  |  |
| m_repl_hist_appik | Exclusive_Gateway |  |  |
| m_repl_hist_byond | Exclusive_Gateway |  |  |
| m_repl_hist_wise | Exclusive_Gateway |  |  |
| m_repl_hist_exa | Exclusive_Gateway |  |  |
| m_repl_hist_bsi_smart | Exclusive_Gateway |  |  |
| m_repl_hist_jfast | Exclusive_Gateway |  |  |

---
_MDM_BSI-WF-wf_hist_surrounding | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
