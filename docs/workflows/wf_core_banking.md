# Workflow `wf_core_banking`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_core_banking |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| In application(s) | App_Main_Process, App_p_clone_dwh |
| Tasks | Start 1, End 2, Assignment 5, Mapping 14, ParallelAndGateway 1, ExclusiveGateway 2 |
| Sequence flows | 26 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | true |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 25 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nm_get_last_update_date_deposito[["m_get_last_update_date_deposito"]]
  nm_get_last_update_date_loan[["m_get_last_update_date_loan"]]
  nm_get_last_update_date_tabungan[["m_get_last_update_date_tabungan"]]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nat_convert_date_deposito("at_convert_date_deposito")
  nat_convert_date_loan("at_convert_date_loan")
  nat_convert_date_tabungan("at_convert_date_tabungan")
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_int_loan[["m_int_loan"]]
  nm_int_deposito[["m_int_deposito"]]
  nm_int_tabungan[["m_int_tabungan"]]
  nm_int_supercif[["m_int_supercif"]]
  nm_call_sp_sync_depo_financing[["m_call_sp_sync_depo_financing"]]
  nm_repl_hist_loan[["m_repl_hist_loan"]]
  nm_repl_hist_deposito[["m_repl_hist_deposito"]]
  nm_ds_cif_dup_exists[["m_ds_cif_dup_exists"]]
  nExclusive_Gateway1{"Exclusive_Gateway1"}
  nat_status_cif_dup_exists("at_status_cif_dup_exists")
  nm_call_sp_sync_depo_financing1[["m_call_sp_sync_depo_financing1"]]
  nm_write_status1[["m_write_status1"]]
  nTerminate_Event(("Terminate_Event"))
  nStart_Event --> nInclusive_Gateway
  nat_get_status --> nm_write_status
  nm_write_status --> nEnd_Event
  nm_get_last_update_date_deposito --> nat_convert_date_deposito
  nm_get_last_update_date_loan --> nat_convert_date_loan
  nm_get_last_update_date_tabungan --> nat_convert_date_tabungan
  nInclusive_Gateway -->|default| nm_get_last_update_date_deposito
  nInclusive_Gateway --> nm_get_last_update_date_tabungan
  nInclusive_Gateway --> nm_get_last_update_date_loan
  nat_convert_date_deposito --> nExclusive_Gateway
  nat_convert_date_loan --> nExclusive_Gateway
  nat_convert_date_tabungan --> nExclusive_Gateway
  nExclusive_Gateway --> nm_int_loan
  nm_int_loan --> nm_repl_hist_loan
  nm_int_deposito --> nm_repl_hist_deposito
  nm_int_tabungan --> nm_ds_cif_dup_exists
  nm_int_supercif --> nm_call_sp_sync_depo_financing
  nm_call_sp_sync_depo_financing --> nat_get_status
  nm_repl_hist_loan --> nm_int_deposito
  nm_repl_hist_deposito --> nm_int_tabungan
  nm_ds_cif_dup_exists --> nExclusive_Gateway1
  nExclusive_Gateway1 -->|"v_status_cif_dup=0"| nm_int_supercif
  nExclusive_Gateway1 -->|"v_status_cif_dup=1"| nm_call_sp_sync_depo_financing1
  nat_status_cif_dup_exists --> nm_write_status1
  nm_call_sp_sync_depo_financing1 --> nat_status_cif_dup_exists
  nm_write_status1 --> nTerminate_Event
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_last_update_core_banking | date | 04/20/2026:04:38:52.000 |
| v_last_update_core_banking_str | string | Please enter default value |
| v_last_update_deposito | date | 04/20/2026:04:38:52.000 |
| v_last_update_deposito_str | string | Please enter default value |
| v_last_update_tabungan | date | 04/20/2026:04:38:52.000 |
| v_last_update_tabungan_str | string | Please enter default value |
| v_last_update_loan | date | 04/20/2026:04:38:52.000 |
| v_last_update_loan_str | string | Please enter default value |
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
| v_at_status | integer |  |
| v_user | string | Administrator |
| v_apps_name | string | App_Main_Process |
| v_service_name | string | INFA_BSI_DIS_PROD |
| v_domain_name | string | INFA_BSI_PROD |
| v_status_cif_dup | integer |  |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| at_get_status | Assignment | see **E1** below |
| m_write_status | Mapping | runs mapping `m_write_status` |
| m_get_last_update_date_deposito | Mapping | runs mapping `m_get_last_update_date` |
| m_get_last_update_date_loan | Mapping | runs mapping `m_get_last_update_date` |
| m_get_last_update_date_tabungan | Mapping | runs mapping `m_get_last_update_date` |
| Inclusive_Gateway | ParallelAndGateway |  |
| at_convert_date_deposito | Assignment | `TO_CHAR($var:v_last_update_deposito,'YYMMDDHH24MI')` |
| at_convert_date_loan | Assignment | `TO_CHAR($var:v_last_update_loan,'YYYYMMDDHH24MISS')` |
| at_convert_date_tabungan | Assignment | `TO_CHAR($var:v_last_update_tabungan,'YYMMDDHH24MI')` |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_int_loan | Mapping | runs mapping `m_int_loan` |
| m_int_deposito | Mapping | runs mapping `m_int_deposito` |
| m_int_tabungan | Mapping | runs mapping `m_int_tabungan` |
| m_int_supercif | Mapping | runs mapping `m_int_supercif` |
| m_call_sp_sync_depo_financing | Mapping | runs mapping `m_call_sp_sync_depo_financing` |
| m_repl_hist_loan | Mapping | runs mapping `m_repl_hist_loan` |
| m_repl_hist_deposito | Mapping | runs mapping `m_repl_hist_deposito` |
| m_ds_cif_dup_exists | Mapping | runs mapping `m_ds_cif_dup_exists` |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| at_status_cif_dup_exists | Assignment | see **E2** below |
| m_call_sp_sync_depo_financing1 | Mapping | runs mapping `m_call_sp_sync_depo_financing` |
| m_write_status1 | Mapping | runs mapping `m_write_status` |
| Terminate_Event | End |  |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE($var:v_status_3, 0, 'm_int_loan FAILED', 'm_int_loan SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_4,
    0,
    'm_repl_hist_loan FAILED',
    'm_repl_hist_loan SUCCESS'
)
|| ';'
|| DECODE($var:v_status_5, 0, 'm_int_deposito FAILED', 'm_int_deposito SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_6,
    0,
    'm_repl_hist_deposito FAILED',
    'm_repl_hist_deposito SUCCESS'
)
|| ';'
|| DECODE($var:v_status_7, 0, 'm_int_tabungan FAILED', 'm_int_tabungan SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_8,
    0,
    'm_repl_hist_tabungan FAILED',
    'm_repl_hist_tabungan SUCCESS'
)
|| ';'
|| DECODE($var:v_status_9, 0, 'm_int_supercif FAILED', 'm_int_supercif SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_10,
    0,
    'm_call_sp_sync_depo_financing FAILED',
    'm_call_sp_sync_depo_financing SUCCESS'
)
```

**E2**

```sql
DECODE($var:v_status_3, 0, 'm_int_loan FAILED', 'm_int_loan SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_4,
    0,
    'm_repl_hist_loan FAILED',
    'm_repl_hist_loan SUCCESS'
)
|| ';'
|| DECODE($var:v_status_5, 0, 'm_int_deposito FAILED', 'm_int_deposito SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_6,
    0,
    'm_repl_hist_deposito FAILED',
    'm_repl_hist_deposito SUCCESS'
)
|| ';'
|| DECODE($var:v_status_7, 0, 'm_int_tabungan FAILED', 'm_int_tabungan SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_8,
    0,
    'm_repl_hist_tabungan FAILED',
    'm_repl_hist_tabungan SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_10,
    0,
    'm_call_sp_sync_depo_financing FAILED',
    'm_call_sp_sync_depo_financing SUCCESS'
)
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| Terminate_Event | End mode | TERMINATED |
| (all 14 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 14 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (3 mapping tasks) | Session log name differs from the task name | m_get_last_update_date_deposito -> m_get_last_update_date, m_get_last_update_date_loan -> m_get_last_update_date2, m_get_last_update_date_tabungan -> m_get_last_update_date3 |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| at_get_status and 1 more | output | ExpressionName | v_status | expression |
| m_write_status and 13 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_write_status and 1 more | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status and 1 more | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status and 1 more | input | p_status | ${var:v_status} | Variable |
| m_write_status and 1 more | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| m_get_last_update_date_deposito | input | p_id | 1B | Literal |
| m_get_last_update_date_deposito | output | o_get_last_update_date | v_last_update_deposito | mapping output |
| m_get_last_update_date_loan | input | p_id | 1C | Literal |
| m_get_last_update_date_loan | output | o_get_last_update_date | v_last_update_loan | mapping output |
| m_get_last_update_date_tabungan | input | p_id | 1D | Literal |
| m_get_last_update_date_tabungan | output | o_get_last_update_date | v_last_update_tabungan | mapping output |
| at_convert_date_deposito | output | ExpressionName | v_last_update_deposito_str | expression |
| at_convert_date_loan | output | ExpressionName | v_last_update_loan_str | expression |
| at_convert_date_tabungan | output | ExpressionName | v_last_update_tabungan_str | expression |
| m_int_loan | input | P_UPDATED_AT | ${var:v_last_update_loan_str} | Variable |
| m_int_loan | output | taskStatus | v_status_3 | taskStatus |
| m_int_deposito | input | P_UPDATED_AT | ${var:v_last_update_deposito_str} | Variable |
| m_int_deposito | output | taskStatus | v_status_5 | taskStatus |
| m_int_tabungan | input | P_UPDATED_AT | ${var:v_last_update_tabungan_str} | Variable |
| m_int_tabungan | output | taskStatus | v_status_7 | taskStatus |
| m_int_supercif | output | taskStatus | v_status_9 | taskStatus |
| m_call_sp_sync_depo_financing and 1 more | output | taskStatus | v_status_10 | taskStatus |
| m_repl_hist_loan | output | taskStatus | v_status_4 | taskStatus |
| m_repl_hist_deposito | output | taskStatus | v_status_6 | taskStatus |
| m_ds_cif_dup_exists | output | o_status_clone_cif_dup | v_status_cif_dup | mapping output |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | End_Event |  |  |
| m_get_last_update_date_deposito | at_convert_date_deposito |  |  |
| m_get_last_update_date_loan | at_convert_date_loan |  |  |
| m_get_last_update_date_tabungan | at_convert_date_tabungan |  |  |
| Inclusive_Gateway | m_get_last_update_date_deposito |  | yes |
| Inclusive_Gateway | m_get_last_update_date_tabungan |  |  |
| Inclusive_Gateway | m_get_last_update_date_loan |  |  |
| at_convert_date_deposito | Exclusive_Gateway |  |  |
| at_convert_date_loan | Exclusive_Gateway |  |  |
| at_convert_date_tabungan | Exclusive_Gateway |  |  |
| Exclusive_Gateway | m_int_loan |  |  |
| m_int_loan | m_repl_hist_loan |  |  |
| m_int_deposito | m_repl_hist_deposito |  |  |
| m_int_tabungan | m_ds_cif_dup_exists |  |  |
| m_int_supercif | m_call_sp_sync_depo_financing |  |  |
| m_call_sp_sync_depo_financing | at_get_status |  |  |
| m_repl_hist_loan | m_int_deposito |  |  |
| m_repl_hist_deposito | m_int_tabungan |  |  |
| m_ds_cif_dup_exists | Exclusive_Gateway1 |  |  |
| Exclusive_Gateway1 | m_int_supercif | $var:v_status_cif_dup=0 |  |
| Exclusive_Gateway1 | m_call_sp_sync_depo_financing1 | $var:v_status_cif_dup=1 | yes |
| at_status_cif_dup_exists | m_write_status1 |  |  |
| m_call_sp_sync_depo_financing1 | at_status_cif_dup_exists |  |  |
| m_write_status1 | Terminate_Event |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-22 | Medium | Early stages have no shared data but still run in sequence |
| F-32 | Low | 289 workflow variables are declared but never read or written |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_core_banking | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
