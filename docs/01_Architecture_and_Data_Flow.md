# 01 Architecture and data flow

> How data moves from the source systems to the MDM landing tables, layer by layer.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-01 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

**Contents**

1. [End-to-end flow](#end-to-end-flow)
2. [Layers](#layers)
3. [Source systems](#source-systems)
4. [Folder structure](#folder-structure)


Project `MDM_BSI` (annotation: `INFA_BSI_MRS_PROD`) is an Informatica **Developer (DIS) project** that prepares customer data for the Informatica MDM Hub. It contains no Hub configuration (base objects, match rules) - only the ETL / data-quality side.

## End-to-end flow

```mermaid
flowchart LR
  SRC[("Source systems\n15 connections")] -->|"m_int_*  (L1)"| REPL[("REPL_* @Stg")]
  DWH[("DWH core banking")] -->|"m_ds_* (L1)"| CL[("DS_*_CLONE")] --> REPL
  REPL -->|"m_repl_hist_* (L2)"| HIST[("HIST_*")]
  REPL -->|"m_<SOURCE> + cleansing mapplets (L3)"| STG[("STG_*")]
  STG -->|"m_cust_all (L4) union of 20"| CA[("CUSTOMER_ALL")]
  CA -->|"m_cust_all_to_ldg_* (L5)"| LS[("C_LDG_*_STG")]
  LS -->|"m_ldg_* (L6)"| LDG[("C_LDG_* @CMX_ORS  MDM landing")]
  HIST -->|"m_prf_* + r_* rule mapplets"| PRF[("PRF_*")] --> P["Profiles PRF_*"]
  CMX[("CMX_ORS C_BO_*")] -->|"m_ref_* (L0)"| DQ[("C_BO_*_DQ")]
```

## Layers

| Layer | Mappings | Target columns mapped |
|---|---|---|
| C Control / status | 4 | 13 |
| L0 Reference copy (CMX_ORS -> *_DQ) | 25 | 561 |
| L1 Source extract (core-banking DWH clone) | 14 | 144 |
| L1 Source extract (source -> REPL_*) | 30 | 2516 |
| L2 History (REPL_* -> HIST_*) | 19 | 1542 |
| L3 Cleansing (REPL_* -> STG_*) | 20 | 1724 |
| L4 Consolidation (STG_* -> CUSTOMER_ALL) | 1 | 114 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | 15 | 1808 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | 98 | 2105 |
| P Profiling (HIST_* -> PRF_*) | 18 | 2927 |
| X Other | 41 | 2194 |

* **L0** copies Hub code tables (CMX_ORS.C_BO_*) to `*_DQ` tables in staging, used by lookups in the cleansing mapplets.
* **L1** pulls every source (Oracle, SQL Server, JDBC) with a custom SQL query and an incremental watermark (`TABLE_REFRESH_CONTROL`, parameters `$P_UPDATED_AT`, `$P_BATCH`).
* **L2** keeps a history copy (`HIST_*`) with update-else-insert.
* **L3** applies the cleansing mapplets (name, address, gender, ID number, telephone, etc.) and joins the cleansed rows with the raw ones.
* **L4** unions the 20 STG/clone tables into `CUSTOMER_ALL` (post-SQL `SP_CUSTOMER_ALL_POST()`).
* **L5/L6** split CUSTOMER_ALL into the 7 MDM entities per source (customer, contact, beneficial, pasangan, pengurus, perusahaan, supercif) and load the MDM landing tables on `CMX_ORS`.
* **P** profiling mappings evaluate 48 individual and 55 non-individual data-quality rules per source and persist the result.


## Source systems

| Source | Source mapping(s) | Connection | Workflow |
|---|---|---|---|
| Core banking (DWH clone) | m_ds_*, m_int_core_banking_sp, m_int_deposito, m_int_loan, m_int_tabungan, m_int_supercif | DWH | wf_core_banking; wf_p_clone_* (App_p_clone_dwh) |
| NOS Classic (Cilem, Gadai, Prapen, Migol, Migol Top-up, SLA Realtime) | m_int_nos_* | NOS_CLASSIC | wf_source_nos_* |
| NOS Medina | m_int_nos_medina | NOS_MEDINA | wf_source_nos_medina |
| HC Ascend / HC FCOS | m_int_hc_asscend / m_int_fcos | HASANAHCARD_ASCEND / HASANAH_CARD_FCOS | wf_source_hc_asscend / wf_source_fcos |
| APPiK (iKurma/APEL) | m_int_appel_ikurma | iKurma_APEL | wf_source_appik |
| BYOND | m_int_byond | BYOND | wf_source_byond |
| WISE | m_wise_clone / m_int_wise | WISE_GRIYA | wf_source_wise |
| EXA | m_int_exa | EXA | wf_source_exa |
| BSI Smart | m_int_bsi_smart | BSI_SMART (JDBC) | wf_source_bsi_smart |
| JFAST | m_int_jfast | JFAST | wf_source_jfast |

## Folder structure

| Folder | Objects |
|---|---|
| Data_Reference | 107 |
| IDQ_Cleansing | 150 |
| MDM_DQ_Process | 105 |
| MDM_DQ_Reusable_Rules | 143 |
| MDM_Landing | 283 |
| MDM_Landing/Appik | 7 |
| MDM_Landing/B_Smart | 7 |
| MDM_Landing/Byond | 7 |
| MDM_Landing/Core | 7 |
| MDM_Landing/Deposito | 7 |
| MDM_Landing/Exa | 7 |
| MDM_Landing/HC | 7 |
| MDM_Landing/JFast | 7 |
| MDM_Landing/Nos | 7 |
| MDM_Landing/NosMedina | 7 |
| MDM_Landing/Pembiayaan | 7 |
| MDM_Landing/Supercif | 7 |
| MDM_Landing/Tabungan | 7 |
| MDM_Landing/Wise | 7 |
| Profilings | 58 |
| S01_Core_Banking | 71 |
| S02_NOS_Cicil_Emas | 6 |
| S03_NOS_Gadai | 5 |
| S04_NOS_Prapen | 7 |
| S05_NOS_Migol | 8 |
| S06_NOS_Migol_Top_Up | 6 |
| S07_NOS_SLA_Realtime | 4 |
| S08_NOS_Medina | 6 |
| S09_HC_Asscend | 9 |
| S10_HC_Fcos | 12 |
| S11_APPiK | 40 |
| S12_Byond | 5 |
| S13_Wise | 19 |
| S14_EXA | 11 |
| S15_BSI_Smart | 16 |
| S16_J_Fast | 7 |

---
_MDM_BSI-DOC-01 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
