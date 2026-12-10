# 03 Mapping catalog

> Catalogue of all mappings with layer, source, target and run workflow.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-03 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

285 mappings. Layer = position in the pipeline (see [01](01_Architecture_and_Data_Flow.md)). Click a mapping for its column-level specification.

| Layer | Mapping | Folder | Sources | Targets | Cols | Tx | Run by | Findings |
|---|---|---|---|---|---|---|---|---|
| C Control / status | [m_get_last_update_date](mappings/m_get_last_update_date.md) | MDM_DQ_Process | TABLE_REFRESH_CONTROL | DUMMY_TARGET_DATE | 5 | 4 | wf_core_banking, wf_source_appik, wf_source_bsi_smart, wf_source_bsi_smart_old, wf_source_byond, wf_source_exa, wf_source_fcos, wf_source_hc_asscend, wf_source_jfast, wf_source_nos_cicil_emas, wf_source_nos_gadai, wf_source_nos_medina, wf_source_nos_migol, wf_source_nos_migol_top_up, wf_source_nos_prapen, wf_source_nos_sla_realtime |  |
| C Control / status | [m_get_last_update_date_ms](mappings/m_get_last_update_date_ms.md) | MDM_DQ_Process | TABLE_REFRESH_CONTROL | LAST_UPDATE_WISE | 1 | 4 | wf_source_wise |  |
| C Control / status | [m_get_wf_status](mappings/m_get_wf_status.md) | MDM_DQ_Process | V_WORKFLOW_STATUS | DUMMY_TARGET | 1 | 3 | wf_main, wf_main_independent, wf_main_pll, wf_main_pll_cleansing, wf_main_pll_customer_all, wf_main_pll_ldq_dq_mdm, wf_repl_surrounding, wf_source_customer |  |
| C Control / status | [m_write_status](mappings/m_write_status.md) | MDM_DQ_Process | DUMMY_SOURCE | WORKFLOW_RUNNING_STATUS | 6 | 3 | wf_core_banking, wf_cust_all_to_ldg, wf_data_cleansing, wf_ldg_pt_dq_mdm, wf_main, wf_main_pll, wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n, wf_ref_mdm_dq, wf_source_appik, wf_source_bsi_smart, wf_source_bsi_smart_old, wf_source_byond, wf_source_customer, wf_source_exa, wf_source_fcos, wf_source_hc_asscend, wf_source_jfast, wf_source_nos_cicil_emas, wf_source_nos_gadai, wf_source_nos_medina, wf_source_nos_migol, wf_source_nos_migol_top_up, wf_source_nos_prapen, wf_source_nos_sla_realtime, wf_source_wise |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_jenis_product](mappings/m_jenis_product.md) | Data_Reference | C_BO_JENIS_PRODUK | C_BO_JENIS_PRODUCT | 2 | 4 | wf_ref_mdm_dq | F-11 |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_business_type](mappings/m_ref_business_type.md) | Data_Reference | C_BO_BUSINESS_TYPE | C_BO_BUSINESS_TYPE_DQ | 25 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_contact_relation](mappings/m_ref_contact_relation.md) | Data_Reference | C_BO_CONTACT_RELATION | C_BO_CONTACT_RELATION_DQ | 16 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_country](mappings/m_ref_country.md) | Data_Reference | C_BO_COUNTRY | C_BO_COUNTRY_DQ | 28 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_customer_approve](mappings/m_ref_customer_approve.md) | Data_Reference | C_BO_CUSTOMER_APPROVE | C_BO_CUSTOMER_APPROVE_DQ | 16 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_district](mappings/m_ref_district.md) | Data_Reference | C_BO_DISTRICT | C_BO_DISTRICT_DQ | 27 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_economy_sector](mappings/m_ref_economy_sector.md) | Data_Reference | C_BO_ECONOMY_SECTOR | C_BO_ECONOMY_SECTOR_DQ | 28 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_education](mappings/m_ref_education.md) | Data_Reference | C_BO_EDUCATION | C_BO_EDUCATION_DQ | 29 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_employer_business](mappings/m_ref_employer_business.md) | Data_Reference | C_BO_EMPLOYER_BUSINESS | C_BO_EMPLOYER_BUSINESS_DQ | 16 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_gender](mappings/m_ref_gender.md) | Data_Reference | C_BO_GENDER | C_BO_GENDER_DQ | 30 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_guarantor_code](mappings/m_ref_guarantor_code.md) | Data_Reference | C_BO_GUARANTOR_CODE | C_BO_GUARANTOR_CODE_DQ | 24 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_jobtitle](mappings/m_ref_jobtitle.md) | Data_Reference | C_BO_JOBTITLE | C_BO_JOBTITLE_DQ | 23 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_lbus_type](mappings/m_ref_lbus_type.md) | Data_Reference | C_BO_LBUS_TYPE | C_BO_LBUS_TYPE_DQ | 24 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_legal_type](mappings/m_ref_legal_type.md) | Data_Reference | C_BO_LEGAL_TYPE | C_BO_LEGAL_TYPE_DQ | 28 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_management_board](mappings/m_ref_management_board.md) | Data_Reference | C_BO_MANAGEMENT_BOARD | C_BO_MANAGEMENT_BOARD_DQ | 16 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_marital_status](mappings/m_ref_marital_status.md) | Data_Reference | C_BO_MARITAL_STATUS | C_BO_MARITAL_STATUS_DQ | 32 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_position](mappings/m_ref_position.md) | Data_Reference | C_BO_POSITION | C_BO_POSITION_DQ | 26 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_province](mappings/m_ref_province.md) | Data_Reference | C_BO_PROVINCE | C_BO_PROVINCE_DQ | 24 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_range_of_fund](mappings/m_ref_range_of_fund.md) | Data_Reference | C_BO_RANGE_OF_FUND | C_BO_RANGE_OF_FUND_DQ | 21 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_religion](mappings/m_ref_religion.md) | Data_Reference | C_BO_RELIGION | C_BO_RELIGION_DQ | 29 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_risk_level](mappings/m_ref_risk_level.md) | Data_Reference | C_BO_RISK_LEVEL | C_BO_RISK_LEVEL_DQ | 16 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_sector](mappings/m_ref_sector.md) | Data_Reference | C_BO_SECTOR | C_BO_SECTOR_DQ | 25 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_sid_relation_bank](mappings/m_ref_sid_relation_bank.md) | Data_Reference | C_BO_SID_RELATION_BANK | C_BO_SID_RELATION_BANK_DQ | 16 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_source_of_fund](mappings/m_ref_source_of_fund.md) | Data_Reference | C_BO_SOURCE_OF_FUND | C_BO_SOURCE_OF_FUND_DQ | 20 | 2 | wf_ref_mdm_dq |  |
| L0 Reference copy (CMX_ORS -> *_DQ) | [m_ref_sub_district](mappings/m_ref_sub_district.md) | Data_Reference | C_BO_SUB_DISTRICT | C_BO_SUB_DISTRICT_DQ | 20 | 2 | wf_ref_mdm_dq |  |
| L1 Source extract (core-banking DWH clone) | [m_call_sp_sync_depo_financing](mappings/m_call_sp_sync_depo_financing.md) | S01_Core_Banking | DUMMY_SOURCE | DUMMY_TARGET | 1 | 2 | wf_core_banking |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_account_short](mappings/m_ds_account_short.md) | S01_Core_Banking | DS_ACCOUNT_SHORT | VW_DS_ACCOUNT_SHORT_CLONE | 6 | 2 | wf_p_clone_account_short |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_az_account_n](mappings/m_ds_az_account_n.md) | S01_Core_Banking | DS_AZ_ACCOUNT_N | DS_AZ_ACCOUNT_N_CLONE | 6 | 2 | wf_p_clone_az_account_n | F-11 |
| L1 Source extract (core-banking DWH clone) | [m_ds_cif_dup](mappings/m_ds_cif_dup.md) | S01_Core_Banking | DS_CIF_DUP_SINGLE | DS_CIF_DUP1 | 4 | 2 | wf_p_clone_cif_dup |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_cif_dup_exists](mappings/m_ds_cif_dup_exists.md) | S01_Core_Banking | P_GLOBAL_PARAM | DUMMY_TARGET | 1 | 3 | wf_core_banking, wf_p_clone_cif_dup |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_ben_owner](mappings/m_ds_customer_ben_owner.md) | S01_Core_Banking | CUSTOMER_BEN_OWNER | DS_CUSTOMER_BEN_OWNER_CLONE | 17 | 2 | wf_p_clone_customer_ben_owner |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_board](mappings/m_ds_customer_board.md) | S01_Core_Banking | CUSTOMER_BOARD | DS_CUSTOMER_BOARD_CLONE | 22 | 2 | wf_p_clone_customer_board |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_clone_maxdate](mappings/m_ds_customer_clone_maxdate.md) | S01_Core_Banking |  |  | 0 | 0 | **none** | F-28 |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_master_check_row](mappings/m_ds_customer_master_check_row.md) | S01_Core_Banking | DS_CUSTOMER_MASTER_EXISTS | DUMMY_TARGET | 1 | 3 | wf_customer |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_master_maxdate](mappings/m_ds_customer_master_maxdate.md) | S01_Core_Banking | T_MAX_UPDATE_CORE | TABLE_REFRESH_CONTROL | 5 | 6 | wf_customer |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_master_part](mappings/m_ds_customer_master_part.md) | S01_Core_Banking | DS_CUSTOMER_MASTER | DS_CUST_MSTR_CLONE_PARTITION | 68 | 3 | wf_p_clone_customer |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_master_part_except](mappings/m_ds_customer_master_part_except.md) | S01_Core_Banking | DS_CUSTOMER_MASTER | DS_CUST_MSTR_EXCEPT | 3 | 4 | **none** | F-11, F-28 |
| L1 Source extract (core-banking DWH clone) | [m_ds_customer_partner](mappings/m_ds_customer_partner.md) | S01_Core_Banking | CUSTOMER_PARTNER | DS_CUSTOMER_PARTNER_CLONE | 5 | 2 | wf_p_clone_customer_partner |  |
| L1 Source extract (core-banking DWH clone) | [m_ds_ld_loans_deposits_n](mappings/m_ds_ld_loans_deposits_n.md) | S01_Core_Banking | DS_LD_LOANS_DEPOSITS_N | DS_LD_LOANS_DEPOSITS_N_CLONE | 5 | 2 | wf_p_clone_ld_loans_deposits_n | F-20 |
| L1 Source extract (source -> REPL_*) | [CopyOf_m_int_appel_ikurma1](mappings/CopyOf_m_int_appel_ikurma1.md) | S11_APPiK | APP_STATUS_WEBSERVICE, LAS_T_APLIKASI | REPL_APPEL_CAIR | 102 | 11 | **none** | F-11, F-28 |
| L1 Source extract (source -> REPL_*) | [CopyOf_m_int_hc_asscend](mappings/CopyOf_m_int_hc_asscend.md) | S09_HC_Asscend | SCMCUSTPHC1 | REPL_HC_ASSCEND, TABLE_REFRESH_CONTROL | 107 | 9 | **none** | F-13, F-28 |
| L1 Source extract (source -> REPL_*) | [CopyOf_m_int_nos_classic_cilem](mappings/CopyOf_m_int_nos_classic_cilem.md) | S02_NOS_Cicil_Emas | OSUSR_R41_APLIKASICICILEMAS | REPL_NOS_CILEM | 102 | 5 | **none** | F-12, F-28 |
| L1 Source extract (source -> REPL_*) | [CopyOf_m_int_nos_migol](mappings/CopyOf_m_int_nos_migol.md) | S05_NOS_Migol | OSUSR_4DY_CUSTOMER1 | REPL_NOS_MIGOL | 102 | 3 | **none** | F-21, F-28 |
| L1 Source extract (source -> REPL_*) | [CopyOf_m_int_nos_prapen](mappings/CopyOf_m_int_nos_prapen.md) | S04_NOS_Prapen | OSUSR_0AD_NOS_APP_DATA_PEMBIAYAAN1 | REPL_NOS_PRAPEN, TABLE_REFRESH_CONTROL | 107 | 7 | **none** | F-11, F-23, F-28 |
| L1 Source extract (source -> REPL_*) | [m_int_appel_ikurma](mappings/m_int_appel_ikurma.md) | S11_APPiK | APP_STATUS_WEBSERVICE, LAS_T_APLIKASI | REPL_APPEL, TABLE_REFRESH_CONTROL | 112 | 19 | wf_source_appik | F-11 |
| L1 Source extract (source -> REPL_*) | [m_int_appel_ikurma_bak](mappings/m_int_appel_ikurma_bak.md) | S11_APPiK | LAS_T_APLIKASI | REPL_APPEL, TABLE_REFRESH_CONTROL | 112 | 13 | **none** | F-11, F-28 |
| L1 Source extract (source -> REPL_*) | [m_int_bsi_smart](mappings/m_int_bsi_smart.md) | S15_BSI_Smart | CUSTOMER_BSI_SMART | REPL_BSI_SMART, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_bsi_smart | F-11, F-23 |
| L1 Source extract (source -> REPL_*) | [m_int_bsi_smart_old](mappings/m_int_bsi_smart_old.md) | S15_BSI_Smart | customer | REPL_BSI_SMART, TABLE_REFRESH_CONTROL | 107 | 7 | **none** | F-03, F-11, F-12, F-28 |
| L1 Source extract (source -> REPL_*) | [m_int_byond](mappings/m_int_byond.md) | S12_Byond | OPEN_ACCOUNT_USER | REPL_BYOND, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_byond | F-11 |
| L1 Source extract (source -> REPL_*) | [m_int_core_banking_sp](mappings/m_int_core_banking_sp.md) | S01_Core_Banking | DUMMY_SOURCE | DUMMY_TARGET | 1 | 2 | wf_customer |  |
| L1 Source extract (source -> REPL_*) | [m_int_deposito](mappings/m_int_deposito.md) | S01_Core_Banking | DS_AZ_ACCOUNT_N_CLONE | REPL_DEPOSITO, TABLE_REFRESH_CONTROL | 9 | 7 | wf_core_banking |  |
| L1 Source extract (source -> REPL_*) | [m_int_exa](mappings/m_int_exa.md) | S14_EXA | REG_CIF_ACCOUNT | REPL_EXA, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_exa | F-12 |
| L1 Source extract (source -> REPL_*) | [m_int_fcos](mappings/m_int_fcos.md) | S10_HC_Fcos | CUST | REPL_HC_FCOS, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_fcos | F-21 |
| L1 Source extract (source -> REPL_*) | [m_int_hc_asscend](mappings/m_int_hc_asscend.md) | S09_HC_Asscend | SCMCUSTPHC1 | REPL_HC_ASSCEND, TABLE_REFRESH_CONTROL | 107 | 9 | wf_source_hc_asscend | F-11, F-23 |
| L1 Source extract (source -> REPL_*) | [m_int_jfast](mappings/m_int_jfast.md) | S16_J_Fast | APPL_CUST_IND | REPL_JFAST, TABLE_REFRESH_CONTROL | 112 | 13 | wf_source_jfast | F-23 |
| L1 Source extract (source -> REPL_*) | [m_int_loan](mappings/m_int_loan.md) | S01_Core_Banking | DS_LD_LOANS_DEPOSITS_N_CLONE | REPL_LOAN, TABLE_REFRESH_CONTROL | 11 | 7 | wf_core_banking |  |
| L1 Source extract (source -> REPL_*) | [m_int_nos_classic_cilem](mappings/m_int_nos_classic_cilem.md) | S02_NOS_Cicil_Emas | OSUSR_R41_APLIKASICICILEMAS | REPL_NOS_CILEM, TABLE_REFRESH_CONTROL | 112 | 13 | wf_source_nos_cicil_emas | F-12 |
| L1 Source extract (source -> REPL_*) | [m_int_nos_gadai](mappings/m_int_nos_gadai.md) | S03_NOS_Gadai | OSUSR_8D4_APLIKASIGADAI | REPL_NOS_GADAI, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_nos_gadai | F-11, F-21 |
| L1 Source extract (source -> REPL_*) | [m_int_nos_medina](mappings/m_int_nos_medina.md) | S08_NOS_Medina | OSUSR_L2P_APPLICA4 | REPL_NOS_MEDINA, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_nos_medina | F-11, F-12 |
| L1 Source extract (source -> REPL_*) | [m_int_nos_migol](mappings/m_int_nos_migol.md) | S05_NOS_Migol | OSUSR_4DY_CUSTOMER1 | REPL_NOS_MIGOL, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_nos_migol | F-21 |
| L1 Source extract (source -> REPL_*) | [m_int_nos_migol_top_up](mappings/m_int_nos_migol_top_up.md) | S06_NOS_Migol_Top_Up | OSUSR_STE_MGT_TR_CUSTOMER_PROFILE | REPL_NOS_MIGOL_TOPUP, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_nos_migol_top_up | F-21 |
| L1 Source extract (source -> REPL_*) | [m_int_nos_migol_top_up_rec](mappings/m_int_nos_migol_top_up_rec.md) | S06_NOS_Migol_Top_Up | OSUSR_STE_MGT_TR_CUSTOMER_PROFILE | REPL_NOS_MIGOL_TOPUP | 102 | 3 | wf_recover | F-21 |
| L1 Source extract (source -> REPL_*) | [m_int_nos_prapen](mappings/m_int_nos_prapen.md) | S04_NOS_Prapen | OSUSR_0AD_NOS_APP_DATA_PEMBIAYAAN1 | REPL_NOS_PRAPEN, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_nos_prapen | F-11, F-23 |
| L1 Source extract (source -> REPL_*) | [m_int_nos_sla_realtime](mappings/m_int_nos_sla_realtime.md) | S07_NOS_SLA_Realtime | OSUSR_1FE_CUSTOMER | REPL_NOS_SLA_REALTIME, TABLE_REFRESH_CONTROL | 107 | 7 | wf_source_nos_sla_realtime | F-21 |
| L1 Source extract (source -> REPL_*) | [m_int_supercif](mappings/m_int_supercif.md) | S01_Core_Banking | DS_CIF_DUP1 | REPL_SUPERCIF_SINGLE | 2 | 3 | wf_core_banking | F-11 |
| L1 Source extract (source -> REPL_*) | [m_int_tabungan](mappings/m_int_tabungan.md) | S01_Core_Banking | VW_DS_ACCOUNT_SHORT_CLONE | REPL_TAB_ACCOUNT, TABLE_REFRESH_CONTROL | 8 | 7 | wf_core_banking |  |
| L1 Source extract (source -> REPL_*) | [m_int_wise](mappings/m_int_wise.md) | S13_Wise | V_REPL_WISE_CLONE | REPL_WISE | 102 | 11 | wf_recover, wf_source_wise | F-11, F-12 |
| L1 Source extract (source -> REPL_*) | [m_wise_clone](mappings/m_wise_clone.md) | S13_Wise | TBL_APLIKASI | REPL_WISE_CLONE, TABLE_REFRESH_CONTROL | 17 | 7 | wf_source_wise | F-19 |
| L1 Source extract (source -> REPL_*) | [m_wise_clone_rec](mappings/m_wise_clone_rec.md) | MDM_DQ_Process | TBL_APLIKASI | REPL_WISE_CLONE | 12 | 3 | wf_recover | F-19 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_appik](mappings/m_repl_hist_appik.md) | S11_APPiK | REPL_APPEL | HIST_APPEL | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_bsi_smart](mappings/m_repl_hist_bsi_smart.md) | S15_BSI_Smart | REPL_BSI_SMART | HIST_BSI_SMART | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_byond](mappings/m_repl_hist_byond.md) | S12_Byond | REPL_BYOND | HIST_BYOND | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_core_banking](mappings/m_repl_hist_core_banking.md) | S01_Core_Banking | DUMMY_SOURCE | DUMMY_TARGET | 1 | 2 | wf_customer |  |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_deposito](mappings/m_repl_hist_deposito.md) | S01_Core_Banking | REPL_DEPOSITO | HIST_DEPOSITO | 2 | 3 | wf_core_banking | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_exa](mappings/m_repl_hist_exa.md) | S14_EXA | REPL_EXA | HIST_EXA | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_hc_asscend](mappings/m_repl_hist_hc_asscend.md) | S09_HC_Asscend | REPL_HC_ASSCEND | HIST_HC_ASSCEND | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_hc_fcos](mappings/m_repl_hist_hc_fcos.md) | S10_HC_Fcos | REPL_HC_FCOS | HIST_HC_FCOS | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_jfast](mappings/m_repl_hist_jfast.md) | S16_J_Fast | REPL_JFAST | HIST_JFAST | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_loan](mappings/m_repl_hist_loan.md) | S01_Core_Banking | REPL_LOAN | HIST_LOAN | 4 | 3 | wf_core_banking | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_nos_classic_cilem](mappings/m_repl_hist_nos_classic_cilem.md) | S02_NOS_Cicil_Emas | REPL_NOS_CILEM | HIST_NOS_CILEM | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_nos_gadai](mappings/m_repl_hist_nos_gadai.md) | S03_NOS_Gadai | REPL_NOS_GADAI | HIST_NOS_GADAI | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_nos_medina](mappings/m_repl_hist_nos_medina.md) | S08_NOS_Medina | REPL_NOS_MEDINA | HIST_NOS_MEDINA | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_nos_migol](mappings/m_repl_hist_nos_migol.md) | S05_NOS_Migol | REPL_NOS_MIGOL | HIST_NOS_MIGOL | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_nos_migol_top_up](mappings/m_repl_hist_nos_migol_top_up.md) | S06_NOS_Migol_Top_Up | REPL_NOS_MIGOL_TOPUP | HIST_NOS_MIGOL_TOPUP | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_nos_prapen](mappings/m_repl_hist_nos_prapen.md) | S04_NOS_Prapen | REPL_NOS_PRAPEN | HIST_NOS_PRAPEN | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_sla_realtime](mappings/m_repl_hist_sla_realtime.md) | S07_NOS_SLA_Realtime | REPL_NOS_SLA_REALTIME | HIST_NOS_SLA_REALTIME | 102 | 4 | wf_hist_surrounding | F-14 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_tabungan](mappings/m_repl_hist_tabungan.md) | S01_Core_Banking | REPL_TAB_ACCOUNT | HIST_TAB_ACCOUNT | 5 | 3 | **none** | F-14, F-28 |
| L2 History (REPL_* -> HIST_*) | [m_repl_hist_wise](mappings/m_repl_hist_wise.md) | S13_Wise | REPL_WISE | HIST_WISE | 102 | 4 | wf_hist_surrounding | F-14 |
| L3 Cleansing (REPL_* -> STG_*) | [m_APPEL](mappings/m_APPEL.md) | IDQ_Cleansing | REPL_APPEL | STG_APPEL | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_BSI_SMART](mappings/m_BSI_SMART.md) | IDQ_Cleansing | REPL_BSI_SMART | STG_BSI_SMART | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_BYOND](mappings/m_BYOND.md) | IDQ_Cleansing | REPL_BYOND | STG_BYOND | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_CORE_BANKING](mappings/m_CORE_BANKING.md) | IDQ_Cleansing | REPL_CORE_BANKING | STG_CORE_BANKING | 107 | 28 | wf_data_cleansing, wf_recover | F-19, F-23 |
| L3 Cleansing (REPL_* -> STG_*) | [m_DEPOSITO](mappings/m_DEPOSITO.md) | IDQ_Cleansing | REPL_DEPOSITO | STG_DEPOSITO | 18 | 11 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_EXA](mappings/m_EXA.md) | IDQ_Cleansing | REPL_EXA | STG_EXA | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_HC_ASSCEND](mappings/m_HC_ASSCEND.md) | IDQ_Cleansing | REPL_HC_ASSCEND | STG_HC_ASSCEND | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_HC_FCOS](mappings/m_HC_FCOS.md) | IDQ_Cleansing | REPL_HC_FCOS | STG_HC_FCOS | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_JFAST](mappings/m_JFAST.md) | IDQ_Cleansing | REPL_JFAST | STG_JFAST | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_LOAN](mappings/m_LOAN.md) | IDQ_Cleansing | REPL_LOAN | STG_LOAN | 19 | 11 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_NOS_CLASSIC_CILEM](mappings/m_NOS_CLASSIC_CILEM.md) | IDQ_Cleansing | REPL_NOS_CILEM | STG_NOS_CLASSIC_CILEM | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_NOS_CLASSIC_GADAI](mappings/m_NOS_CLASSIC_GADAI.md) | IDQ_Cleansing | REPL_NOS_GADAI | STG_NOS_CLASSIC_GADAI | 103 | 27 | wf_data_cleansing | F-03 |
| L3 Cleansing (REPL_* -> STG_*) | [m_NOS_CLASSIC_MIGOL](mappings/m_NOS_CLASSIC_MIGOL.md) | IDQ_Cleansing | REPL_NOS_MIGOL | STG_NOS_CLASSIC_MIGOL | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_NOS_CLASSIC_MIGOL_TOPUP](mappings/m_NOS_CLASSIC_MIGOL_TOPUP.md) | IDQ_Cleansing | REPL_NOS_MIGOL_TOPUP | STG_NOS_CLASSIC_MIGOL_TOPUP | 103 | 27 | wf_data_cleansing, wf_recover |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_NOS_CLASSIC_PRAPEN](mappings/m_NOS_CLASSIC_PRAPEN.md) | IDQ_Cleansing | REPL_NOS_PRAPEN | STG_NOS_CLASSIC_PRAPEN | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_NOS_CLASSIC_REALTIME](mappings/m_NOS_CLASSIC_REALTIME.md) | IDQ_Cleansing | REPL_NOS_SLA_REALTIME | STG_NOS_CLASSIC_REALTIME | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_NOS_MEDINA](mappings/m_NOS_MEDINA.md) | IDQ_Cleansing | REPL_NOS_MEDINA | STG_NOS_MEDINA | 103 | 27 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_SUPERCIF](mappings/m_SUPERCIF.md) | IDQ_Cleansing | REPL_SUPERCIF | STG_SUPERCIF | 17 | 12 | wf_data_cleansing, wf_recover_supercif | F-11 |
| L3 Cleansing (REPL_* -> STG_*) | [m_TAB_ACCOUNT](mappings/m_TAB_ACCOUNT.md) | IDQ_Cleansing | REPL_TAB_ACCOUNT | STG_TAB_ACCOUNT | 18 | 11 | wf_data_cleansing |  |
| L3 Cleansing (REPL_* -> STG_*) | [m_WISE](mappings/m_WISE.md) | IDQ_Cleansing | REPL_WISE | STG_WISE | 103 | 27 | wf_data_cleansing, wf_recover |  |
| L4 Consolidation (STG_* -> CUSTOMER_ALL) | [m_cust_all](mappings/m_cust_all.md) | MDM_Landing | STG_APPEL, STG_BSI_SMART, STG_BYOND, STG_CORE_BANKING, STG_DEPOSITO, STG_EXA, ST | CUSTOMER_ALL | 114 | 43 | wf_cust_all_to_ldg | F-02, F-06, F-07, F-09, F-11, F-13, F-19 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_appik](mappings/m_cust_all_to_ldg_appik.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_APPIK_STG, C_LDG_CONTACT_APPIK_STG, C_LDG_CUSTOMER_APPIK_STG, C | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_bsi_smart](mappings/m_cust_all_to_ldg_bsi_smart.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_B_SMART_STG, C_LDG_CONTACT_B_SMART_STG, C_LDG_CUSTOMER_B_SMART_ | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_byond](mappings/m_cust_all_to_ldg_byond.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_BYOND_STG, C_LDG_CONTACT_BYOND_STG, C_LDG_CUSTOMER_BYOND_STG, C | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_core_banking](mappings/m_cust_all_to_ldg_core_banking.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_CORE_STG, C_LDG_CONTACT_CORE_STG, C_LDG_CUSTOMER_CORE_STG, C_LD | 144 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_deposito](mappings/m_cust_all_to_ldg_deposito.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_CUSTOMER_DPST_STG, C_LDG_SUPERCIF_DPST_STG | 65 | 4 | wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_exa](mappings/m_cust_all_to_ldg_exa.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_EXA_STG, C_LDG_CONTACT_EXA_STG, C_LDG_CUSTOMER_EXA_STG, C_LDG_P | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_hc](mappings/m_cust_all_to_ldg_hc.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_HC_STG, C_LDG_CONTACT_HC_STG, C_LDG_CUSTOMER_HC_STG, C_LDG_PASA | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_jfast](mappings/m_cust_all_to_ldg_jfast.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_JFAST_STG, C_LDG_CONTACT_JFAST_STG, C_LDG_CUSTOMER_JFAST_STG, C | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_nos](mappings/m_cust_all_to_ldg_nos.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_NOS_STG, C_LDG_CONTACT_NOS_STG, C_LDG_CUSTOMER_NOS_STG, C_LDG_P | 141 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_nos_medina](mappings/m_cust_all_to_ldg_nos_medina.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_NOSM_STG, C_LDG_CONTACT_NOSM_STG, C_LDG_CUSTOMER_NOSM_STG, C_LD | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_nos_rec](mappings/m_cust_all_to_ldg_nos_rec.md) | MDM_DQ_Process | CUSTOMER_ALL | C_LDG_BENEFICIAL_NOS_STG, C_LDG_CONTACT_NOS_STG, C_LDG_CUSTOMER_NOS_STG, C_LDG_P | 141 | 9 | wf_recover | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_pmbyn](mappings/m_cust_all_to_ldg_pmbyn.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_CUSTOMER_PMBYN_STG, C_LDG_SUPERCIF_PMBYN_STG | 65 | 4 | wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_supercif](mappings/m_cust_all_to_ldg_supercif.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_CUSTOMER_SCIF_STG2, C_LDG_SUPERCIF_SCIF_STG | 67 | 4 | wf_cust_all_to_ldg, wf_recover_supercif | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_tabungan](mappings/m_cust_all_to_ldg_tabungan.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_CUSTOMER_TABGIRO_STG, C_LDG_SUPERCIF_TABGIRO_STG | 65 | 4 | wf_cust_all_to_ldg | F-09, F-11, F-21 |
| L5 Landing stage (CUSTOMER_ALL -> C_LDG_*_STG) | [m_cust_all_to_ldg_wise](mappings/m_cust_all_to_ldg_wise.md) | MDM_Landing | CUSTOMER_ALL | C_LDG_BENEFICIAL_WISE_STG, C_LDG_CONTACT_WISE_STG, C_LDG_CUSTOMER_WISE_STG, C_LD | 140 | 9 | CopyOf_wf_cust_all_to_ldg, wf_cust_all_to_ldg, wf_recover | F-09, F-11, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_appik](mappings/m_ldg_beneficial_appik.md) | MDM_Landing/Appik | C_LDG_BENEFICIAL_APPIK_STG | C_LDG_BENEFICIAL_APPIK | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_b_smart](mappings/m_ldg_beneficial_b_smart.md) | MDM_Landing/B_Smart | C_LDG_BENEFICIAL_B_SMART_STG | C_LDG_BENEFICIAL_B_SMART | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_byond](mappings/m_ldg_beneficial_byond.md) | MDM_Landing/Byond | C_LDG_BENEFICIAL_BYOND_STG | C_LDG_BENEFICIAL_BYOND | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_core](mappings/m_ldg_beneficial_core.md) | MDM_Landing/Core | C_LDG_BENEFICIAL_CORE_STG | C_LDG_BENEFICIAL_CORE | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_dpst](mappings/m_ldg_beneficial_dpst.md) | MDM_Landing/Deposito | C_LDG_BENEFICIAL_DPST_STG | C_LDG_BENEFICIAL_DPST | 23 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_exa](mappings/m_ldg_beneficial_exa.md) | MDM_Landing/Exa | C_LDG_BENEFICIAL_EXA_STG | C_LDG_BENEFICIAL_EXA | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_hc](mappings/m_ldg_beneficial_hc.md) | MDM_Landing/HC | C_LDG_BENEFICIAL_HC_STG | C_LDG_BENEFICIAL_HC | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_jfast](mappings/m_ldg_beneficial_jfast.md) | MDM_Landing/JFast | C_LDG_BENEFICIAL_JFAST_STG | C_LDG_BENEFICIAL_JFAST | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_nos](mappings/m_ldg_beneficial_nos.md) | MDM_Landing/Nos | C_LDG_BENEFICIAL_NOS_STG | C_LDG_BENEFICIAL_NOS | 22 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_nosm](mappings/m_ldg_beneficial_nosm.md) | MDM_Landing/NosMedina | C_LDG_BENEFICIAL_NOSM_STG | C_LDG_BENEFICIAL_NOSM | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_pembiayaan](mappings/m_ldg_beneficial_pembiayaan.md) | MDM_Landing/Pembiayaan | C_LDG_BENEFICIAL_PMBYN_STG | C_LDG_BENEFICIAL_PMBYN | 23 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_scif](mappings/m_ldg_beneficial_scif.md) | MDM_Landing/Supercif | C_LDG_BENEFICIAL_SCIF_STG | C_LDG_BENEFICIAL_SCIF | 23 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_tabungan](mappings/m_ldg_beneficial_tabungan.md) | MDM_Landing/Tabungan | C_LDG_BENEFICIAL_TABGIRO_STG | C_LDG_BENEFICIAL_TABGIRO | 23 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_beneficial_wise](mappings/m_ldg_beneficial_wise.md) | MDM_Landing/Wise | C_LDG_BENEFICIAL_WISE_STG | C_LDG_BENEFICIAL_WISE | 23 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_appik](mappings/m_ldg_contact_appik.md) | MDM_Landing/Appik | C_LDG_CONTACT_APPIK_STG | C_LDG_CONTACT_APPIK | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_b_smart](mappings/m_ldg_contact_b_smart.md) | MDM_Landing/B_Smart | C_LDG_CONTACT_B_SMART_STG | C_LDG_CONTACT_B_SMART | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_byond](mappings/m_ldg_contact_byond.md) | MDM_Landing/Byond | C_LDG_CONTACT_BYOND_STG | C_LDG_CONTACT_BYOND | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_core](mappings/m_ldg_contact_core.md) | MDM_Landing/Core | C_LDG_CONTACT_CORE_STG | C_LDG_CONTACT_CORE | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_dpst](mappings/m_ldg_contact_dpst.md) | MDM_Landing/Deposito | C_LDG_CONTACT_DPST_STG | C_LDG_CONTACT_DPST | 9 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_exa](mappings/m_ldg_contact_exa.md) | MDM_Landing/Exa | C_LDG_CONTACT_EXA_STG | C_LDG_CONTACT_EXA | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_hc](mappings/m_ldg_contact_hc.md) | MDM_Landing/HC | C_LDG_CONTACT_HC_STG | C_LDG_CONTACT_HC | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_jfast](mappings/m_ldg_contact_jfast.md) | MDM_Landing/JFast | C_LDG_CONTACT_JFAST_STG | C_LDG_CONTACT_JFAST | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_nos](mappings/m_ldg_contact_nos.md) | MDM_Landing/Nos | C_LDG_CONTACT_NOS_STG | C_LDG_CONTACT_NOS | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_nosm](mappings/m_ldg_contact_nosm.md) | MDM_Landing/NosMedina | C_LDG_CONTACT_NOSM_STG | C_LDG_CONTACT_NOSM | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_pembiayaan](mappings/m_ldg_contact_pembiayaan.md) | MDM_Landing/Pembiayaan | C_LDG_CONTACT_PMBYN_STG | C_LDG_CONTACT_PMBYN | 9 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_scif](mappings/m_ldg_contact_scif.md) | MDM_Landing/Supercif | C_LDG_CONTACT_SCIF_STG | C_LDG_CONTACT_SCIF | 9 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_tabungan](mappings/m_ldg_contact_tabungan.md) | MDM_Landing/Tabungan | C_LDG_CONTACT_TABGIRO_STG | C_LDG_CONTACT_TABGIRO | 9 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_contact_wise](mappings/m_ldg_contact_wise.md) | MDM_Landing/Wise | C_LDG_CONTACT_WISE_STG | C_LDG_CONTACT_WISE | 9 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_appik](mappings/m_ldg_customer_appik.md) | MDM_Landing/Appik | C_LDG_CUSTOMER_APPIK_STG | C_LDG_CUSTOMER_APPIK | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-02, F-11, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_b_smart](mappings/m_ldg_customer_b_smart.md) | MDM_Landing/B_Smart | C_LDG_CUSTOMER_B_SMART_STG | C_LDG_CUSTOMER_B_SMART | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_byond](mappings/m_ldg_customer_byond.md) | MDM_Landing/Byond | C_LDG_CUSTOMER_BYOND_STG | C_LDG_CUSTOMER_BYOND | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_core](mappings/m_ldg_customer_core.md) | MDM_Landing/Core | C_LDG_CUSTOMER_CORE_STG | C_LDG_CUSTOMER_CORE | 63 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_dpst](mappings/m_ldg_customer_dpst.md) | MDM_Landing/Deposito | C_LDG_CUSTOMER_DPST_STG | C_LDG_CUSTOMER_DPST | 61 | 2 | wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_exa](mappings/m_ldg_customer_exa.md) | MDM_Landing/Exa | C_LDG_CUSTOMER_EXA_STG | C_LDG_CUSTOMER_EXA | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_hc](mappings/m_ldg_customer_hc.md) | MDM_Landing/HC | C_LDG_CUSTOMER_HC_STG | C_LDG_CUSTOMER_HC | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_jfast](mappings/m_ldg_customer_jfast.md) | MDM_Landing/JFast | C_LDG_CUSTOMER_JFAST_STG | C_LDG_CUSTOMER_JFAST | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_nos](mappings/m_ldg_customer_nos.md) | MDM_Landing/Nos | C_LDG_CUSTOMER_NOS_STG | C_LDG_CUSTOMER_NOS | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_nosm](mappings/m_ldg_customer_nosm.md) | MDM_Landing/NosMedina | C_LDG_CUSTOMER_NOSM_STG | C_LDG_CUSTOMER_NOSM | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_pembiayaan](mappings/m_ldg_customer_pembiayaan.md) | MDM_Landing/Pembiayaan | C_LDG_CUSTOMER_PMBYN_STG | C_LDG_CUSTOMER_PMBYN | 70 | 2 | wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_scif](mappings/m_ldg_customer_scif.md) | MDM_Landing/Supercif | C_LDG_CUSTOMER_SCIF_STG2 | C_LDG_CUSTOMER_SCIF1 | 70 | 2 | wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_tabungan](mappings/m_ldg_customer_tabungan.md) | MDM_Landing/Tabungan | C_LDG_CUSTOMER_TABGIRO_STG | C_LDG_CUSTOMER_TABGIRO | 61 | 2 | wf_ldg_pt_dq_mdm | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_customer_wise](mappings/m_ldg_customer_wise.md) | MDM_Landing/Wise | C_LDG_CUSTOMER_WISE_STG | C_LDG_CUSTOMER_WISE | 61 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-02, F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_appik](mappings/m_ldg_pasangan_appik.md) | MDM_Landing/Appik | C_LDG_PASANGAN_APPIK_STG | C_LDG_PASANGAN_APPIK | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_b_smart](mappings/m_ldg_pasangan_b_smart.md) | MDM_Landing/B_Smart | C_LDG_PASANGAN_B_SMART_STG | C_LDG_PASANGAN_B_SMART | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_byond](mappings/m_ldg_pasangan_byond.md) | MDM_Landing/Byond | C_LDG_PASANGAN_BYOND_STG | C_LDG_PASANGAN_BYOND | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_core](mappings/m_ldg_pasangan_core.md) | MDM_Landing/Core | C_LDG_PASANGAN_CORE_STG | C_LDG_PASANGAN_CORE | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_dpst](mappings/m_ldg_pasangan_dpst.md) | MDM_Landing/Deposito | C_LDG_PASANGAN_DPST_STG | C_LDG_PASANGAN_DPST | 10 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_exa](mappings/m_ldg_pasangan_exa.md) | MDM_Landing/Exa | C_LDG_PASANGAN_EXA_STG | C_LDG_PASANGAN_EXA | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_hc](mappings/m_ldg_pasangan_hc.md) | MDM_Landing/HC | C_LDG_PASANGAN_HC_STG | C_LDG_PASANGAN_HC | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_jfast](mappings/m_ldg_pasangan_jfast.md) | MDM_Landing/JFast | C_LDG_PASANGAN_JFAST_STG | C_LDG_PASANGAN_JFAST | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_nos](mappings/m_ldg_pasangan_nos.md) | MDM_Landing/Nos | C_LDG_PASANGAN_NOS_STG | C_LDG_PASANGAN_NOS | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_nosm](mappings/m_ldg_pasangan_nosm.md) | MDM_Landing/NosMedina | C_LDG_PASANGAN_NOSM_STG | C_LDG_PASANGAN_NOSM | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_pembiayaan](mappings/m_ldg_pasangan_pembiayaan.md) | MDM_Landing/Pembiayaan | C_LDG_PASANGAN_PMBYN_STG | C_LDG_PASANGAN_PMBYN | 10 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_scif](mappings/m_ldg_pasangan_scif.md) | MDM_Landing/Supercif | C_LDG_PASANGAN_SCIF_STG | C_LDG_PASANGAN_SCIF | 10 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_tabunga](mappings/m_ldg_pasangan_tabunga.md) | MDM_Landing/Tabungan | C_LDG_PASANGAN_TABGIRO_STG | C_LDG_PASANGAN_TABGIRO | 10 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pasangan_wise](mappings/m_ldg_pasangan_wise.md) | MDM_Landing/Wise | C_LDG_PASANGAN_WISE_STG | C_LDG_PASANGAN_WISE | 10 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_appik](mappings/m_ldg_pengurus_appik.md) | MDM_Landing/Appik | C_LDG_PENGURUS_APPIK_STG | C_LDG_PENGURUS_APPIK | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_b_smart](mappings/m_ldg_pengurus_b_smart.md) | MDM_Landing/B_Smart | C_LDG_PENGURUS_B_SMART_STG | C_LDG_PENGURUS_B_SMART | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_byond](mappings/m_ldg_pengurus_byond.md) | MDM_Landing/Byond | C_LDG_PENGURUS_BYOND_STG | C_LDG_PENGURUS_BYOND | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_core](mappings/m_ldg_pengurus_core.md) | MDM_Landing/Core | C_LDG_PENGURUS_CORE_STG | C_LDG_PENGURUS_CORE | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_dpst](mappings/m_ldg_pengurus_dpst.md) | MDM_Landing/Deposito | C_LDG_PENGURUS_DPST_STG | C_LDG_PENGURUS_DPST | 24 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_exa](mappings/m_ldg_pengurus_exa.md) | MDM_Landing/Exa | C_LDG_PENGURUS_EXA_STG | C_LDG_PENGURUS_EXA | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_hc](mappings/m_ldg_pengurus_hc.md) | MDM_Landing/HC | C_LDG_PENGURUS_HC_STG | C_LDG_PENGURUS_HC | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_jfast](mappings/m_ldg_pengurus_jfast.md) | MDM_Landing/JFast | C_LDG_PENGURUS_JFAST_STG | C_LDG_PENGURUS_JFAST | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_nos](mappings/m_ldg_pengurus_nos.md) | MDM_Landing/Nos | C_LDG_PENGURUS_NOS_STG | C_LDG_PENGURUS_NOS | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_nosm](mappings/m_ldg_pengurus_nosm.md) | MDM_Landing/NosMedina | C_LDG_PENGURUS_NOSM_STG | C_LDG_PENGURUS_NOSM | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_pembiayaan](mappings/m_ldg_pengurus_pembiayaan.md) | MDM_Landing/Pembiayaan | C_LDG_PENGURUS_PMBYN_STG | C_LDG_PENGURUS_PMBYN | 24 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_scif](mappings/m_ldg_pengurus_scif.md) | MDM_Landing/Supercif | C_LDG_PENGURUS_SCIF_STG | C_LDG_PENGURUS_SCIF | 24 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_tabungan](mappings/m_ldg_pengurus_tabungan.md) | MDM_Landing/Tabungan | C_LDG_PENGURUS_TABGIRO_STG | C_LDG_PENGURUS_TABGIRO | 24 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_pengurus_wise](mappings/m_ldg_pengurus_wise.md) | MDM_Landing/Wise | C_LDG_PENGURUS_WISE_STG | C_LDG_PENGURUS_WISE | 24 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_appik](mappings/m_ldg_perusahaan_appik.md) | MDM_Landing/Appik | C_LDG_PERUSAHAAN_APPIK_STG | C_LDG_PERUSAHAAN_APPIK | 16 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_b_smart](mappings/m_ldg_perusahaan_b_smart.md) | MDM_Landing/B_Smart | C_LDG_PERUSAHAAN_B_SMART_STG | C_LDG_PERUSAHAAN_B_SMART | 16 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_byond](mappings/m_ldg_perusahaan_byond.md) | MDM_Landing/Byond | C_LDG_PERUSAHAAN_BYOND_STG | C_LDG_PERUSAHAAN_BYOND | 16 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_core](mappings/m_ldg_perusahaan_core.md) | MDM_Landing/Core | C_LDG_PERUSAHAAN_CORE_STG | C_LDG_PERUSAHAAN_CORE | 18 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_dpst](mappings/m_ldg_perusahaan_dpst.md) | MDM_Landing/Deposito | C_LDG_PERUSAHAAN_DPST_STG | C_LDG_PERUSAHAAN_DPST | 16 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_exa](mappings/m_ldg_perusahaan_exa.md) | MDM_Landing/Exa | C_LDG_PERUSAHAAN_EXA_STG | C_LDG_PERUSAHAAN_EXA | 16 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_hc](mappings/m_ldg_perusahaan_hc.md) | MDM_Landing/HC | C_LDG_PERUSAHAAN_HC_STG | C_LDG_PERUSAHAAN_HC | 15 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_jfast](mappings/m_ldg_perusahaan_jfast.md) | MDM_Landing/JFast | C_LDG_PERUSAHAAN_JFAST_STG | C_LDG_PERUSAHAAN_JFAST | 16 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_nos](mappings/m_ldg_perusahaan_nos.md) | MDM_Landing/Nos | C_LDG_PERUSAHAAN_NOS_STG | C_LDG_PERUSAHAAN_NOS | 15 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_nosm](mappings/m_ldg_perusahaan_nosm.md) | MDM_Landing/NosMedina | C_LDG_PERUSAHAAN_NOSM_STG | C_LDG_PERUSAHAAN_NOSM | 16 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_pembiayaan](mappings/m_ldg_perusahaan_pembiayaan.md) | MDM_Landing/Pembiayaan | C_LDG_PERUSAHAAN_PMBYN_STG | C_LDG_PERUSAHAAN_PMBYN | 16 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_scif](mappings/m_ldg_perusahaan_scif.md) | MDM_Landing/Supercif | C_LDG_PERUSAHAAN_SCIF_STG | C_LDG_PERUSAHAAN_SCIF | 16 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_tabungan](mappings/m_ldg_perusahaan_tabungan.md) | MDM_Landing/Tabungan | C_LDG_PERUSAHAAN_TABGIRO_STG | C_LDG_PERUSAHAAN_TABGIRO | 16 | 2 | **none** | F-21, F-27 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_perusahaan_wise](mappings/m_ldg_perusahaan_wise.md) | MDM_Landing/Wise | C_LDG_PERUSAHAAN_WISE_STG | C_LDG_PERUSAHAAN_WISE | 16 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec | F-21 |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_appik](mappings/m_ldg_supercif_appik.md) | MDM_Landing/Appik | C_LDG_SUPERCIF_APPIK_STG | C_LDG_SUPERCIF_APPIK | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_b_smart](mappings/m_ldg_supercif_b_smart.md) | MDM_Landing/B_Smart | C_LDG_SUPERCIF_B_SMART_STG | C_LDG_SUPERCIF_B_SMART | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_byond](mappings/m_ldg_supercif_byond.md) | MDM_Landing/Byond | C_LDG_SUPERCIF_BYOND_STG | C_LDG_SUPERCIF_BYOND | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_core](mappings/m_ldg_supercif_core.md) | MDM_Landing/Core | C_LDG_SUPERCIF_CORE_STG | C_LDG_SUPERCIF_CORE | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_dpst](mappings/m_ldg_supercif_dpst.md) | MDM_Landing/Deposito | C_LDG_SUPERCIF_DPST_STG | C_LDG_SUPERCIF_DPST | 6 | 2 | wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_exa](mappings/m_ldg_supercif_exa.md) | MDM_Landing/Exa | C_LDG_SUPERCIF_EXA_STG | C_LDG_SUPERCIF_EXA | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_hc](mappings/m_ldg_supercif_hc.md) | MDM_Landing/HC | C_LDG_SUPERCIF_HC_STG | C_LDG_SUPERCIF_HC | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_jfast](mappings/m_ldg_supercif_jfast.md) | MDM_Landing/JFast | C_LDG_SUPERCIF_JFAST_STG | C_LDG_SUPERCIF_JFAST | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_nos](mappings/m_ldg_supercif_nos.md) | MDM_Landing/Nos | C_LDG_SUPERCIF_NOS_STG | C_LDG_SUPERCIF_NOS | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_nosm](mappings/m_ldg_supercif_nosm.md) | MDM_Landing/NosMedina | C_LDG_SUPERCIF_NOSM_STG | C_LDG_SUPERCIF_NOSM | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_pembiayaan](mappings/m_ldg_supercif_pembiayaan.md) | MDM_Landing/Pembiayaan | C_LDG_SUPERCIF_PMBYN_STG | C_LDG_SUPERCIF_PMBYN | 6 | 2 | wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_scif](mappings/m_ldg_supercif_scif.md) | MDM_Landing/Supercif | C_LDG_SUPERCIF_SCIF_STG | C_LDG_SUPERCIF_SCIF | 6 | 2 | wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_tabungan](mappings/m_ldg_supercif_tabungan.md) | MDM_Landing/Tabungan | C_LDG_SUPERCIF_TABGIRO_STG | C_LDG_SUPERCIF_TABGIRO | 6 | 2 | wf_ldg_pt_dq_mdm |  |
| L6 MDM landing (C_LDG_*_STG -> C_LDG_* @CMX_ORS) | [m_ldg_supercif_wise](mappings/m_ldg_supercif_wise.md) | MDM_Landing/Wise | C_LDG_SUPERCIF_WISE_STG | C_LDG_SUPERCIF_WISE | 6 | 2 | CopyOf_wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm, wf_ldg_pt_dq_mdm_rec |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_appel](mappings/m_prf_appel.md) | Profilings | HIST_APPEL | PRF_APPEL | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_bsi_smart](mappings/m_prf_bsi_smart.md) | Profilings | HIST_BSI_SMART | PRF_BSI_SMART | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_byond](mappings/m_prf_byond.md) | Profilings | HIST_BYOND | PRF_BYOND | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_core_banking](mappings/m_prf_core_banking.md) | Profilings | HIST_CORE_BANKING | PRF_CORE_BANKING | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_exa](mappings/m_prf_exa.md) | Profilings | HIST_EXA | PRF_EXA | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_hc_asscend](mappings/m_prf_hc_asscend.md) | Profilings | HIST_HC_ASSCEND | PRF_HC_ASSCEND | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_hc_fcos](mappings/m_prf_hc_fcos.md) | Profilings | HIST_HC_FCOS | PRF_HC_FCOS | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_jfast](mappings/m_prf_jfast.md) | Profilings | HIST_JFAST | PRF_JFAST | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_nos_classic_cilem](mappings/m_prf_nos_classic_cilem.md) | Profilings | HIST_NOS_CILEM | PRF_NOS_CLASSIC_CILEM | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_nos_classic_gadai](mappings/m_prf_nos_classic_gadai.md) | Profilings | HIST_NOS_GADAI | PRF_NOS_CLASSIC_GADAI | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_nos_classic_migol](mappings/m_prf_nos_classic_migol.md) | Profilings | HIST_NOS_MIGOL | PRF_NOS_CLASSIC_MIGOL | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_nos_classic_migol_topup](mappings/m_prf_nos_classic_migol_topup.md) | Profilings | HIST_NOS_MIGOL_TOPUP | PRF_NOS_CLASSIC_MIGOL_TOPUP | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_nos_classic_prapen](mappings/m_prf_nos_classic_prapen.md) | Profilings | HIST_NOS_PRAPEN | PRF_NOS_CLASSIC_PRAPEN | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_nos_classic_realtime](mappings/m_prf_nos_classic_realtime.md) | Profilings | HIST_NOS_SLA_REALTIME | PRF_NOS_CLASSIC_REALTIME | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_nos_medina](mappings/m_prf_nos_medina.md) | Profilings | HIST_NOS_MEDINA | PRF_NOS_MEDINA | 163 | 3 | wf_profiling |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_view_customer_360](mappings/m_prf_view_customer_360.md) | Profilings | VIEW_CUSTOMER360 | PRF_CUSTOMER361 | 163 | 3 | wf_main, wf_main_independent, wf_main_pll, wf_main_pll_cleansing, wf_main_pll_customer_all, wf_main_pll_ldq_dq_mdm, wf_main_pll_run_job_mdm |  |
| P Profiling (HIST_* -> PRF_*) | [m_prf_view_customer_360_bak](mappings/m_prf_view_customer_360_bak.md) | Profilings | VIEW_CUSTOMER360 | PRF_CUSTOMER360 | 156 | 103 | **none** | F-10, F-28 |
| P Profiling (HIST_* -> PRF_*) | [m_prf_wise](mappings/m_prf_wise.md) | Profilings | HIST_WISE | PRF_WISE | 163 | 3 | wf_profiling |  |
| X Other | [CopyOf_m_cust_all](mappings/CopyOf_m_cust_all.md) | MDM_Landing | STG_APPEL, STG_BSI_SMART, STG_BYOND, STG_CORE_BANKING, STG_DEPOSITO, STG_EXA, ST | CUSTOMER_ALL, CUSTOMER_ALL_BKP_LAGI | 225 | 44 | **none** | F-07, F-09, F-11, F-13, F-19, F-28 |
| X Other | [CopyOf_m_update_table_refresh_control](mappings/CopyOf_m_update_table_refresh_control.md) | MDM_DQ_Process | DUMMY_SOURCE | DUMMY_TARGET_CMX_ORS | 1 | 2 | **none** | F-28 |
| X Other | [Mapping](mappings/Mapping.md) | MDM_DQ_Process | CUSTOMER_ALL_BKP_LAGI, HIST_APPEL, HIST_CORE_BANKING, HIST_EXA, HIST_JFAST | CUSTOMER_ALL_BAK | 115 | 12 | **none** | F-23, F-28 |
| X Other | [Mapping](mappings/Mapping.md) | MDM_Landing | BELUM_CAIR_APPEL | BELUM_CAIR_APPEL_CMX | 2 | 4 | **none** | F-23, F-28 |
| X Other | [Mapping](mappings/Mapping.md) | S01_Core_Banking | CORE_JABATAN_PENGURUS, DS_CUST_MSTR_CLONE_PARTITION, HIST_CORE_BANKING | HIST_CORE_BANKING_2 | 5 | 9 | **none** | F-23, F-28 |
| X Other | [Mapping](mappings/Mapping.md) | S09_HC_Asscend | SCMCUSTPHC1 | REPL_HC_ASSCEND | 1 | 2 | **none** | F-23, F-28 |
| X Other | [Mapping](mappings/Mapping.md) | S10_HC_Fcos |  |  | 0 | 0 | **none** | F-23, F-28 |
| X Other | [Mapping](mappings/Mapping.md) | S11_APPiK | DUMMY_TARGET, REPL_APPEL | REPL_APPEL_CAIR | 102 | 3 | **none** | F-23, F-28 |
| X Other | [Mapping1](mappings/Mapping1.md) | MDM_DQ_Process | REPL_CORE_BANKING1 | REPL_CORE_BANKING_BU | 107 | 2 | CopyOf_wf_cust_all_to_ldg | F-19 |
| X Other | [Mapping1](mappings/Mapping1.md) | MDM_Landing |  |  | 0 | 0 | CopyOf_wf_cust_all_to_ldg | F-19 |
| X Other | [Mapping1](mappings/Mapping1.md) | S01_Core_Banking | DUMMY_SOURCE | DUMMY_TARGET | 1 | 2 | CopyOf_wf_cust_all_to_ldg | F-19 |
| X Other | [Mapping2](mappings/Mapping2.md) | MDM_Landing |  |  | 0 | 0 | **none** | F-28 |
| X Other | [m_call_sp_archive_customer_hist_delete](mappings/m_call_sp_archive_customer_hist_delete.md) | MDM_Landing | DUMMY_SOURCE | DUMMY_TARGET_CMX_ORS | 1 | 2 | **none** | F-28 |
| X Other | [m_cek_status_dwh_repl](mappings/m_cek_status_dwh_repl.md) | MDM_DQ_Process | WF_STATUS | DUMMY_TARGET | 1 | 3 | wf_main_pll |  |
| X Other | [m_cek_wise_belum_cair](mappings/m_cek_wise_belum_cair.md) | S13_Wise | HIST_WISE | WISE_BELUM_CAIR | 102 | 2 | **none** | F-28 |
| X Other | [m_clone_status](mappings/m_clone_status.md) | MDM_DQ_Process | CLONE_DWH_STATUS | DUMMY_TARGET | 1 | 3 | wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n |  |
| X Other | [m_count_dwh_clone](mappings/m_count_dwh_clone.md) | S01_Core_Banking | CLONE_DWH_STATUS | DUMMY_TARGET | 1 | 3 | **none** | F-28 |
| X Other | [m_cust_all_bkp](mappings/m_cust_all_bkp.md) | MDM_Landing | CUSTOMER_ALL, HIST_CORE_BANKING_2 | CUSTOMER_ALL_LAGI | 115 | 14 | **none** | F-28 |
| X Other | [m_cust_all_bkp_lagi](mappings/m_cust_all_bkp_lagi.md) | MDM_Landing | CUSTOMER_ALL_BU | CUSTOMER_ALL_BKP_LAGI | 115 | 2 | **none** | F-28 |
| X Other | [m_cust_all_nvl](mappings/m_cust_all_nvl.md) | MDM_Landing | CUSTOMER_ALL_BKP1 | CUSTOMER_ALL | 114 | 17 | **none** | F-09, F-28 |
| X Other | [m_cust_all_nvl_ASSCEND](mappings/m_cust_all_nvl_ASSCEND.md) | MDM_Landing | CUSTOMER_ALL_BKP | CUSTOMER_ALL | 114 | 8 | **none** | F-09, F-28 |
| X Other | [m_cust_all_nvl_FCOS](mappings/m_cust_all_nvl_FCOS.md) | MDM_Landing | CUSTOMER_ALL_BKP | CUSTOMER_ALL | 114 | 8 | **none** | F-09, F-28 |
| X Other | [m_cust_all_nvl_asscend_lagi](mappings/m_cust_all_nvl_asscend_lagi.md) | MDM_Landing | CUSTOMER_ALL_BKP1 | CUSTOMER_ALL | 114 | 16 | **none** | F-09, F-28 |
| X Other | [m_cust_all_nvl_fcos_lagi](mappings/m_cust_all_nvl_fcos_lagi.md) | MDM_Landing | CUSTOMER_ALL_BKP1 | CUSTOMER_ALL | 114 | 16 | **none** | F-09, F-28 |
| X Other | [m_cust_all_rec](mappings/m_cust_all_rec.md) | MDM_DQ_Process | STG_CORE_BANKING, STG_NOS_CLASSIC_MIGOL_TOPUP, STG_WISE | CUSTOMER_ALL | 114 | 9 | wf_recover | F-07, F-09, F-13, F-19 |
| X Other | [m_cust_all_superif](mappings/m_cust_all_superif.md) | MDM_DQ_Process | STG_SUPERCIF | CUSTOMER_ALL | 114 | 5 | wf_recover_supercif | F-07, F-09, F-11, F-19 |
| X Other | [m_customer_bsi_smart](mappings/m_customer_bsi_smart.md) | S15_BSI_Smart | customer | CUSTOMER_BSI_SMART | 49 | 2 | wf_source_bsi_smart |  |
| X Other | [m_customer_status](mappings/m_customer_status.md) | MDM_DQ_Process | WORKFLOW_RUNNING_STATUS_CORE | DUMMY_TARGET | 1 | 3 | wf_source_customer |  |
| X Other | [m_get_wf_clone_status](mappings/m_get_wf_clone_status.md) | S01_Core_Banking | V_WORKFLOW_STATUS | DUMMY_TARGET | 1 | 3 | wf_source_customer |  |
| X Other | [m_insert_into_table_wf_status](mappings/m_insert_into_table_wf_status.md) | MDM_DQ_Process | DUMMY_SOURCE | DUMMY_TARGET | 1 | 2 | **none** | F-28 |
| X Other | [m_insert_wf_status](mappings/m_insert_wf_status.md) | MDM_DQ_Process | V_WORKFLOW_STATUS | WF_STATUS | 3 | 3 | wf_source_customer |  |
| X Other | [m_job_log_status](mappings/m_job_log_status.md) | MDM_DQ_Process | JOB_LOG | DUMMY_TARGET | 1 | 3 | wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n |  |
| X Other | [m_kab_prov_exa](mappings/m_kab_prov_exa.md) | MDM_DQ_Process |  |  | 0 | 0 | **none** | F-28 |
| X Other | [m_rec_core_banking](mappings/m_rec_core_banking.md) | MDM_DQ_Process | REPL_CORE_BANKING1 | REPL_CORE_BANKING_2 | 107 | 2 | **none** | F-19, F-28 |
| X Other | [m_rec_wise](mappings/m_rec_wise.md) | MDM_DQ_Process | REPL_CORE_BANKING1 | REPL_CORE_BANKING | 107 | 2 | **none** | F-19, F-28 |
| X Other | [m_recover_lagi](mappings/m_recover_lagi.md) | MDM_Landing | CUSTOMER_ALL | CUSTOMER_ALL_BKP_LAGI | 115 | 4 | **none** | F-28 |
| X Other | [m_region_city](mappings/m_region_city.md) | S15_BSI_Smart | region_city | REGION_CITY_BSI_SMART | 7 | 2 | wf_source_bsi_smart |  |
| X Other | [m_region_province](mappings/m_region_province.md) | S15_BSI_Smart | region_province | REGION_PROVINCE_BSI_SMART | 5 | 2 | wf_source_bsi_smart |  |
| X Other | [m_update_status_clone](mappings/m_update_status_clone.md) | MDM_DQ_Process | DUMMY_SOURCE | DUMMY_TARGET | 1 | 2 | wf_p_clone_account_short, wf_p_clone_az_account_n, wf_p_clone_cif_dup, wf_p_clone_customer, wf_p_clone_customer_ben_owner, wf_p_clone_customer_board, wf_p_clone_customer_partner, wf_p_clone_ld_loans_deposits_n |  |
| X Other | [m_update_table_refresh_control](mappings/m_update_table_refresh_control.md) | MDM_DQ_Process | DUMMY_SOURCE | DUMMY_TARGET | 1 | 2 | **none** | F-28 |
| X Other | [m_wise_belum_cair](mappings/m_wise_belum_cair.md) | S13_Wise | WISE_BELUM_CAIR | WISE_BELUM_CAIR_CMX | 102 | 2 | **none** | F-28 |

---
_MDM_BSI-DOC-03 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
