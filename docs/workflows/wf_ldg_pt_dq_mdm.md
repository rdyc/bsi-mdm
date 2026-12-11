# Workflow `wf_ldg_pt_dq_mdm`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_ldg_pt_dq_mdm |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing |
| In application(s) | App_Main_Independent, App_Main_Process |
| Tasks | Start 1, End 1, Mapping 79, ParallelAndGateway 1, ExclusiveGateway 1, Assignment 1 |
| Sequence flows | 94 |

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
  nm_ldg_beneficial_appik[["m_ldg_beneficial_appik"]]
  nm_ldg_contact_appik[["m_ldg_contact_appik"]]
  nm_ldg_customer_appik[["m_ldg_customer_appik"]]
  nm_ldg_pasangan_appik[["m_ldg_pasangan_appik"]]
  nm_ldg_pengurus_appik[["m_ldg_pengurus_appik"]]
  nm_ldg_perusahaan_appik[["m_ldg_perusahaan_appik"]]
  nm_ldg_supercif_appik[["m_ldg_supercif_appik"]]
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_ldg_beneficial_b_smart[["m_ldg_beneficial_b_smart"]]
  nm_ldg_contact_b_smart[["m_ldg_contact_b_smart"]]
  nm_ldg_customer_b_smart[["m_ldg_customer_b_smart"]]
  nm_ldg_pasangan_b_smart[["m_ldg_pasangan_b_smart"]]
  nm_ldg_pengurus_b_smart[["m_ldg_pengurus_b_smart"]]
  nm_ldg_perusahaan_b_smart[["m_ldg_perusahaan_b_smart"]]
  nm_ldg_supercif_b_smart[["m_ldg_supercif_b_smart"]]
  nm_ldg_beneficial_byond[["m_ldg_beneficial_byond"]]
  nm_ldg_contact_byond[["m_ldg_contact_byond"]]
  nm_ldg_customer_byond[["m_ldg_customer_byond"]]
  nm_ldg_pasangan_byond[["m_ldg_pasangan_byond"]]
  nm_ldg_pengurus_byond[["m_ldg_pengurus_byond"]]
  nm_ldg_perusahaan_byond[["m_ldg_perusahaan_byond"]]
  nm_ldg_supercif_byond[["m_ldg_supercif_byond"]]
  nm_ldg_beneficial_core[["m_ldg_beneficial_core"]]
  nm_ldg_contact_core[["m_ldg_contact_core"]]
  nm_ldg_customer_core[["m_ldg_customer_core"]]
  nm_ldg_pasangan_core[["m_ldg_pasangan_core"]]
  nm_ldg_pengurus_core[["m_ldg_pengurus_core"]]
  nm_ldg_perusahaan_core[["m_ldg_perusahaan_core"]]
  nm_ldg_supercif_core[["m_ldg_supercif_core"]]
  nm_ldg_customer_dpst[["m_ldg_customer_dpst"]]
  nm_ldg_supercif_dpst[["m_ldg_supercif_dpst"]]
  nm_ldg_beneficial_exa[["m_ldg_beneficial_exa"]]
  nm_ldg_contact_exa[["m_ldg_contact_exa"]]
  nm_ldg_customer_exa[["m_ldg_customer_exa"]]
  nm_ldg_pasangan_exa[["m_ldg_pasangan_exa"]]
  nm_ldg_pengurus_exa[["m_ldg_pengurus_exa"]]
  nm_ldg_perusahaan_exa[["m_ldg_perusahaan_exa"]]
  nm_ldg_supercif_exa[["m_ldg_supercif_exa"]]
  nm_ldg_beneficial_hc[["m_ldg_beneficial_hc"]]
  nm_ldg_contact_hc[["m_ldg_contact_hc"]]
  nm_ldg_customer_hc[["m_ldg_customer_hc"]]
  nm_ldg_pasangan_hc[["m_ldg_pasangan_hc"]]
  nm_ldg_pengurus_hc[["m_ldg_pengurus_hc"]]
  nm_ldg_perusahaan_hc[["m_ldg_perusahaan_hc"]]
  nm_ldg_supercif_hc[["m_ldg_supercif_hc"]]
  nm_ldg_beneficial_jfast[["m_ldg_beneficial_jfast"]]
  nm_ldg_contact_jfast[["m_ldg_contact_jfast"]]
  nm_ldg_customer_jfast[["m_ldg_customer_jfast"]]
  nm_ldg_pasangan_jfast[["m_ldg_pasangan_jfast"]]
  nm_ldg_pengurus_jfast[["m_ldg_pengurus_jfast"]]
  nm_ldg_perusahaan_jfast[["m_ldg_perusahaan_jfast"]]
  nm_ldg_supercif_jfast[["m_ldg_supercif_jfast"]]
  nm_ldg_beneficial_nos[["m_ldg_beneficial_nos"]]
  nm_ldg_contact_nos[["m_ldg_contact_nos"]]
  nm_ldg_customer_nos[["m_ldg_customer_nos"]]
  nm_ldg_pasangan_nos[["m_ldg_pasangan_nos"]]
  nm_ldg_pengurus_nos[["m_ldg_pengurus_nos"]]
  nm_ldg_perusahaan_nos[["m_ldg_perusahaan_nos"]]
  nm_ldg_supercif_nos[["m_ldg_supercif_nos"]]
  nm_ldg_beneficial_nosm[["m_ldg_beneficial_nosm"]]
  nm_ldg_contact_nosm[["m_ldg_contact_nosm"]]
  nm_ldg_customer_nosm[["m_ldg_customer_nosm"]]
  nm_ldg_pasangan_nosm[["m_ldg_pasangan_nosm"]]
  nm_ldg_pengurus_nosm[["m_ldg_pengurus_nosm"]]
  nm_ldg_perusahaan_nosm[["m_ldg_perusahaan_nosm"]]
  nm_ldg_supercif_nosm[["m_ldg_supercif_nosm"]]
  nm_ldg_customer_pembiayaan[["m_ldg_customer_pembiayaan"]]
  nm_ldg_supercif_pembiayaan[["m_ldg_supercif_pembiayaan"]]
  nm_ldg_customer_scif[["m_ldg_customer_scif"]]
  nm_ldg_supercif_scif[["m_ldg_supercif_scif"]]
  nm_ldg_customer_tabungan[["m_ldg_customer_tabungan"]]
  nm_ldg_supercif_tabungan[["m_ldg_supercif_tabungan"]]
  nm_ldg_beneficial_wise[["m_ldg_beneficial_wise"]]
  nm_ldg_contact_wise[["m_ldg_contact_wise"]]
  nm_ldg_customer_wise[["m_ldg_customer_wise"]]
  nm_ldg_pasangan_wise[["m_ldg_pasangan_wise"]]
  nm_ldg_pengurus_wise[["m_ldg_pengurus_wise"]]
  nm_ldg_perusahaan_wise[["m_ldg_perusahaan_wise"]]
  nm_ldg_supercif_wise[["m_ldg_supercif_wise"]]
  nm_write_status[["m_write_status"]]
  nat_get_status("at_get_status")
  nStart_Event --> nInclusive_Gateway
  nm_ldg_beneficial_appik --> nm_ldg_contact_appik
  nm_ldg_contact_appik --> nm_ldg_customer_appik
  nm_ldg_customer_appik --> nm_ldg_pasangan_appik
  nm_ldg_pasangan_appik --> nm_ldg_pengurus_appik
  nm_ldg_pengurus_appik --> nm_ldg_perusahaan_appik
  nm_ldg_perusahaan_appik --> nm_ldg_supercif_appik
  nm_ldg_supercif_appik --> nExclusive_Gateway
  nInclusive_Gateway -->|default| nm_ldg_beneficial_b_smart
  nInclusive_Gateway --> nm_ldg_beneficial_appik
  nInclusive_Gateway --> nm_ldg_beneficial_byond
  nInclusive_Gateway --> nm_ldg_beneficial_exa
  nInclusive_Gateway --> nm_ldg_beneficial_hc
  nInclusive_Gateway --> nm_ldg_beneficial_jfast
  nInclusive_Gateway --> nm_ldg_beneficial_nos
  nInclusive_Gateway --> nm_ldg_beneficial_nosm
  nInclusive_Gateway --> nm_ldg_beneficial_wise
  nInclusive_Gateway --> nm_ldg_customer_scif
  nInclusive_Gateway --> nm_ldg_customer_pembiayaan
  nInclusive_Gateway --> nm_ldg_customer_dpst
  nExclusive_Gateway --> nm_ldg_beneficial_core
  nm_ldg_beneficial_b_smart --> nm_ldg_contact_b_smart
  nm_ldg_contact_b_smart --> nm_ldg_customer_b_smart
  nm_ldg_customer_b_smart --> nm_ldg_pasangan_b_smart
  nm_ldg_pasangan_b_smart --> nm_ldg_pengurus_b_smart
  nm_ldg_pengurus_b_smart --> nm_ldg_perusahaan_b_smart
  nm_ldg_perusahaan_b_smart --> nm_ldg_supercif_b_smart
  nm_ldg_supercif_b_smart --> nExclusive_Gateway
  nm_ldg_beneficial_byond --> nm_ldg_contact_byond
  nm_ldg_contact_byond --> nm_ldg_customer_byond
  nm_ldg_customer_byond --> nm_ldg_pasangan_byond
  nm_ldg_pasangan_byond --> nm_ldg_pengurus_byond
  nm_ldg_pengurus_byond --> nm_ldg_perusahaan_byond
  nm_ldg_perusahaan_byond --> nm_ldg_supercif_byond
  nm_ldg_supercif_byond --> nExclusive_Gateway
  nm_ldg_beneficial_core --> nm_ldg_contact_core
  nm_ldg_contact_core --> nm_ldg_customer_core
  nm_ldg_customer_core --> nm_ldg_pasangan_core
  nm_ldg_pasangan_core --> nm_ldg_pengurus_core
  nm_ldg_pengurus_core --> nm_ldg_perusahaan_core
  nm_ldg_perusahaan_core --> nm_ldg_supercif_core
  nm_ldg_supercif_core --> nm_ldg_customer_tabungan
  nm_ldg_customer_dpst --> nm_ldg_supercif_dpst
  nm_ldg_supercif_dpst --> nExclusive_Gateway
  nm_ldg_beneficial_exa --> nm_ldg_contact_exa
  nm_ldg_contact_exa --> nm_ldg_customer_exa
  nm_ldg_customer_exa --> nm_ldg_pasangan_exa
  nm_ldg_pasangan_exa --> nm_ldg_pengurus_exa
  nm_ldg_pengurus_exa --> nm_ldg_perusahaan_exa
  nm_ldg_perusahaan_exa --> nm_ldg_supercif_exa
  nm_ldg_supercif_exa --> nExclusive_Gateway
  nm_ldg_beneficial_hc --> nm_ldg_contact_hc
  nm_ldg_contact_hc --> nm_ldg_customer_hc
  nm_ldg_customer_hc --> nm_ldg_pasangan_hc
  nm_ldg_pasangan_hc --> nm_ldg_pengurus_hc
  nm_ldg_pengurus_hc --> nm_ldg_perusahaan_hc
  nm_ldg_perusahaan_hc --> nm_ldg_supercif_hc
  nm_ldg_supercif_hc --> nExclusive_Gateway
  nm_ldg_beneficial_jfast --> nm_ldg_contact_jfast
  nm_ldg_contact_jfast --> nm_ldg_customer_jfast
  nm_ldg_customer_jfast --> nm_ldg_pasangan_jfast
  nm_ldg_pasangan_jfast --> nm_ldg_pengurus_jfast
  nm_ldg_pengurus_jfast --> nm_ldg_perusahaan_jfast
  nm_ldg_perusahaan_jfast --> nm_ldg_supercif_jfast
  nm_ldg_supercif_jfast --> nExclusive_Gateway
  nm_ldg_beneficial_nos --> nm_ldg_contact_nos
  nm_ldg_contact_nos --> nm_ldg_customer_nos
  nm_ldg_customer_nos --> nm_ldg_pasangan_nos
  nm_ldg_pasangan_nos --> nm_ldg_pengurus_nos
  nm_ldg_pengurus_nos --> nm_ldg_perusahaan_nos
  nm_ldg_perusahaan_nos --> nm_ldg_supercif_nos
  nm_ldg_supercif_nos --> nExclusive_Gateway
  nm_ldg_beneficial_nosm --> nm_ldg_contact_nosm
  nm_ldg_contact_nosm --> nm_ldg_customer_nosm
  nm_ldg_customer_nosm --> nm_ldg_pasangan_nosm
  nm_ldg_pasangan_nosm --> nm_ldg_pengurus_nosm
  nm_ldg_pengurus_nosm --> nm_ldg_perusahaan_nosm
  nm_ldg_perusahaan_nosm --> nm_ldg_supercif_nosm
  nm_ldg_supercif_nosm --> nExclusive_Gateway
  nm_ldg_customer_pembiayaan --> nm_ldg_supercif_pembiayaan
  nm_ldg_supercif_pembiayaan --> nExclusive_Gateway
  nm_ldg_customer_scif --> nm_ldg_supercif_scif
  nm_ldg_supercif_scif --> nExclusive_Gateway
  nm_ldg_customer_tabungan --> nm_ldg_supercif_tabungan
  nm_ldg_supercif_tabungan --> nat_get_status
  nm_ldg_beneficial_wise --> nm_ldg_contact_wise
  nm_ldg_contact_wise --> nm_ldg_customer_wise
  nm_ldg_customer_wise --> nm_ldg_pasangan_wise
  nm_ldg_pasangan_wise --> nm_ldg_pengurus_wise
  nm_ldg_pengurus_wise --> nm_ldg_perusahaan_wise
  nm_ldg_perusahaan_wise --> nm_ldg_supercif_wise
  nm_ldg_supercif_wise --> nExclusive_Gateway
  nm_write_status --> nEnd_Event
  nat_get_status --> nm_write_status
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
| m_ldg_beneficial_appik | Mapping | runs mapping `m_ldg_beneficial_appik` |
| m_ldg_contact_appik | Mapping | runs mapping `m_ldg_contact_appik` |
| m_ldg_customer_appik | Mapping | runs mapping `m_ldg_customer_appik` |
| m_ldg_pasangan_appik | Mapping | runs mapping `m_ldg_pasangan_appik` |
| m_ldg_pengurus_appik | Mapping | runs mapping `m_ldg_pengurus_appik` |
| m_ldg_perusahaan_appik | Mapping | runs mapping `m_ldg_perusahaan_appik` |
| m_ldg_supercif_appik | Mapping | runs mapping `m_ldg_supercif_appik` |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_ldg_beneficial_b_smart | Mapping | runs mapping `m_ldg_beneficial_b_smart` |
| m_ldg_contact_b_smart | Mapping | runs mapping `m_ldg_contact_b_smart` |
| m_ldg_customer_b_smart | Mapping | runs mapping `m_ldg_customer_b_smart` |
| m_ldg_pasangan_b_smart | Mapping | runs mapping `m_ldg_pasangan_b_smart` |
| m_ldg_pengurus_b_smart | Mapping | runs mapping `m_ldg_pengurus_b_smart` |
| m_ldg_perusahaan_b_smart | Mapping | runs mapping `m_ldg_perusahaan_b_smart` |
| m_ldg_supercif_b_smart | Mapping | runs mapping `m_ldg_supercif_b_smart` |
| m_ldg_beneficial_byond | Mapping | runs mapping `m_ldg_beneficial_byond` |
| m_ldg_contact_byond | Mapping | runs mapping `m_ldg_contact_byond` |
| m_ldg_customer_byond | Mapping | runs mapping `m_ldg_customer_byond` |
| m_ldg_pasangan_byond | Mapping | runs mapping `m_ldg_pasangan_byond` |
| m_ldg_pengurus_byond | Mapping | runs mapping `m_ldg_pengurus_byond` |
| m_ldg_perusahaan_byond | Mapping | runs mapping `m_ldg_perusahaan_byond` |
| m_ldg_supercif_byond | Mapping | runs mapping `m_ldg_supercif_byond` |
| m_ldg_beneficial_core | Mapping | runs mapping `m_ldg_beneficial_core` |
| m_ldg_contact_core | Mapping | runs mapping `m_ldg_contact_core` |
| m_ldg_customer_core | Mapping | runs mapping `m_ldg_customer_core` |
| m_ldg_pasangan_core | Mapping | runs mapping `m_ldg_pasangan_core` |
| m_ldg_pengurus_core | Mapping | runs mapping `m_ldg_pengurus_core` |
| m_ldg_perusahaan_core | Mapping | runs mapping `m_ldg_perusahaan_core` |
| m_ldg_supercif_core | Mapping | runs mapping `m_ldg_supercif_core` |
| m_ldg_customer_dpst | Mapping | runs mapping `m_ldg_customer_dpst` |
| m_ldg_supercif_dpst | Mapping | runs mapping `m_ldg_supercif_dpst` |
| m_ldg_beneficial_exa | Mapping | runs mapping `m_ldg_beneficial_exa` |
| m_ldg_contact_exa | Mapping | runs mapping `m_ldg_contact_exa` |
| m_ldg_customer_exa | Mapping | runs mapping `m_ldg_customer_exa` |
| m_ldg_pasangan_exa | Mapping | runs mapping `m_ldg_pasangan_exa` |
| m_ldg_pengurus_exa | Mapping | runs mapping `m_ldg_pengurus_exa` |
| m_ldg_perusahaan_exa | Mapping | runs mapping `m_ldg_perusahaan_exa` |
| m_ldg_supercif_exa | Mapping | runs mapping `m_ldg_supercif_exa` |
| m_ldg_beneficial_hc | Mapping | runs mapping `m_ldg_beneficial_hc` |
| m_ldg_contact_hc | Mapping | runs mapping `m_ldg_contact_hc` |
| m_ldg_customer_hc | Mapping | runs mapping `m_ldg_customer_hc` |
| m_ldg_pasangan_hc | Mapping | runs mapping `m_ldg_pasangan_hc` |
| m_ldg_pengurus_hc | Mapping | runs mapping `m_ldg_pengurus_hc` |
| m_ldg_perusahaan_hc | Mapping | runs mapping `m_ldg_perusahaan_hc` |
| m_ldg_supercif_hc | Mapping | runs mapping `m_ldg_supercif_hc` |
| m_ldg_beneficial_jfast | Mapping | runs mapping `m_ldg_beneficial_jfast` |
| m_ldg_contact_jfast | Mapping | runs mapping `m_ldg_contact_jfast` |
| m_ldg_customer_jfast | Mapping | runs mapping `m_ldg_customer_jfast` |
| m_ldg_pasangan_jfast | Mapping | runs mapping `m_ldg_pasangan_jfast` |
| m_ldg_pengurus_jfast | Mapping | runs mapping `m_ldg_pengurus_jfast` |
| m_ldg_perusahaan_jfast | Mapping | runs mapping `m_ldg_perusahaan_jfast` |
| m_ldg_supercif_jfast | Mapping | runs mapping `m_ldg_supercif_jfast` |
| m_ldg_beneficial_nos | Mapping | runs mapping `m_ldg_beneficial_nos` |
| m_ldg_contact_nos | Mapping | runs mapping `m_ldg_contact_nos` |
| m_ldg_customer_nos | Mapping | runs mapping `m_ldg_customer_nos` |
| m_ldg_pasangan_nos | Mapping | runs mapping `m_ldg_pasangan_nos` |
| m_ldg_pengurus_nos | Mapping | runs mapping `m_ldg_pengurus_nos` |
| m_ldg_perusahaan_nos | Mapping | runs mapping `m_ldg_perusahaan_nos` |
| m_ldg_supercif_nos | Mapping | runs mapping `m_ldg_supercif_nos` |
| m_ldg_beneficial_nosm | Mapping | runs mapping `m_ldg_beneficial_nosm` |
| m_ldg_contact_nosm | Mapping | runs mapping `m_ldg_contact_nosm` |
| m_ldg_customer_nosm | Mapping | runs mapping `m_ldg_customer_nosm` |
| m_ldg_pasangan_nosm | Mapping | runs mapping `m_ldg_pasangan_nosm` |
| m_ldg_pengurus_nosm | Mapping | runs mapping `m_ldg_pengurus_nosm` |
| m_ldg_perusahaan_nosm | Mapping | runs mapping `m_ldg_perusahaan_nosm` |
| m_ldg_supercif_nosm | Mapping | runs mapping `m_ldg_supercif_nosm` |
| m_ldg_customer_pembiayaan | Mapping | runs mapping `m_ldg_customer_pembiayaan` |
| m_ldg_supercif_pembiayaan | Mapping | runs mapping `m_ldg_supercif_pembiayaan` |
| m_ldg_customer_scif | Mapping | runs mapping `m_ldg_customer_scif` |
| m_ldg_supercif_scif | Mapping | runs mapping `m_ldg_supercif_scif` |
| m_ldg_customer_tabungan | Mapping | runs mapping `m_ldg_customer_tabungan` |
| m_ldg_supercif_tabungan | Mapping | runs mapping `m_ldg_supercif_tabungan` |
| m_ldg_beneficial_wise | Mapping | runs mapping `m_ldg_beneficial_wise` |
| m_ldg_contact_wise | Mapping | runs mapping `m_ldg_contact_wise` |
| m_ldg_customer_wise | Mapping | runs mapping `m_ldg_customer_wise` |
| m_ldg_pasangan_wise | Mapping | runs mapping `m_ldg_pasangan_wise` |
| m_ldg_pengurus_wise | Mapping | runs mapping `m_ldg_pengurus_wise` |
| m_ldg_perusahaan_wise | Mapping | runs mapping `m_ldg_perusahaan_wise` |
| m_ldg_supercif_wise | Mapping | runs mapping `m_ldg_supercif_wise` |
| m_write_status | Mapping | runs mapping `m_write_status` |
| at_get_status | Assignment | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE($var:v_status_1, 0, 'benef_wise FAILED', 'benef_wise SUCCESS')
|| ';'
|| DECODE($var:v_status_2, 0, 'cont_wise FAILED', 'cont_wise SUCCESS')
|| ';'
|| DECODE($var:v_status_3, 0, 'cust_wise FAILED', 'cust_wise SUCCESS')
|| ';'
|| DECODE($var:v_status_4, 0, 'psng_wise FAILED', 'psng_wise SUCCESS')
|| ';'
|| DECODE($var:v_status_5, 0, 'pngrs_wise FAILED', 'pngrs_wise SUCCESS')
|| ';'
|| DECODE($var:v_status_6, 0, 'prsh_wise FAILED', 'prsh_wise SUCCESS')
|| ';'
|| DECODE($var:v_status_7, 0, 'supercif_wise FAILED', 'supercif_wise SUCCESS')
|| ';'
|| DECODE($var:v_status_8, 0, 'cust_tab FAILED', 'cust_tab SUCCESS')
|| ';'
|| DECODE($var:v_status_9, 0, 'supercif_tab FAILED', 'supercif_tab SUCCESS')
|| ';'
|| DECODE($var:v_status_10, 0, 'cust_scif FAILED', 'cust_scif SUCCESS')
|| ';'
|| DECODE($var:v_status_11, 0, 'supercif_scif FAILED', 'supercif_scif SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_12,
    0,
    'cust_pembiayaan FAILED',
    'cust_pembiayaan SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_13,
    0,
    'supercif_pembiayaan FAILED',
    'supercif_pembiayaan SUCCESS'
)
|| ';'
|| DECODE($var:v_status_14, 0, 'benef_nosm FAILED', 'benef_nosm SUCCESS')
|| ';'
|| DECODE($var:v_status_15, 0, 'cont_nosm FAILED', 'cont_nosm SUCCESS')
|| ';'
|| DECODE($var:v_status_16, 0, 'cust_nosm FAILED', 'cust_nosm SUCCESS')
|| ';'
|| DECODE($var:v_status_17, 0, 'psng_nosm FAILED', 'psng_nosm SUCCESS')
|| ';'
|| DECODE($var:v_status_18, 0, 'pngrs_nosm FAILED', 'pngrs_nosm SUCCESS')
|| ';'
|| DECODE($var:v_status_19, 0, 'prsh_nosm FAILED', 'prsh_nosm SUCCESS')
|| ';'
|| DECODE($var:v_status_20, 0, 'supercif_nosm FAILED', 'supercif_nosm SUCCESS')
|| ';'
|| DECODE($var:v_status_21, 0, 'benef_nos FAILED', 'benef_nos SUCCESS')
|| ';'
|| DECODE($var:v_status_22, 0, 'cont_nos FAILED', 'cont_nos SUCCESS')
|| ';'
|| DECODE($var:v_status_23, 0, 'cust_nos FAILED', 'cust_nos SUCCESS')
|| ';'
|| DECODE($var:v_status_24, 0, 'psng_nos FAILED', 'psng_nos SUCCESS')
|| ';'
|| DECODE($var:v_status_25, 0, 'pngrs_nos FAILED', 'pngrs_nos SUCCESS')
|| ';'
|| DECODE($var:v_status_26, 0, 'prsh_nos FAILED', 'prsh_nos SUCCESS')
|| ';'
|| DECODE($var:v_status_27, 0, 'supercif_nos FAILED', 'supercif_nos SUCCESS')
|| ';'
|| DECODE($var:v_status_28, 0, 'benef_jfast FAILED', 'benef_jfast SUCCESS')
|| ';'
|| DECODE($var:v_status_29, 0, 'cont_jfast FAILED', 'cont_jfast SUCCESS')
|| ';'
|| DECODE($var:v_status_30, 0, 'cust_jfast FAILED', 'cust_jfast SUCCESS')
|| ';'
|| DECODE($var:v_status_31, 0, 'psng_jfast FAILED', 'psng_jfast SUCCESS')
|| ';'
|| DECODE($var:v_status_32, 0, 'pngrs_jfast FAILED', 'pngrs_jfast SUCCESS')
|| ';'
|| DECODE($var:v_status_33, 0, 'prsh_jfast FAILED', 'prsh_jfast SUCCESS')
|| ';'
|| DECODE($var:v_status_34, 0, 'supercif_jfast FAILED', 'supercif_jfast SUCCESS')
|| ';'
|| DECODE($var:v_status_35, 0, 'benef_hc FAILED', 'benef_hc SUCCESS')
|| ';'
|| DECODE($var:v_status_36, 0, 'cont_hc FAILED', 'cont_hc SUCCESS')
|| ';'
|| DECODE($var:v_status_37, 0, 'cust_hc FAILED', 'cust_hc SUCCESS')
|| ';'
|| DECODE($var:v_status_38, 0, 'psng_hc FAILED', 'psng_hc SUCCESS')
|| ';'
|| DECODE($var:v_status_39, 0, 'pngrs_hc FAILED', 'pngrs_hc SUCCESS')
|| ';'
|| DECODE($var:v_status_40, 0, 'prsh_hc FAILED', 'prsh_hc SUCCESS')
|| ';'
|| DECODE($var:v_status_41, 0, 'supercif_hc FAILED', 'supercif_hc SUCCESS')
|| ';'
|| DECODE($var:v_status_42, 0, 'benef_exa FAILED', 'benef_exa SUCCESS')
|| ';'
|| DECODE($var:v_status_43, 0, 'cont_exa FAILED', 'cont_exa SUCCESS')
|| ';'
|| DECODE($var:v_status_44, 0, 'cust_exa FAILED', 'cust_exa SUCCESS')
|| ';'
|| DECODE($var:v_status_45, 0, 'psng_exa FAILED', 'psng_exa SUCCESS')
|| ';'
|| DECODE($var:v_status_46, 0, 'pngrs_exa FAILED', 'pngrs_exa SUCCESS')
|| ';'
|| DECODE($var:v_status_47, 0, 'prsh_exa FAILED', 'prsh_exa SUCCESS')
|| ';'
|| DECODE($var:v_status_48, 0, 'supercif_exa FAILED', 'supercif_exa SUCCESS')
|| ';'
|| DECODE($var:v_status_49, 0, 'cust_dpst FAILED', 'cust_dpst SUCCESS')
|| ';'
|| DECODE($var:v_status_50, 0, 'supercif_dpst FAILED', 'supercif_dpst SUCCESS')
|| ';'
|| DECODE($var:v_status_51, 0, 'benef_core FAILED', 'benef_core SUCCESS')
|| ';'
|| DECODE($var:v_status_52, 0, 'cont_core FAILED', 'cont_core SUCCESS')
|| ';'
|| DECODE($var:v_status_53, 0, 'cust_core FAILED', 'cust_core SUCCESS')
|| ';'
|| DECODE($var:v_status_54, 0, 'psng_core FAILED', 'psng_core SUCCESS')
|| ';'
|| DECODE($var:v_status_55, 0, 'pngrs_core FAILED', 'pngrs_core SUCCESS')
|| ';'
|| DECODE($var:v_status_56, 0, 'prsh_core FAILED', 'prsh_core SUCCESS')
|| ';'
|| DECODE($var:v_status_57, 0, 'supercif_core FAILED', 'supercif_core SUCCESS')
|| ';'
|| DECODE($var:v_status_58, 0, 'benef_byond FAILED', 'benef_byond SUCCESS')
|| ';'
|| DECODE($var:v_status_59, 0, 'cont_byond FAILED', 'cont_byond SUCCESS')
|| ';'
|| DECODE($var:v_status_60, 0, 'cust_byond FAILED', 'cust_byond SUCCESS')
|| ';'
|| DECODE($var:v_status_61, 0, 'psng_byond FAILED', 'psng_byond SUCCESS')
|| ';'
|| DECODE($var:v_status_62, 0, 'pngrs_byond FAILED', 'pngrs_byond SUCCESS')
|| ';'
|| DECODE($var:v_status_63, 0, 'prsh_byond FAILED', 'prsh_byond SUCCESS')
|| ';'
|| DECODE($var:v_status_64, 0, 'supercif_byond FAILED', 'supercif_byond SUCCESS')
|| ';'
|| DECODE($var:v_status_65, 0, 'benef_b_smart FAILED', 'benef_b_smart SUCCESS')
|| ';'
|| DECODE($var:v_status_66, 0, 'cont_b_smart FAILED', 'cont_b_smart SUCCESS')
|| ';'
|| DECODE($var:v_status_67, 0, 'cust_b_smart FAILED', 'cust_b_smart SUCCESS')
|| ';'
|| DECODE($var:v_status_68, 0, 'psng_b_smart FAILED', 'psng_b_smart SUCCESS')
|| ';'
|| DECODE($var:v_status_69, 0, 'pngrs_b_smart FAILED', 'pngrs_b_smart SUCCESS')
|| ';'
|| DECODE($var:v_status_70, 0, 'prsh_b_smart FAILED', 'prsh_b_smart SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_71,
    0,
    'supercif_b_smart FAILED',
    'supercif_b_smart SUCCESS'
)
|| ';'
|| DECODE($var:v_status_72, 0, 'benef_appik FAILED', 'benef_appik SUCCESS')
|| ';'
|| DECODE($var:v_status_73, 0, 'cont_appik FAILED', 'cont_appik SUCCESS')
|| ';'
|| DECODE($var:v_status_74, 0, 'cust_appik FAILED', 'cust_appik SUCCESS')
|| ';'
|| DECODE($var:v_status_75, 0, 'psng_appik FAILED', 'psng_appik SUCCESS')
|| ';'
|| DECODE($var:v_status_76, 0, 'pngrs_appik FAILED', 'pngrs_appik SUCCESS')
|| ';'
|| DECODE($var:v_status_77, 0, 'prsh_appik FAILED', 'prsh_appik SUCCESS')
|| ';'
|| DECODE($var:v_status_78, 0, 'supercif_appik FAILED', 'supercif_appik SUCCESS')
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 79 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 79 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |
| (1 mapping tasks) | Session log name differs from the task name | m_write_status -> m_write_status13 |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_ldg_beneficial_appik and 78 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_ldg_beneficial_appik | output | taskStatus | v_status_72 | taskStatus |
| m_ldg_contact_appik | output | taskStatus | v_status_73 | taskStatus |
| m_ldg_customer_appik | output | taskStatus | v_status_74 | taskStatus |
| m_ldg_pasangan_appik | output | taskStatus | v_status_75 | taskStatus |
| m_ldg_pengurus_appik | output | taskStatus | v_status_76 | taskStatus |
| m_ldg_perusahaan_appik | output | taskStatus | v_status_77 | taskStatus |
| m_ldg_supercif_appik | output | taskStatus | v_status_78 | taskStatus |
| m_ldg_beneficial_b_smart | output | taskStatus | v_status_65 | taskStatus |
| m_ldg_contact_b_smart | output | taskStatus | v_status_66 | taskStatus |
| m_ldg_customer_b_smart | output | taskStatus | v_status_67 | taskStatus |
| m_ldg_pasangan_b_smart | output | taskStatus | v_status_68 | taskStatus |
| m_ldg_pengurus_b_smart | output | taskStatus | v_status_69 | taskStatus |
| m_ldg_perusahaan_b_smart | output | taskStatus | v_status_70 | taskStatus |
| m_ldg_supercif_b_smart | output | taskStatus | v_status_71 | taskStatus |
| m_ldg_beneficial_byond | output | taskStatus | v_status_58 | taskStatus |
| m_ldg_contact_byond | output | taskStatus | v_status_59 | taskStatus |
| m_ldg_customer_byond | output | taskStatus | v_status_60 | taskStatus |
| m_ldg_pasangan_byond | output | taskStatus | v_status_61 | taskStatus |
| m_ldg_pengurus_byond | output | taskStatus | v_status_62 | taskStatus |
| m_ldg_perusahaan_byond | output | taskStatus | v_status_63 | taskStatus |
| m_ldg_supercif_byond | output | taskStatus | v_status_64 | taskStatus |
| m_ldg_beneficial_core | output | taskStatus | v_status_51 | taskStatus |
| m_ldg_contact_core | output | taskStatus | v_status_52 | taskStatus |
| m_ldg_customer_core | output | taskStatus | v_status_53 | taskStatus |
| m_ldg_pasangan_core | output | taskStatus | v_status_54 | taskStatus |
| m_ldg_pengurus_core | output | taskStatus | v_status_55 | taskStatus |
| m_ldg_perusahaan_core | output | taskStatus | v_status_56 | taskStatus |
| m_ldg_supercif_core | output | taskStatus | v_status_57 | taskStatus |
| m_ldg_customer_dpst | output | taskStatus | v_status_49 | taskStatus |
| m_ldg_supercif_dpst | output | taskStatus | v_status_50 | taskStatus |
| m_ldg_beneficial_exa | output | taskStatus | v_status_42 | taskStatus |
| m_ldg_contact_exa | output | taskStatus | v_status_43 | taskStatus |
| m_ldg_customer_exa | output | taskStatus | v_status_44 | taskStatus |
| m_ldg_pasangan_exa | output | taskStatus | v_status_45 | taskStatus |
| m_ldg_pengurus_exa | output | taskStatus | v_status_46 | taskStatus |
| m_ldg_perusahaan_exa | output | taskStatus | v_status_47 | taskStatus |
| m_ldg_supercif_exa | output | taskStatus | v_status_48 | taskStatus |
| m_ldg_beneficial_hc | output | taskStatus | v_status_35 | taskStatus |
| m_ldg_contact_hc | output | taskStatus | v_status_36 | taskStatus |
| m_ldg_customer_hc | output | taskStatus | v_status_37 | taskStatus |
| m_ldg_pasangan_hc | output | taskStatus | v_status_38 | taskStatus |
| m_ldg_pengurus_hc | output | taskStatus | v_status_39 | taskStatus |
| m_ldg_perusahaan_hc | output | taskStatus | v_status_40 | taskStatus |
| m_ldg_supercif_hc | output | taskStatus | v_status_41 | taskStatus |
| m_ldg_beneficial_jfast | output | taskStatus | v_status_28 | taskStatus |
| m_ldg_contact_jfast | output | taskStatus | v_status_29 | taskStatus |
| m_ldg_customer_jfast | output | taskStatus | v_status_30 | taskStatus |
| m_ldg_pasangan_jfast | output | taskStatus | v_status_31 | taskStatus |
| m_ldg_pengurus_jfast | output | taskStatus | v_status_32 | taskStatus |
| m_ldg_perusahaan_jfast | output | taskStatus | v_status_33 | taskStatus |
| m_ldg_supercif_jfast | output | taskStatus | v_status_34 | taskStatus |
| m_ldg_beneficial_nos | output | taskStatus | v_status_21 | taskStatus |
| m_ldg_contact_nos | output | taskStatus | v_status_22 | taskStatus |
| m_ldg_customer_nos | output | taskStatus | v_status_23 | taskStatus |
| m_ldg_pasangan_nos | output | taskStatus | v_status_24 | taskStatus |
| m_ldg_pengurus_nos | output | taskStatus | v_status_25 | taskStatus |
| m_ldg_perusahaan_nos | output | taskStatus | v_status_26 | taskStatus |
| m_ldg_supercif_nos | output | taskStatus | v_status_27 | taskStatus |
| m_ldg_beneficial_nosm | output | taskStatus | v_status_14 | taskStatus |
| m_ldg_contact_nosm | output | taskStatus | v_status_15 | taskStatus |
| m_ldg_customer_nosm | output | taskStatus | v_status_16 | taskStatus |
| m_ldg_pasangan_nosm | output | taskStatus | v_status_17 | taskStatus |
| m_ldg_pengurus_nosm | output | taskStatus | v_status_18 | taskStatus |
| m_ldg_perusahaan_nosm | output | taskStatus | v_status_19 | taskStatus |
| m_ldg_supercif_nosm | output | taskStatus | v_status_20 | taskStatus |
| m_ldg_customer_pembiayaan | output | taskStatus | v_status_12 | taskStatus |
| m_ldg_supercif_pembiayaan | output | taskStatus | v_status_13 | taskStatus |
| m_ldg_customer_scif | output | taskStatus | v_status_10 | taskStatus |
| m_ldg_supercif_scif | output | taskStatus | v_status_11 | taskStatus |
| m_ldg_customer_tabungan | output | taskStatus | v_status_8 | taskStatus |
| m_ldg_supercif_tabungan | output | taskStatus | v_status_9 | taskStatus |
| m_ldg_beneficial_wise | output | taskStatus | v_status_1 | taskStatus |
| m_ldg_contact_wise | output | taskStatus | v_status_2 | taskStatus |
| m_ldg_customer_wise | output | taskStatus | v_status_3 | taskStatus |
| m_ldg_pasangan_wise | output | taskStatus | v_status_4 | taskStatus |
| m_ldg_pengurus_wise | output | taskStatus | v_status_5 | taskStatus |
| m_ldg_perusahaan_wise | output | taskStatus | v_status_6 | taskStatus |
| m_ldg_supercif_wise | output | taskStatus | v_status_7 | taskStatus |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_status | ${var:v_status_all} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| at_get_status | output | ExpressionName | v_status_all | expression |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| m_ldg_beneficial_appik | m_ldg_contact_appik |  |  |
| m_ldg_contact_appik | m_ldg_customer_appik |  |  |
| m_ldg_customer_appik | m_ldg_pasangan_appik |  |  |
| m_ldg_pasangan_appik | m_ldg_pengurus_appik |  |  |
| m_ldg_pengurus_appik | m_ldg_perusahaan_appik |  |  |
| m_ldg_perusahaan_appik | m_ldg_supercif_appik |  |  |
| m_ldg_supercif_appik | Exclusive_Gateway |  |  |
| Inclusive_Gateway | m_ldg_beneficial_b_smart |  | yes |
| Inclusive_Gateway | m_ldg_beneficial_appik |  |  |
| Inclusive_Gateway | m_ldg_beneficial_byond |  |  |
| Inclusive_Gateway | m_ldg_beneficial_exa |  |  |
| Inclusive_Gateway | m_ldg_beneficial_hc |  |  |
| Inclusive_Gateway | m_ldg_beneficial_jfast |  |  |
| Inclusive_Gateway | m_ldg_beneficial_nos |  |  |
| Inclusive_Gateway | m_ldg_beneficial_nosm |  |  |
| Inclusive_Gateway | m_ldg_beneficial_wise |  |  |
| Inclusive_Gateway | m_ldg_customer_scif |  |  |
| Inclusive_Gateway | m_ldg_customer_pembiayaan |  |  |
| Inclusive_Gateway | m_ldg_customer_dpst |  |  |
| Exclusive_Gateway | m_ldg_beneficial_core |  |  |
| m_ldg_beneficial_b_smart | m_ldg_contact_b_smart |  |  |
| m_ldg_contact_b_smart | m_ldg_customer_b_smart |  |  |
| m_ldg_customer_b_smart | m_ldg_pasangan_b_smart |  |  |
| m_ldg_pasangan_b_smart | m_ldg_pengurus_b_smart |  |  |
| m_ldg_pengurus_b_smart | m_ldg_perusahaan_b_smart |  |  |
| m_ldg_perusahaan_b_smart | m_ldg_supercif_b_smart |  |  |
| m_ldg_supercif_b_smart | Exclusive_Gateway |  |  |
| m_ldg_beneficial_byond | m_ldg_contact_byond |  |  |
| m_ldg_contact_byond | m_ldg_customer_byond |  |  |
| m_ldg_customer_byond | m_ldg_pasangan_byond |  |  |
| m_ldg_pasangan_byond | m_ldg_pengurus_byond |  |  |
| m_ldg_pengurus_byond | m_ldg_perusahaan_byond |  |  |
| m_ldg_perusahaan_byond | m_ldg_supercif_byond |  |  |
| m_ldg_supercif_byond | Exclusive_Gateway |  |  |
| m_ldg_beneficial_core | m_ldg_contact_core |  |  |
| m_ldg_contact_core | m_ldg_customer_core |  |  |
| m_ldg_customer_core | m_ldg_pasangan_core |  |  |
| m_ldg_pasangan_core | m_ldg_pengurus_core |  |  |
| m_ldg_pengurus_core | m_ldg_perusahaan_core |  |  |
| m_ldg_perusahaan_core | m_ldg_supercif_core |  |  |
| m_ldg_supercif_core | m_ldg_customer_tabungan |  |  |
| m_ldg_customer_dpst | m_ldg_supercif_dpst |  |  |
| m_ldg_supercif_dpst | Exclusive_Gateway |  |  |
| m_ldg_beneficial_exa | m_ldg_contact_exa |  |  |
| m_ldg_contact_exa | m_ldg_customer_exa |  |  |
| m_ldg_customer_exa | m_ldg_pasangan_exa |  |  |
| m_ldg_pasangan_exa | m_ldg_pengurus_exa |  |  |
| m_ldg_pengurus_exa | m_ldg_perusahaan_exa |  |  |
| m_ldg_perusahaan_exa | m_ldg_supercif_exa |  |  |
| m_ldg_supercif_exa | Exclusive_Gateway |  |  |
| m_ldg_beneficial_hc | m_ldg_contact_hc |  |  |
| m_ldg_contact_hc | m_ldg_customer_hc |  |  |
| m_ldg_customer_hc | m_ldg_pasangan_hc |  |  |
| m_ldg_pasangan_hc | m_ldg_pengurus_hc |  |  |
| m_ldg_pengurus_hc | m_ldg_perusahaan_hc |  |  |
| m_ldg_perusahaan_hc | m_ldg_supercif_hc |  |  |
| m_ldg_supercif_hc | Exclusive_Gateway |  |  |
| m_ldg_beneficial_jfast | m_ldg_contact_jfast |  |  |
| m_ldg_contact_jfast | m_ldg_customer_jfast |  |  |
| m_ldg_customer_jfast | m_ldg_pasangan_jfast |  |  |
| m_ldg_pasangan_jfast | m_ldg_pengurus_jfast |  |  |
| m_ldg_pengurus_jfast | m_ldg_perusahaan_jfast |  |  |
| m_ldg_perusahaan_jfast | m_ldg_supercif_jfast |  |  |
| m_ldg_supercif_jfast | Exclusive_Gateway |  |  |
| m_ldg_beneficial_nos | m_ldg_contact_nos |  |  |
| m_ldg_contact_nos | m_ldg_customer_nos |  |  |
| m_ldg_customer_nos | m_ldg_pasangan_nos |  |  |
| m_ldg_pasangan_nos | m_ldg_pengurus_nos |  |  |
| m_ldg_pengurus_nos | m_ldg_perusahaan_nos |  |  |
| m_ldg_perusahaan_nos | m_ldg_supercif_nos |  |  |
| m_ldg_supercif_nos | Exclusive_Gateway |  |  |
| m_ldg_beneficial_nosm | m_ldg_contact_nosm |  |  |
| m_ldg_contact_nosm | m_ldg_customer_nosm |  |  |
| m_ldg_customer_nosm | m_ldg_pasangan_nosm |  |  |
| m_ldg_pasangan_nosm | m_ldg_pengurus_nosm |  |  |
| m_ldg_pengurus_nosm | m_ldg_perusahaan_nosm |  |  |
| m_ldg_perusahaan_nosm | m_ldg_supercif_nosm |  |  |
| m_ldg_supercif_nosm | Exclusive_Gateway |  |  |
| m_ldg_customer_pembiayaan | m_ldg_supercif_pembiayaan |  |  |
| m_ldg_supercif_pembiayaan | Exclusive_Gateway |  |  |
| m_ldg_customer_scif | m_ldg_supercif_scif |  |  |
| m_ldg_supercif_scif | Exclusive_Gateway |  |  |
| m_ldg_customer_tabungan | m_ldg_supercif_tabungan |  |  |
| m_ldg_supercif_tabungan | at_get_status |  |  |
| m_ldg_beneficial_wise | m_ldg_contact_wise |  |  |
| m_ldg_contact_wise | m_ldg_customer_wise |  |  |
| m_ldg_customer_wise | m_ldg_pasangan_wise |  |  |
| m_ldg_pasangan_wise | m_ldg_pengurus_wise |  |  |
| m_ldg_pengurus_wise | m_ldg_perusahaan_wise |  |  |
| m_ldg_perusahaan_wise | m_ldg_supercif_wise |  |  |
| m_ldg_supercif_wise | Exclusive_Gateway |  |  |
| m_write_status | End_Event |  |  |
| at_get_status | m_write_status |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_ldg_pt_dq_mdm | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
