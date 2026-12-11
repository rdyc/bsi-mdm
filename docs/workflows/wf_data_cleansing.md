# Workflow `wf_data_cleansing`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_data_cleansing |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 1, Mapping 21, ParallelAndGateway 2, ExclusiveGateway 2, Assignment 1 |
| Sequence flows | 45 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 23 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nm_NOS_CLASSIC_PRAPEN[["m_NOS_CLASSIC_PRAPEN"]]
  nm_NOS_CLASSIC_REALTIME[["m_NOS_CLASSIC_REALTIME"]]
  nm_NOS_MEDINA[["m_NOS_MEDINA"]]
  nm_WISE[["m_WISE"]]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_EXA[["m_EXA"]]
  nm_APPEL[["m_APPEL"]]
  nm_BSI_SMART[["m_BSI_SMART"]]
  nm_BYOND[["m_BYOND"]]
  nm_CORE_BANKING[["m_CORE_BANKING"]]
  nm_HC_ASSCEND[["m_HC_ASSCEND"]]
  nm_HC_FCOS[["m_HC_FCOS"]]
  nm_NOS_CLASSIC_CILEM[["m_NOS_CLASSIC_CILEM"]]
  nm_NOS_CLASSIC_GADAI[["m_NOS_CLASSIC_GADAI"]]
  nm_NOS_CLASSIC_MIGOL[["m_NOS_CLASSIC_MIGOL"]]
  nm_NOS_CLASSIC_MIGOL_TOPUP[["m_NOS_CLASSIC_MIGOL_TOPUP"]]
  nInclusive_Gateway1{{"Inclusive_Gateway1"}}
  nm_JFAST[["m_JFAST"]]
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nm_DEPOSITO[["m_DEPOSITO"]]
  nm_LOAN[["m_LOAN"]]
  nm_SUPERCIF[["m_SUPERCIF"]]
  nm_TAB_ACCOUNT[["m_TAB_ACCOUNT"]]
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nStart_Event --> nInclusive_Gateway
  nm_NOS_CLASSIC_PRAPEN --> nExclusive_Gateway
  nm_NOS_CLASSIC_REALTIME --> nExclusive_Gateway
  nm_NOS_MEDINA --> nExclusive_Gateway
  nm_WISE --> nExclusive_Gateway
  nInclusive_Gateway -->|default| nm_NOS_CLASSIC_PRAPEN
  nInclusive_Gateway --> nm_NOS_CLASSIC_REALTIME
  nInclusive_Gateway --> nm_NOS_MEDINA
  nInclusive_Gateway --> nm_WISE
  nInclusive_Gateway --> nm_EXA
  nInclusive_Gateway --> nm_BSI_SMART
  nInclusive_Gateway --> nm_BYOND
  nInclusive_Gateway --> nm_APPEL
  nInclusive_Gateway --> nm_DEPOSITO
  nInclusive_Gateway --> nm_LOAN
  nExclusive_Gateway --> nInclusive_Gateway1
  nm_EXA --> nExclusive_Gateway
  nm_APPEL --> nExclusive_Gateway
  nm_BSI_SMART --> nExclusive_Gateway
  nm_BYOND --> nExclusive_Gateway
  nm_CORE_BANKING --> nExclusive_Gateway1
  nm_HC_ASSCEND --> nExclusive_Gateway1
  nm_HC_FCOS --> nExclusive_Gateway1
  nm_NOS_CLASSIC_CILEM --> nExclusive_Gateway1
  nm_NOS_CLASSIC_GADAI --> nExclusive_Gateway1
  nm_NOS_CLASSIC_MIGOL --> nExclusive_Gateway1
  nm_NOS_CLASSIC_MIGOL_TOPUP --> nExclusive_Gateway1
  nInclusive_Gateway1 -->|default| nm_CORE_BANKING
  nInclusive_Gateway1 --> nm_HC_ASSCEND
  nInclusive_Gateway1 --> nm_HC_FCOS
  nInclusive_Gateway1 --> nm_JFAST
  nInclusive_Gateway1 --> nm_NOS_CLASSIC_CILEM
  nInclusive_Gateway1 --> nm_NOS_CLASSIC_MIGOL_TOPUP
  nInclusive_Gateway1 --> nm_NOS_CLASSIC_MIGOL
  nInclusive_Gateway1 --> nm_NOS_CLASSIC_GADAI
  nInclusive_Gateway1 --> nm_SUPERCIF
  nInclusive_Gateway1 --> nm_TAB_ACCOUNT
  nm_JFAST --> nExclusive_Gateway1
  nExclusive_Gateway1 --> nat_get_status
  nm_DEPOSITO --> nExclusive_Gateway
  nm_LOAN --> nExclusive_Gateway
  nm_SUPERCIF --> nExclusive_Gateway1
  nm_TAB_ACCOUNT --> nExclusive_Gateway1
  nat_get_status --> nm_write_status
  nm_write_status --> nEnd_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_ceking | boolean |  |
| v_succes | integer |  |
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
| v_status | string | Please enter default value |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| m_NOS_CLASSIC_PRAPEN | Mapping | runs mapping `m_NOS_CLASSIC_PRAPEN` |
| m_NOS_CLASSIC_REALTIME | Mapping | runs mapping `m_NOS_CLASSIC_REALTIME` |
| m_NOS_MEDINA | Mapping | runs mapping `m_NOS_MEDINA` |
| m_WISE | Mapping | runs mapping `m_WISE` |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_EXA | Mapping | runs mapping `m_EXA` |
| m_APPEL | Mapping | runs mapping `m_APPEL` |
| m_BSI_SMART | Mapping | runs mapping `m_BSI_SMART` |
| m_BYOND | Mapping | runs mapping `m_BYOND` |
| m_CORE_BANKING | Mapping | runs mapping `m_CORE_BANKING` |
| m_HC_ASSCEND | Mapping | runs mapping `m_HC_ASSCEND` |
| m_HC_FCOS | Mapping | runs mapping `m_HC_FCOS` |
| m_NOS_CLASSIC_CILEM | Mapping | runs mapping `m_NOS_CLASSIC_CILEM` |
| m_NOS_CLASSIC_GADAI | Mapping | runs mapping `m_NOS_CLASSIC_GADAI` |
| m_NOS_CLASSIC_MIGOL | Mapping | runs mapping `m_NOS_CLASSIC_MIGOL` |
| m_NOS_CLASSIC_MIGOL_TOPUP | Mapping | runs mapping `m_NOS_CLASSIC_MIGOL_TOPUP` |
| Inclusive_Gateway1 | ParallelAndGateway |  |
| m_JFAST | Mapping | runs mapping `m_JFAST` |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| m_DEPOSITO | Mapping | runs mapping `m_DEPOSITO` |
| m_LOAN | Mapping | runs mapping `m_LOAN` |
| m_SUPERCIF | Mapping | runs mapping `m_SUPERCIF` |
| m_TAB_ACCOUNT | Mapping | runs mapping `m_TAB_ACCOUNT` |
| at_get_status | Assignment | see **E1** below |
| m_write_status | Mapping | runs mapping `m_write_status` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE($var:v_status_1, 0, 'm_LOAN FAILED', 'm_LOAN SUCCESS')
|| ';'
|| DECODE($var:v_status_2, 0, 'm_DEPOSITO FAILED', 'm_DEPOSITO SUCCESS')
|| ';'
|| DECODE($var:v_status_3, 0, 'm_BYOND FAILED', 'm_BYOND SUCCESS')
|| ';'
|| DECODE($var:v_status_4, 0, 'm_BSI_SMART FAILED', 'm_BSI_SMART SUCCESS')
|| ';'
|| DECODE($var:v_status_5, 0, 'm_APPEL FAILED', 'm_APPEL SUCCESS')
|| ';'
|| DECODE($var:v_status_6, 0, 'm_EXA FAILED', 'm_EXA SUCCESS')
|| ';'
|| DECODE($var:v_status_7, 0, 'm_WISE FAILED', 'm_WISE SUCCESS')
|| ';'
|| DECODE($var:v_status_8, 0, 'm_NOS_MEDINA FAILED', 'm_NOS_MEDINA SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_9,
    0,
    'm_NOS_CLASSIC_REALTIME FAILED',
    'm_NOS_CLASSIC_REALTIME SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_10,
    0,
    'm_NOS_CLASSIC_PRAPEN FAILED',
    'm_NOS_CLASSIC_PRAPEN SUCCESS'
)
|| ';'
|| DECODE($var:v_status_11, 0, 'm_TAB_ACCOUNT FAILED', 'm_TAB_ACCOUNT SUCCESS')
|| ';'
|| DECODE($var:v_status_12, 0, 'm_SUPERCIF FAILED', 'm_SUPERCIF SUCCESS')
|| ';'
|| DECODE($var:v_status_13, 0, 'm_JFAST FAILED', 'm_JFAST SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_14,
    0,
    'm_NOS_CLASSIC_MIGOL_TOPUP FAILED',
    'm_NOS_CLASSIC_MIGOL_TOPUP SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_15,
    0,
    'm_NOS_CLASSIC_MIGOL FAILED',
    'm_NOS_CLASSIC_MIGOL SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_16,
    0,
    'm_NOS_CLASSIC_GADAI FAILED',
    'm_NOS_CLASSIC_GADAI SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_17,
    0,
    'm_NOS_CLASSIC_CILEM FAILED',
    'm_NOS_CLASSIC_CILEM SUCCESS'
)
|| ';'
|| DECODE($var:v_status_18, 0, 'm_HC_FCOS FAILED', 'm_HC_FCOS SUCCESS')
|| ';'
|| DECODE($var:v_status_19, 0, 'm_HC_ASSCEND FAILED', 'm_HC_ASSCEND SUCCESS')
|| ';'
|| DECODE($var:v_status_20, 0, 'm_CORE_BANKING FAILED', 'm_CORE_BANKING SUCCESS')
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 21 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 21 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| m_NOS_CLASSIC_PRAPEN | allowtaskrestart | false |
| m_NOS_CLASSIC_REALTIME | allowtaskrestart | false |
| m_NOS_MEDINA | allowtaskrestart | false |
| m_WISE | allowtaskrestart | false |
| m_EXA | allowtaskrestart | false |
| m_APPEL | allowtaskrestart | false |
| m_BSI_SMART | allowtaskrestart | false |
| m_BYOND | allowtaskrestart | false |
| m_CORE_BANKING | allowtaskrestart | false |
| m_HC_ASSCEND | allowtaskrestart | false |
| m_HC_FCOS | allowtaskrestart | false |
| m_NOS_CLASSIC_CILEM | allowtaskrestart | false |
| m_NOS_CLASSIC_GADAI | allowtaskrestart | false |
| m_NOS_CLASSIC_MIGOL | allowtaskrestart | false |
| m_NOS_CLASSIC_MIGOL_TOPUP | allowtaskrestart | false |
| m_JFAST | allowtaskrestart | false |
| m_DEPOSITO | allowtaskrestart | false |
| m_LOAN | allowtaskrestart | false |
| m_SUPERCIF | allowtaskrestart | false |
| m_TAB_ACCOUNT | allowtaskrestart | false |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_NOS_CLASSIC_PRAPEN and 20 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_NOS_CLASSIC_PRAPEN | output | taskStatus | v_status_10 | taskStatus |
| m_NOS_CLASSIC_REALTIME | output | taskStatus | v_status_9 | taskStatus |
| m_NOS_MEDINA | output | taskStatus | v_status_8 | taskStatus |
| m_WISE | output | taskStatus | v_status_7 | taskStatus |
| m_EXA | output | taskStatus | v_status_6 | taskStatus |
| m_APPEL | output | taskStatus | v_status_5 | taskStatus |
| m_BSI_SMART | output | taskStatus | v_status_4 | taskStatus |
| m_BYOND | output | taskStatus | v_status_3 | taskStatus |
| m_CORE_BANKING | output | taskStatus | v_status_20 | taskStatus |
| m_HC_ASSCEND | output | taskStatus | v_status_19 | taskStatus |
| m_HC_FCOS | output | taskStatus | v_status_18 | taskStatus |
| m_NOS_CLASSIC_CILEM | output | taskStatus | v_status_17 | taskStatus |
| m_NOS_CLASSIC_GADAI | output | taskStatus | v_status_16 | taskStatus |
| m_NOS_CLASSIC_MIGOL | output | taskStatus | v_status_15 | taskStatus |
| m_NOS_CLASSIC_MIGOL_TOPUP | output | taskStatus | v_status_14 | taskStatus |
| m_JFAST | output | taskStatus | v_status_13 | taskStatus |
| m_DEPOSITO | output | taskStatus | v_status_2 | taskStatus |
| m_LOAN | output | taskStatus | v_status_1 | taskStatus |
| m_SUPERCIF | output | taskStatus | v_status_12 | taskStatus |
| m_TAB_ACCOUNT | output | taskStatus | v_status_11 | taskStatus |
| at_get_status | output | ExpressionName | v_status | expression |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| m_NOS_CLASSIC_PRAPEN | Exclusive_Gateway |  |  |
| m_NOS_CLASSIC_REALTIME | Exclusive_Gateway |  |  |
| m_NOS_MEDINA | Exclusive_Gateway |  |  |
| m_WISE | Exclusive_Gateway |  |  |
| Inclusive_Gateway | m_NOS_CLASSIC_PRAPEN |  | yes |
| Inclusive_Gateway | m_NOS_CLASSIC_REALTIME |  |  |
| Inclusive_Gateway | m_NOS_MEDINA |  |  |
| Inclusive_Gateway | m_WISE |  |  |
| Inclusive_Gateway | m_EXA |  |  |
| Inclusive_Gateway | m_BSI_SMART |  |  |
| Inclusive_Gateway | m_BYOND |  |  |
| Inclusive_Gateway | m_APPEL |  |  |
| Inclusive_Gateway | m_DEPOSITO |  |  |
| Inclusive_Gateway | m_LOAN |  |  |
| Exclusive_Gateway | Inclusive_Gateway1 |  |  |
| m_EXA | Exclusive_Gateway |  |  |
| m_APPEL | Exclusive_Gateway |  |  |
| m_BSI_SMART | Exclusive_Gateway |  |  |
| m_BYOND | Exclusive_Gateway |  |  |
| m_CORE_BANKING | Exclusive_Gateway1 |  |  |
| m_HC_ASSCEND | Exclusive_Gateway1 |  |  |
| m_HC_FCOS | Exclusive_Gateway1 |  |  |
| m_NOS_CLASSIC_CILEM | Exclusive_Gateway1 |  |  |
| m_NOS_CLASSIC_GADAI | Exclusive_Gateway1 |  |  |
| m_NOS_CLASSIC_MIGOL | Exclusive_Gateway1 |  |  |
| m_NOS_CLASSIC_MIGOL_TOPUP | Exclusive_Gateway1 |  |  |
| Inclusive_Gateway1 | m_CORE_BANKING |  | yes |
| Inclusive_Gateway1 | m_HC_ASSCEND |  |  |
| Inclusive_Gateway1 | m_HC_FCOS |  |  |
| Inclusive_Gateway1 | m_JFAST |  |  |
| Inclusive_Gateway1 | m_NOS_CLASSIC_CILEM |  |  |
| Inclusive_Gateway1 | m_NOS_CLASSIC_MIGOL_TOPUP |  |  |
| Inclusive_Gateway1 | m_NOS_CLASSIC_MIGOL |  |  |
| Inclusive_Gateway1 | m_NOS_CLASSIC_GADAI |  |  |
| Inclusive_Gateway1 | m_SUPERCIF |  |  |
| Inclusive_Gateway1 | m_TAB_ACCOUNT |  |  |
| m_JFAST | Exclusive_Gateway1 |  |  |
| Exclusive_Gateway1 | at_get_status |  |  |
| m_DEPOSITO | Exclusive_Gateway |  |  |
| m_LOAN | Exclusive_Gateway |  |  |
| m_SUPERCIF | Exclusive_Gateway1 |  |  |
| m_TAB_ACCOUNT | Exclusive_Gateway1 |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | End_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Medium | Recovery is on, but some mapping tasks are marked not restartable |
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_data_cleansing | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
