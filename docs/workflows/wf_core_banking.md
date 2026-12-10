# Workflow `wf_core_banking`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_core_banking |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| In application(s) | App_Main_Process, App_p_clone_dwh |
| Tasks | Start 1, End 2, Assignment 5, Mapping 14, ParallelAndGateway 1, ExclusiveGateway 2 |
| Sequence flows | 26 |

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
| at_get_status | Assignment | 'DECODE($var:v_status_3,0,'m_int_loan FAILED','m_int_loan SUCCESS')\\|\\|';'\\|\\|DECODE($var:v_status_4,0,'m_repl_hist_loan FAILED','m_repl_hist_loan SUCCESS')\\|\\|';'\\|\\|DECODE($var:v_status_5,0,'m_int_deposito FAILED','m_int_deposito SUCCESS')\\|\\|';'\\|\\|DECODE($var:v_status_6,0,'m_repl_hist_deposito FA...' |
| m_write_status | Mapping | runs mapping 'm_write_status' |
| m_get_last_update_date_deposito | Mapping | runs mapping 'm_get_last_update_date' |
| m_get_last_update_date_loan | Mapping | runs mapping 'm_get_last_update_date' |
| m_get_last_update_date_tabungan | Mapping | runs mapping 'm_get_last_update_date' |
| Inclusive_Gateway | ParallelAndGateway |  |
| at_convert_date_deposito | Assignment | 'TO_CHAR($var:v_last_update_deposito,'YYMMDDHH24MI')' |
| at_convert_date_loan | Assignment | 'TO_CHAR($var:v_last_update_loan,'YYYYMMDDHH24MISS')' |
| at_convert_date_tabungan | Assignment | 'TO_CHAR($var:v_last_update_tabungan,'YYMMDDHH24MI')' |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_int_loan | Mapping | runs mapping 'm_int_loan' |
| m_int_deposito | Mapping | runs mapping 'm_int_deposito' |
| m_int_tabungan | Mapping | runs mapping 'm_int_tabungan' |
| m_int_supercif | Mapping | runs mapping 'm_int_supercif' |
| m_call_sp_sync_depo_financing | Mapping | runs mapping 'm_call_sp_sync_depo_financing' |
| m_repl_hist_loan | Mapping | runs mapping 'm_repl_hist_loan' |
| m_repl_hist_deposito | Mapping | runs mapping 'm_repl_hist_deposito' |
| m_ds_cif_dup_exists | Mapping | runs mapping 'm_ds_cif_dup_exists' |
| Exclusive_Gateway1 | ExclusiveGateway |  |
| at_status_cif_dup_exists | Assignment | 'DECODE($var:v_status_3,0,'m_int_loan FAILED','m_int_loan SUCCESS')\\|\\|';'\\|\\|DECODE($var:v_status_4,0,'m_repl_hist_loan FAILED','m_repl_hist_loan SUCCESS')\\|\\|';'\\|\\|DECODE($var:v_status_5,0,'m_int_deposito FAILED','m_int_deposito SUCCESS')\\|\\|';'\\|\\|DECODE($var:v_status_6,0,'m_repl_hist_deposito FA...' |
| m_call_sp_sync_depo_financing1 | Mapping | runs mapping 'm_call_sp_sync_depo_financing' |
| m_write_status1 | Mapping | runs mapping 'm_write_status' |
| Terminate_Event | End |  |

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

---
_MDM_BSI-WF-wf_core_banking | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
