# Workflow `wf_profiling`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_profiling |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | Profilings |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 1, Command 16, ParallelAndGateway 2, Mapping 16, ExclusiveGateway 2 |
| Sequence flows | 51 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | (not set) |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 4 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nct_prf_exa["ct_prf_exa"]
  nct_prf_appel_ikurma["ct_prf_appel_ikurma"]
  nct_prf_bsi_smart["ct_prf_bsi_smart"]
  nct_prf_byond["ct_prf_byond"]
  nct_prf_core_banking["ct_prf_core_banking"]
  nct_prf_hc_asscend["ct_prf_hc_asscend"]
  nct_prf_hc_fcos["ct_prf_hc_fcos"]
  nct_prf_jfast["ct_prf_jfast"]
  nct_prf_nos_cilem["ct_prf_nos_cilem"]
  nct_prf_nos_gadai["ct_prf_nos_gadai"]
  nct_prf_nos_medina["ct_prf_nos_medina"]
  nct_prf_nos_migol["ct_prf_nos_migol"]
  nct_prf_nos_migol_topup["ct_prf_nos_migol_topup"]
  nct_prf_nos_prapen["ct_prf_nos_prapen"]
  nct_prf_sla_realtime["ct_prf_sla_realtime"]
  nct_prf_wise["ct_prf_wise"]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nm_prf_appel[["m_prf_appel"]]
  nm_prf_bsi_smart[["m_prf_bsi_smart"]]
  nm_prf_byond[["m_prf_byond"]]
  nm_prf_core_banking[["m_prf_core_banking"]]
  nm_prf_exa[["m_prf_exa"]]
  nm_prf_hc_asscend[["m_prf_hc_asscend"]]
  nm_prf_hc_fcos[["m_prf_hc_fcos"]]
  nm_prf_jfast[["m_prf_jfast"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nInclusive_Gateway1{{"Inclusive_Gateway1"}}
  nm_prf_nos_classic_cilem[["m_prf_nos_classic_cilem"]]
  nm_prf_nos_classic_gadai[["m_prf_nos_classic_gadai"]]
  nm_prf_nos_classic_migol[["m_prf_nos_classic_migol"]]
  nm_prf_nos_classic_migol_topup[["m_prf_nos_classic_migol_topup"]]
  nm_prf_nos_classic_prapen[["m_prf_nos_classic_prapen"]]
  nm_prf_nos_classic_realtime[["m_prf_nos_classic_realtime"]]
  nm_prf_nos_medina[["m_prf_nos_medina"]]
  nm_prf_wise[["m_prf_wise"]]
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nStart_Event --> nInclusive_Gateway
  nct_prf_exa --> nct_prf_hc_asscend
  nct_prf_appel_ikurma --> nct_prf_bsi_smart
  nct_prf_bsi_smart --> nct_prf_byond
  nct_prf_byond --> nct_prf_core_banking
  nct_prf_core_banking --> nct_prf_exa
  nct_prf_hc_asscend --> nct_prf_hc_fcos
  nct_prf_hc_fcos --> nct_prf_jfast
  nct_prf_jfast --> nct_prf_nos_cilem
  nct_prf_nos_cilem --> nct_prf_nos_gadai
  nct_prf_nos_gadai --> nct_prf_nos_medina
  nct_prf_nos_medina --> nct_prf_nos_migol
  nct_prf_nos_migol --> nct_prf_nos_migol_topup
  nct_prf_nos_migol_topup --> nct_prf_nos_prapen
  nct_prf_nos_prapen --> nct_prf_sla_realtime
  nct_prf_sla_realtime --> nct_prf_wise
  nct_prf_wise --> nEnd_Event
  nInclusive_Gateway -->|default| nm_prf_appel
  nInclusive_Gateway --> nm_prf_bsi_smart
  nInclusive_Gateway --> nm_prf_byond
  nInclusive_Gateway --> nm_prf_core_banking
  nInclusive_Gateway --> nm_prf_exa
  nInclusive_Gateway --> nm_prf_hc_asscend
  nInclusive_Gateway --> nm_prf_hc_fcos
  nInclusive_Gateway --> nm_prf_jfast
  nm_prf_appel --> nExclusive_Gateway
  nm_prf_bsi_smart --> nExclusive_Gateway
  nm_prf_byond --> nExclusive_Gateway
  nm_prf_core_banking --> nExclusive_Gateway
  nm_prf_exa --> nExclusive_Gateway
  nm_prf_hc_asscend --> nExclusive_Gateway
  nm_prf_hc_fcos --> nExclusive_Gateway
  nm_prf_jfast --> nExclusive_Gateway
  nExclusive_Gateway --> nInclusive_Gateway1
  nInclusive_Gateway1 -->|default| nm_prf_nos_classic_cilem
  nInclusive_Gateway1 --> nm_prf_nos_classic_gadai
  nInclusive_Gateway1 --> nm_prf_nos_classic_migol
  nInclusive_Gateway1 --> nm_prf_nos_classic_migol_topup
  nInclusive_Gateway1 --> nm_prf_nos_classic_prapen
  nInclusive_Gateway1 --> nm_prf_nos_medina
  nInclusive_Gateway1 --> nm_prf_nos_classic_realtime
  nInclusive_Gateway1 --> nm_prf_wise
  nm_prf_nos_classic_cilem --> nExclusive_Gateway1
  nm_prf_nos_classic_gadai --> nExclusive_Gateway1
  nm_prf_nos_classic_migol --> nExclusive_Gateway1
  nm_prf_nos_classic_migol_topup --> nExclusive_Gateway1
  nm_prf_nos_classic_prapen --> nExclusive_Gateway1
  nm_prf_nos_classic_realtime --> nExclusive_Gateway1
  nm_prf_nos_medina --> nExclusive_Gateway1
  nm_prf_wise --> nExclusive_Gateway1
  nExclusive_Gateway1 --> nct_prf_appel_ikurma
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_user | string | Administrator |
| v_domain_name | string | INFA_BSI_PROD |
| v_mrs_name | string | INFA_BSI_MRS_PROD |
| v_service_name | string | INFA_BSI_DIS_PROD |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| ct_prf_exa | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_EXA" -w true` |
| ct_prf_appel_ikurma | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_APPEL_IKURMA" -w true` |
| ct_prf_bsi_smart | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_BSI_SMART" -w true` |
| ct_prf_byond | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_BYOND" -w true` |
| ct_prf_core_banking | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_CORE_BANKING" -w true` |
| ct_prf_hc_asscend | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_HC_ASSCEND" -w true` |
| ct_prf_hc_fcos | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_HC_FCOS" -w true` |
| ct_prf_jfast | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_JFAST" -w true` |
| ct_prf_nos_cilem | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_NOS_CILEM" -w true` |
| ct_prf_nos_gadai | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_NOS_GADAI" -w true` |
| ct_prf_nos_medina | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_NOS_MEDINA" -w true` |
| ct_prf_nos_migol | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_NOS_MIGOL" -w true` |
| ct_prf_nos_migol_topup | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_NOS_MIGOL_TOPUP" -w true` |
| ct_prf_nos_prapen | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_NOS_PRAPEN" -w true` |
| ct_prf_sla_realtime | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_NOS_SLA_REALTIME" -w true` |
| ct_prf_wise | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh ps execute -dn ${var:v_domain_name} -un ${var:v_user} -msn ${var:v_mrs_name} -dsn ${var:v_service_name} -ot profile -opn "MDM_BSI/Profilings/PRF_WISE" -w true` |
| Inclusive_Gateway | ParallelAndGateway |  |
| m_prf_appel | Mapping | runs mapping `m_prf_appel` |
| m_prf_bsi_smart | Mapping | runs mapping `m_prf_bsi_smart` |
| m_prf_byond | Mapping | runs mapping `m_prf_byond` |
| m_prf_core_banking | Mapping | runs mapping `m_prf_core_banking` |
| m_prf_exa | Mapping | runs mapping `m_prf_exa` |
| m_prf_hc_asscend | Mapping | runs mapping `m_prf_hc_asscend` |
| m_prf_hc_fcos | Mapping | runs mapping `m_prf_hc_fcos` |
| m_prf_jfast | Mapping | runs mapping `m_prf_jfast` |
| Exclusive_Gateway | ExclusiveGateway |  |
| Inclusive_Gateway1 | ParallelAndGateway |  |
| m_prf_nos_classic_cilem | Mapping | runs mapping `m_prf_nos_classic_cilem` |
| m_prf_nos_classic_gadai | Mapping | runs mapping `m_prf_nos_classic_gadai` |
| m_prf_nos_classic_migol | Mapping | runs mapping `m_prf_nos_classic_migol` |
| m_prf_nos_classic_migol_topup | Mapping | runs mapping `m_prf_nos_classic_migol_topup` |
| m_prf_nos_classic_prapen | Mapping | runs mapping `m_prf_nos_classic_prapen` |
| m_prf_nos_classic_realtime | Mapping | runs mapping `m_prf_nos_classic_realtime` |
| m_prf_nos_medina | Mapping | runs mapping `m_prf_nos_medina` |
| m_prf_wise | Mapping | runs mapping `m_prf_wise` |
| Exclusive_Gateway1 | ExclusiveGateway |  |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 16 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 16 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (all 16 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| ct_prf_exa and 379 more | input | v_user | ${var:v_user} | Variable |
| ct_prf_exa and 136 more | input | v_domain_name | ${var:v_domain_name} | Variable |
| ct_prf_exa and 117 more | input | v_mrs_name | ${var:v_mrs_name} | Variable |
| ct_prf_exa and 105 more | input | v_service_name | ${var:v_service_name} | Variable |
| m_prf_appel and 15 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| ct_prf_exa | ct_prf_hc_asscend |  |  |
| ct_prf_appel_ikurma | ct_prf_bsi_smart |  |  |
| ct_prf_bsi_smart | ct_prf_byond |  |  |
| ct_prf_byond | ct_prf_core_banking |  |  |
| ct_prf_core_banking | ct_prf_exa |  |  |
| ct_prf_hc_asscend | ct_prf_hc_fcos |  |  |
| ct_prf_hc_fcos | ct_prf_jfast |  |  |
| ct_prf_jfast | ct_prf_nos_cilem |  |  |
| ct_prf_nos_cilem | ct_prf_nos_gadai |  |  |
| ct_prf_nos_gadai | ct_prf_nos_medina |  |  |
| ct_prf_nos_medina | ct_prf_nos_migol |  |  |
| ct_prf_nos_migol | ct_prf_nos_migol_topup |  |  |
| ct_prf_nos_migol_topup | ct_prf_nos_prapen |  |  |
| ct_prf_nos_prapen | ct_prf_sla_realtime |  |  |
| ct_prf_sla_realtime | ct_prf_wise |  |  |
| ct_prf_wise | End_Event |  |  |
| Inclusive_Gateway | m_prf_appel |  | yes |
| Inclusive_Gateway | m_prf_bsi_smart |  |  |
| Inclusive_Gateway | m_prf_byond |  |  |
| Inclusive_Gateway | m_prf_core_banking |  |  |
| Inclusive_Gateway | m_prf_exa |  |  |
| Inclusive_Gateway | m_prf_hc_asscend |  |  |
| Inclusive_Gateway | m_prf_hc_fcos |  |  |
| Inclusive_Gateway | m_prf_jfast |  |  |
| m_prf_appel | Exclusive_Gateway |  |  |
| m_prf_bsi_smart | Exclusive_Gateway |  |  |
| m_prf_byond | Exclusive_Gateway |  |  |
| m_prf_core_banking | Exclusive_Gateway |  |  |
| m_prf_exa | Exclusive_Gateway |  |  |
| m_prf_hc_asscend | Exclusive_Gateway |  |  |
| m_prf_hc_fcos | Exclusive_Gateway |  |  |
| m_prf_jfast | Exclusive_Gateway |  |  |
| Exclusive_Gateway | Inclusive_Gateway1 |  |  |
| Inclusive_Gateway1 | m_prf_nos_classic_cilem |  | yes |
| Inclusive_Gateway1 | m_prf_nos_classic_gadai |  |  |
| Inclusive_Gateway1 | m_prf_nos_classic_migol |  |  |
| Inclusive_Gateway1 | m_prf_nos_classic_migol_topup |  |  |
| Inclusive_Gateway1 | m_prf_nos_classic_prapen |  |  |
| Inclusive_Gateway1 | m_prf_nos_medina |  |  |
| Inclusive_Gateway1 | m_prf_nos_classic_realtime |  |  |
| Inclusive_Gateway1 | m_prf_wise |  |  |
| m_prf_nos_classic_cilem | Exclusive_Gateway1 |  |  |
| m_prf_nos_classic_gadai | Exclusive_Gateway1 |  |  |
| m_prf_nos_classic_migol | Exclusive_Gateway1 |  |  |
| m_prf_nos_classic_migol_topup | Exclusive_Gateway1 |  |  |
| m_prf_nos_classic_prapen | Exclusive_Gateway1 |  |  |
| m_prf_nos_classic_realtime | Exclusive_Gateway1 |  |  |
| m_prf_nos_medina | Exclusive_Gateway1 |  |  |
| m_prf_wise | Exclusive_Gateway1 |  |  |
| Exclusive_Gateway1 | ct_prf_appel_ikurma |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_profiling | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
