# Workflow `wf_ldg_pt_dq_mdm_rec`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_ldg_pt_dq_mdm_rec |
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
| Tasks | Start 1, End 1, ParallelAndGateway 1, ExclusiveGateway 1, Mapping 23 |
| Sequence flows | 28 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | (not set) |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 79 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_ldg_beneficial_core[["m_ldg_beneficial_core"]]
  nm_ldg_contact_core[["m_ldg_contact_core"]]
  nm_ldg_customer_core[["m_ldg_customer_core"]]
  nm_ldg_pasangan_core[["m_ldg_pasangan_core"]]
  nm_ldg_pengurus_core[["m_ldg_pengurus_core"]]
  nm_ldg_perusahaan_core[["m_ldg_perusahaan_core"]]
  nm_ldg_supercif_core[["m_ldg_supercif_core"]]
  nm_ldg_beneficial_nos[["m_ldg_beneficial_nos"]]
  nm_ldg_contact_nos[["m_ldg_contact_nos"]]
  nm_ldg_customer_nos[["m_ldg_customer_nos"]]
  nm_ldg_pasangan_nos[["m_ldg_pasangan_nos"]]
  nm_ldg_pengurus_nos[["m_ldg_pengurus_nos"]]
  nm_ldg_perusahaan_nos[["m_ldg_perusahaan_nos"]]
  nm_ldg_supercif_nos[["m_ldg_supercif_nos"]]
  nm_ldg_customer_scif[["m_ldg_customer_scif"]]
  nm_ldg_supercif_scif[["m_ldg_supercif_scif"]]
  nm_ldg_beneficial_wise[["m_ldg_beneficial_wise"]]
  nm_ldg_contact_wise[["m_ldg_contact_wise"]]
  nm_ldg_customer_wise[["m_ldg_customer_wise"]]
  nm_ldg_pasangan_wise[["m_ldg_pasangan_wise"]]
  nm_ldg_pengurus_wise[["m_ldg_pengurus_wise"]]
  nm_ldg_perusahaan_wise[["m_ldg_perusahaan_wise"]]
  nm_ldg_supercif_wise[["m_ldg_supercif_wise"]]
  nStart_Event --> nInclusive_Gateway
  nInclusive_Gateway -->|default| nm_ldg_beneficial_nos
  nInclusive_Gateway --> nm_ldg_beneficial_wise
  nInclusive_Gateway --> nm_ldg_customer_scif
  nExclusive_Gateway --> nm_ldg_beneficial_core
  nm_ldg_beneficial_core --> nm_ldg_contact_core
  nm_ldg_contact_core --> nm_ldg_customer_core
  nm_ldg_customer_core --> nm_ldg_pasangan_core
  nm_ldg_pasangan_core --> nm_ldg_pengurus_core
  nm_ldg_pengurus_core --> nm_ldg_perusahaan_core
  nm_ldg_perusahaan_core --> nm_ldg_supercif_core
  nm_ldg_supercif_core --> nEnd_Event
  nm_ldg_beneficial_nos --> nm_ldg_contact_nos
  nm_ldg_contact_nos --> nm_ldg_customer_nos
  nm_ldg_customer_nos --> nm_ldg_pasangan_nos
  nm_ldg_pasangan_nos --> nm_ldg_pengurus_nos
  nm_ldg_pengurus_nos --> nm_ldg_perusahaan_nos
  nm_ldg_perusahaan_nos --> nm_ldg_supercif_nos
  nm_ldg_supercif_nos --> nExclusive_Gateway
  nm_ldg_customer_scif --> nm_ldg_supercif_scif
  nm_ldg_supercif_scif --> nExclusive_Gateway
  nm_ldg_beneficial_wise --> nm_ldg_contact_wise
  nm_ldg_contact_wise --> nm_ldg_customer_wise
  nm_ldg_customer_wise --> nm_ldg_pasangan_wise
  nm_ldg_pasangan_wise --> nm_ldg_pengurus_wise
  nm_ldg_pengurus_wise --> nm_ldg_perusahaan_wise
  nm_ldg_perusahaan_wise --> nm_ldg_supercif_wise
  nm_ldg_supercif_wise --> nExclusive_Gateway
```

## Variables

| Name | Type | Initial value |
|---|---|---|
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
| v_status_16 | integer |  |
| v_status_17 | integer |  |
| v_status_18 | integer |  |
| v_status_19 | integer |  |
| v_status_20 | integer |  |
| v_status_21 | integer |  |
| v_status_22 | integer |  |
| v_status_23 | integer |  |
| v_status_24 | integer |  |
| v_status_25 | integer |  |
| v_status_26 | integer |  |
| v_status_27 | integer |  |
| v_status_28 | integer |  |
| v_status_29 | integer |  |
| v_status_30 | integer |  |
| v_status_31 | integer |  |
| v_status_32 | integer |  |
| v_status_33 | integer |  |
| v_status_34 | integer |  |
| v_status_35 | integer |  |
| v_status_36 | integer |  |
| v_status_37 | integer |  |
| v_status_38 | integer |  |
| v_status_39 | integer |  |
| v_status_40 | integer |  |
| v_status_41 | integer |  |
| v_status_42 | integer |  |
| v_status_43 | integer |  |
| v_status_44 | integer |  |
| v_status_45 | integer |  |
| v_status_46 | integer |  |
| v_status_47 | integer |  |
| v_status_48 | integer |  |
| v_status_49 | integer |  |
| v_status_50 | integer |  |
| v_status_51 | integer |  |
| v_status_52 | integer |  |
| v_status_53 | integer |  |
| v_status_54 | integer |  |
| v_status_55 | integer |  |
| v_status_56 | integer |  |
| v_status_57 | integer |  |
| v_status_58 | integer |  |
| v_status_59 | integer |  |
| v_status_60 | integer |  |
| v_status_61 | integer |  |
| v_status_62 | integer |  |
| v_status_63 | integer |  |
| v_status_64 | integer |  |
| v_status_65 | integer |  |
| v_status_66 | integer |  |
| v_status_67 | integer |  |
| v_status_68 | integer |  |
| v_status_69 | integer |  |
| v_status_70 | integer |  |
| v_status_71 | integer |  |
| v_status_72 | integer |  |
| v_status_73 | integer |  |
| v_status_74 | integer |  |
| v_status_75 | integer |  |
| v_status_76 | integer |  |
| v_status_77 | integer |  |
| v_status_78 | integer |  |
| v_status_all | string | Please enter default value |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_ldg_beneficial_core | Mapping | runs mapping `m_ldg_beneficial_core` |
| m_ldg_contact_core | Mapping | runs mapping `m_ldg_contact_core` |
| m_ldg_customer_core | Mapping | runs mapping `m_ldg_customer_core` |
| m_ldg_pasangan_core | Mapping | runs mapping `m_ldg_pasangan_core` |
| m_ldg_pengurus_core | Mapping | runs mapping `m_ldg_pengurus_core` |
| m_ldg_perusahaan_core | Mapping | runs mapping `m_ldg_perusahaan_core` |
| m_ldg_supercif_core | Mapping | runs mapping `m_ldg_supercif_core` |
| m_ldg_beneficial_nos | Mapping | runs mapping `m_ldg_beneficial_nos` |
| m_ldg_contact_nos | Mapping | runs mapping `m_ldg_contact_nos` |
| m_ldg_customer_nos | Mapping | runs mapping `m_ldg_customer_nos` |
| m_ldg_pasangan_nos | Mapping | runs mapping `m_ldg_pasangan_nos` |
| m_ldg_pengurus_nos | Mapping | runs mapping `m_ldg_pengurus_nos` |
| m_ldg_perusahaan_nos | Mapping | runs mapping `m_ldg_perusahaan_nos` |
| m_ldg_supercif_nos | Mapping | runs mapping `m_ldg_supercif_nos` |
| m_ldg_customer_scif | Mapping | runs mapping `m_ldg_customer_scif` |
| m_ldg_supercif_scif | Mapping | runs mapping `m_ldg_supercif_scif` |
| m_ldg_beneficial_wise | Mapping | runs mapping `m_ldg_beneficial_wise` |
| m_ldg_contact_wise | Mapping | runs mapping `m_ldg_contact_wise` |
| m_ldg_customer_wise | Mapping | runs mapping `m_ldg_customer_wise` |
| m_ldg_pasangan_wise | Mapping | runs mapping `m_ldg_pasangan_wise` |
| m_ldg_pengurus_wise | Mapping | runs mapping `m_ldg_pengurus_wise` |
| m_ldg_perusahaan_wise | Mapping | runs mapping `m_ldg_perusahaan_wise` |
| m_ldg_supercif_wise | Mapping | runs mapping `m_ldg_supercif_wise` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 23 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 23 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_ldg_beneficial_core and 22 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_ldg_beneficial_core | output | taskStatus | v_status_51 | taskStatus |
| m_ldg_contact_core | output | taskStatus | v_status_52 | taskStatus |
| m_ldg_customer_core | output | taskStatus | v_status_53 | taskStatus |
| m_ldg_pasangan_core | output | taskStatus | v_status_54 | taskStatus |
| m_ldg_pengurus_core | output | taskStatus | v_status_55 | taskStatus |
| m_ldg_perusahaan_core | output | taskStatus | v_status_56 | taskStatus |
| m_ldg_supercif_core | output | taskStatus | v_status_57 | taskStatus |
| m_ldg_beneficial_nos | output | taskStatus | v_status_21 | taskStatus |
| m_ldg_contact_nos | output | taskStatus | v_status_22 | taskStatus |
| m_ldg_customer_nos | output | taskStatus | v_status_23 | taskStatus |
| m_ldg_pasangan_nos | output | taskStatus | v_status_24 | taskStatus |
| m_ldg_pengurus_nos | output | taskStatus | v_status_25 | taskStatus |
| m_ldg_perusahaan_nos | output | taskStatus | v_status_26 | taskStatus |
| m_ldg_supercif_nos | output | taskStatus | v_status_27 | taskStatus |
| m_ldg_customer_scif | output | taskStatus | v_status_10 | taskStatus |
| m_ldg_supercif_scif | output | taskStatus | v_status_11 | taskStatus |
| m_ldg_beneficial_wise | output | taskStatus | v_status_1 | taskStatus |
| m_ldg_contact_wise | output | taskStatus | v_status_2 | taskStatus |
| m_ldg_customer_wise | output | taskStatus | v_status_3 | taskStatus |
| m_ldg_pasangan_wise | output | taskStatus | v_status_4 | taskStatus |
| m_ldg_pengurus_wise | output | taskStatus | v_status_5 | taskStatus |
| m_ldg_perusahaan_wise | output | taskStatus | v_status_6 | taskStatus |
| m_ldg_supercif_wise | output | taskStatus | v_status_7 | taskStatus |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| Inclusive_Gateway | m_ldg_beneficial_nos |  | yes |
| Inclusive_Gateway | m_ldg_beneficial_wise |  |  |
| Inclusive_Gateway | m_ldg_customer_scif |  |  |
| Exclusive_Gateway | m_ldg_beneficial_core |  |  |
| m_ldg_beneficial_core | m_ldg_contact_core |  |  |
| m_ldg_contact_core | m_ldg_customer_core |  |  |
| m_ldg_customer_core | m_ldg_pasangan_core |  |  |
| m_ldg_pasangan_core | m_ldg_pengurus_core |  |  |
| m_ldg_pengurus_core | m_ldg_perusahaan_core |  |  |
| m_ldg_perusahaan_core | m_ldg_supercif_core |  |  |
| m_ldg_supercif_core | End_Event |  |  |
| m_ldg_beneficial_nos | m_ldg_contact_nos |  |  |
| m_ldg_contact_nos | m_ldg_customer_nos |  |  |
| m_ldg_customer_nos | m_ldg_pasangan_nos |  |  |
| m_ldg_pasangan_nos | m_ldg_pengurus_nos |  |  |
| m_ldg_pengurus_nos | m_ldg_perusahaan_nos |  |  |
| m_ldg_perusahaan_nos | m_ldg_supercif_nos |  |  |
| m_ldg_supercif_nos | Exclusive_Gateway |  |  |
| m_ldg_customer_scif | m_ldg_supercif_scif |  |  |
| m_ldg_supercif_scif | Exclusive_Gateway |  |  |
| m_ldg_beneficial_wise | m_ldg_contact_wise |  |  |
| m_ldg_contact_wise | m_ldg_customer_wise |  |  |
| m_ldg_customer_wise | m_ldg_pasangan_wise |  |  |
| m_ldg_pasangan_wise | m_ldg_pengurus_wise |  |  |
| m_ldg_pengurus_wise | m_ldg_perusahaan_wise |  |  |
| m_ldg_perusahaan_wise | m_ldg_supercif_wise |  |  |
| m_ldg_supercif_wise | Exclusive_Gateway |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-32 | Low | 289 workflow variables are declared but never read or written |
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_ldg_pt_dq_mdm_rec | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
