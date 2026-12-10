# 02 Connections and tables

> Connections and table definitions found in the export.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-02 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

Connection **credentials, host names and driver settings are not part of the export** - only names and types. Resolve them in the target domain.


| Connection | Id | Type | Source uses | Target uses | Sample tables |
|---|---|---|---|---|---|
| BSI_SMART | stringIdentity:BSI_SMART | com.informatica.adapter.infajdbc.InfaJDBCConnectInfo | 4 | 0 | customer, region_city, region_province |
| CMX_ORS | stringIdentity:CMX_ORS | ORACLE | 27 | 102 | BELUM_CAIR_APPEL_CMX, C_BO_BUSINESS_TYPE, C_BO_CONTACT_RELATION, C_BO_COUNTRY, C_BO_CUSTOMER_APPROVE |
| iKurma_Appel | stringIdentity:iKurma_Appel | SQLSERVER | 6 | 0 | LAS_T_APLIKASI |
| Ref_Connection | stringIdentity:Ref_Connection | ORACLE | 0 | 0 |  |
| ikurma_Amanah | stringIdentity:ikurma_Amanah | SQLSERVER | 4 | 0 | APP_STATUS_WEBSERVICE |
| JFAST | stringIdentity:JFAST | ORACLE | 2 | 0 | APPL_CUST_IND |
| DWH | stringIdentity:DWH | ORACLE | 11 | 0 | CUSTOMER_BEN_OWNER, CUSTOMER_BOARD, CUSTOMER_PARTNER, DS_ACCOUNT_SHORT, DS_AZ_ACCOUNT_N |
| NOS_MEDINA | stringIdentity:NOS_MEDINA | ORACLE | 1 | 0 | OSUSR_L2P_APPLICA4 |
| HASANAH_CARD_FCOS | stringIdentity:HASANAH_CARD_FCOS | SQLSERVER | 1 | 0 | CUST |
| HASANAH_CARD_ASCEND | stringIdentity:HASANAH_CARD_ASCEND | com.informatica.adapter.infajdbc.InfaJDBCConnectInfo | 3 | 0 | SCMCUSTPHC1 |
| Stg_Connection | stringIdentity:Stg_Connection | ORACLE | 264 | 273 | BELUM_CAIR_APPEL, CLONE_DWH_STATUS, CORE_JABATAN_PENGURUS, CUSTOMER_ALL, CUSTOMER_ALL_BAK |
| EXA | stringIdentity:EXA | ORACLE | 1 | 0 | REG_CIF_ACCOUNT |
| BYOND | stringIdentity:BYOND | ORACLE | 1 | 0 | OPEN_ACCOUNT_USER |
| NOS_CLASSIC | stringIdentity:NOS_CLASSIC | SQLSERVER | 12 | 0 | OSUSR_0AD_NOS_APP_DATA_PEMBIAYAAN1, OSUSR_1FE_CUSTOMER, OSUSR_4DY_CUSTOMER1, OSUSR_8D4_APLIKASIGADAI, OSUSR_R41_APLIKASICICILEMAS |
| WISE_GRIYA | stringIdentity:WISE_GRIYA | com.informatica.adapter.infajdbc.InfaJDBCConnectInfo | 2 | 0 | TBL_APLIKASI |

## Table definitions by connection

| Connection | Tables |
|---|---|
| Stg_Connection | 366 |
| CMX_ORS | 179 |
| iKurma_Appel | 16 |
| DWH | 13 |
| NOS_CLASSIC | 11 |
| EXA | 8 |
| WISE_GRIYA | 8 |
| HASANAH_CARD_FCOS | 4 |
| BSI_SMART | 4 |
| JFAST | 4 |
| NOS_MEDINA | 2 |
| HASANAH_CARD_ASCEND | 2 |
| BYOND | 2 |
|  | 1 |
| ikurma_Amanah | 1 |

## Table list

| Table | Connection | Cols | PK | Used by mappings |
|---|---|---|---|---|
| FCOS_ALAMAT_PERUSAHAAN |  | 2 |  | 0 |
| customer | BSI_SMART | 49 | yes | 2 |
| customer1 | BSI_SMART | 49 | yes | 0 |
| region_city | BSI_SMART | 7 | yes | 1 |
| region_province | BSI_SMART | 5 | yes | 1 |
| BUSINESS_PARAMETER | BYOND | 16 | yes | 0 |
| OPEN_ACCOUNT_USER | BYOND | 99 | yes | 1 |
| BELUM_CAIR_APPEL_CMX | CMX_ORS | 2 |  | 1 |
| BELUM_CAIR_CILEM_CMX | CMX_ORS | 2 |  | 0 |
| C_BO_ACCOUNT_OFFICER | CMX_ORS | 31 | yes | 0 |
| C_BO_BENEFICIAL_OWNER | CMX_ORS | 35 | yes | 0 |
| C_BO_BRANCH | CMX_ORS | 27 | yes | 0 |
| C_BO_BUSINESS_TYPE | CMX_ORS | 25 | yes | 1 |
| C_BO_BUSINESS_TYPE | CMX_ORS | 25 | yes | 0 |
| C_BO_CONTACT | CMX_ORS | 21 | yes | 0 |
| C_BO_CONTACT_RELATION | CMX_ORS | 16 | yes | 1 |
| C_BO_CONTACT_RELATION | CMX_ORS | 16 | yes | 0 |
| C_BO_COUNTRY | CMX_ORS | 28 | yes | 1 |
| C_BO_COUNTRY | CMX_ORS | 28 | yes | 0 |
| C_BO_CUSTOMER | CMX_ORS | 75 | yes | 0 |
| C_BO_CUSTOMER_APPROVE | CMX_ORS | 16 | yes | 1 |
| C_BO_CUSTOMER_RATING | CMX_ORS | 16 | yes | 0 |
| C_BO_CUSTOMER_SEGMENT | CMX_ORS | 23 | yes | 0 |
| C_BO_CUSTOMER_TITLE1 | CMX_ORS | 16 | yes | 0 |
| C_BO_CUSTOMER_TITLE2 | CMX_ORS | 16 | yes | 0 |
| C_BO_CUSTOMER_TYPE | CMX_ORS | 21 | yes | 0 |
| C_BO_DATA_PERUSAHAAN | CMX_ORS | 30 | yes | 0 |
| C_BO_DISTRICT | CMX_ORS | 27 | yes | 1 |
| C_BO_DISTRICT | CMX_ORS | 27 | yes | 0 |
| C_BO_ECONOMY_SECTOR | CMX_ORS | 28 | yes | 1 |
| C_BO_EDUCATION | CMX_ORS | 29 | yes | 1 |
| C_BO_EDUCATION | CMX_ORS | 29 | yes | 0 |
| C_BO_EMPLOYER_BUSINESS | CMX_ORS | 16 | yes | 1 |
| C_BO_EMPLOYMENT_STATUS | CMX_ORS | 31 | yes | 0 |
| C_BO_FINANCIAL_PURPOSE | CMX_ORS | 26 | yes | 0 |
| C_BO_GENDER | CMX_ORS | 30 | yes | 1 |
| C_BO_GENDER | CMX_ORS | 30 | yes | 0 |
| C_BO_GUARANTOR_CODE | CMX_ORS | 24 | yes | 1 |
| C_BO_JENIS_PRODUCT_DQ | CMX_ORS | 16 |  | 0 |
| C_BO_JENIS_PRODUK | CMX_ORS | 16 | yes | 1 |
| C_BO_JOBTITLE | CMX_ORS | 23 | yes | 1 |
| C_BO_JOBTITLE | CMX_ORS | 23 | yes | 0 |
| C_BO_LANGUAGE | CMX_ORS | 16 | yes | 0 |
| C_BO_LBUS_TYPE | CMX_ORS | 24 | yes | 1 |
| C_BO_LBUS_TYPE | CMX_ORS | 24 | yes | 0 |
| C_BO_LEGAL_TYPE | CMX_ORS | 28 | yes | 1 |
| C_BO_LEGAL_TYPE | CMX_ORS | 28 | yes | 0 |
| C_BO_MANAGEMENT_BOARD | CMX_ORS | 16 | yes | 1 |
| C_BO_MANAGEMENT_BOARD1 | CMX_ORS | 16 | yes | 0 |
| C_BO_MARITAL_STATUS | CMX_ORS | 32 | yes | 1 |
| C_BO_MARITAL_STATUS | CMX_ORS | 32 | yes | 0 |
| C_BO_MONTHLY_TRANSACTION | CMX_ORS | 16 | yes | 0 |
| C_BO_PASANGAN | CMX_ORS | 22 | yes | 0 |
| C_BO_PENGURUS | CMX_ORS | 36 | yes | 0 |
| C_BO_PORTFOLIO | CMX_ORS | 16 | yes | 0 |
| C_BO_POSITION | CMX_ORS | 26 | yes | 1 |
| C_BO_POSITION | CMX_ORS | 26 | yes | 0 |
| C_BO_PROVINCE | CMX_ORS | 24 | yes | 1 |
| C_BO_PROVINCE | CMX_ORS | 24 | yes | 0 |
| C_BO_RANGE_OF_FUND | CMX_ORS | 21 | yes | 1 |
| C_BO_RANGE_OF_FUND | CMX_ORS | 21 | yes | 0 |
| C_BO_RELATION_CODE | CMX_ORS | 16 | yes | 0 |
| C_BO_RELATION_CORPORATE | CMX_ORS | 16 | yes | 0 |
| C_BO_RELIGION | CMX_ORS | 29 | yes | 1 |
| C_BO_RISK_LEVEL | CMX_ORS | 16 | yes | 1 |
| C_BO_SANDI_TRANSAKSI | CMX_ORS | 16 | yes | 0 |
| C_BO_SECTOR | CMX_ORS | 25 | yes | 1 |
| C_BO_SEGMEN | CMX_ORS | 18 | yes | 0 |
| C_BO_SID_RELATION_BANK | CMX_ORS | 16 | yes | 1 |
| C_BO_SKNBI_CITY | CMX_ORS | 17 | yes | 0 |
| C_BO_SOURCE_OF_FUND | CMX_ORS | 20 | yes | 1 |
| C_BO_SOURCE_OF_FUND | CMX_ORS | 20 | yes | 0 |
| C_BO_SUB_DISTRICT | CMX_ORS | 20 | yes | 1 |
| C_BO_SUB_PRODUCT | CMX_ORS | 18 | yes | 0 |
| C_BO_TAGGING_COMPANY | CMX_ORS | 19 | yes | 0 |
| C_BO_ZIP_CODE | CMX_ORS | 21 | yes | 0 |
| C_LDG_BENEFICIAL_APPIK | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_BYOND | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_B_SMART | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_CORE | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_DPST | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_EXA | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_HC | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_JFAST | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_NOS | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_NOSM | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_PMBYN | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_SCIF | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_TABGIRO | CMX_ORS | 23 |  | 1 |
| C_LDG_BENEFICIAL_WISE | CMX_ORS | 23 |  | 1 |
| C_LDG_CONTACT_APPIK | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_BYOND | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_B_SMART | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_CORE | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_DPST | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_EXA | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_HC | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_JFAST | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_NOS | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_NOSM | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_PMBYN | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_SCIF | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_TABGIRO | CMX_ORS | 9 |  | 1 |
| C_LDG_CONTACT_WISE | CMX_ORS | 9 |  | 1 |
| C_LDG_CUSTOMER_APPIK | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_BYOND | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_B_SMART | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_CORE | CMX_ORS | 65 |  | 1 |
| C_LDG_CUSTOMER_DPST | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_EXA | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_HC | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_JFAST | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_NOS | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_NOSM | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_PMBYN | CMX_ORS | 72 |  | 1 |
| C_LDG_CUSTOMER_SCIF | CMX_ORS | 71 |  | 0 |
| C_LDG_CUSTOMER_SCIF1 | CMX_ORS | 73 |  | 1 |
| C_LDG_CUSTOMER_TABGIRO | CMX_ORS | 63 |  | 1 |
| C_LDG_CUSTOMER_WISE | CMX_ORS | 63 |  | 1 |
| C_LDG_PASANGAN_APPIK | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_BYOND | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_B_SMART | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_CORE | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_DPST | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_EXA | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_HC | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_JFAST | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_NOS | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_NOSM | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_PMBYN | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_SCIF | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_TABGIRO | CMX_ORS | 10 |  | 1 |
| C_LDG_PASANGAN_WISE | CMX_ORS | 10 |  | 1 |
| C_LDG_PENGURUS_APPIK | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_BYOND | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_B_SMART | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_CORE | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_DPST | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_EXA | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_HC | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_JFAST | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_NOS | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_NOSM | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_PMBYN | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_SCIF | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_TABGIRO | CMX_ORS | 24 |  | 1 |
| C_LDG_PENGURUS_WISE | CMX_ORS | 24 |  | 1 |
| C_LDG_PERUSAHAAN_APPIK | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_BYOND | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_B_SMART | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_CORE | CMX_ORS | 18 |  | 1 |
| C_LDG_PERUSAHAAN_DPST | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_EXA | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_HC | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_JFAST | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_NOS | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_NOSM | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_PMBYN | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_SCIF | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_TABGIRO | CMX_ORS | 16 |  | 1 |
| C_LDG_PERUSAHAAN_WISE | CMX_ORS | 16 |  | 1 |
| C_LDG_SUPERCIF_APPIK | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_BYOND | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_B_SMART | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_CORE | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_DPST | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_EXA | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_HC | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_JFAST | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_NOS | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_NOSM | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_PMBYN | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_SCIF | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_TABGIRO | CMX_ORS | 6 |  | 1 |
| C_LDG_SUPERCIF_WISE | CMX_ORS | 6 |  | 1 |
| C_REPOS_COLUMN | CMX_ORS | 41 | yes | 0 |
| CopyOf_C_BO_JOBTITLE | CMX_ORS | 23 | yes | 0 |
| CopyOf_C_BO_JOBTITLE1 | CMX_ORS | 23 | yes | 0 |
| DUMMY_TARGET_CMX_ORS | CMX_ORS | 1 |  | 2 |
| TEMP_AA1 | CMX_ORS | 3 |  | 0 |
| TEMP_BB1 | CMX_ORS | 5 |  | 0 |
| VIEW_CUSTOMER360 | CMX_ORS | 125 |  | 2 |
| VIEW_CUSTOMER360 | CMX_ORS | 125 |  | 0 |
| VIEW_CUSTOMER361 | CMX_ORS | 125 |  | 0 |
| WISE_BELUM_CAIR_CMX | CMX_ORS | 102 |  | 1 |
| tes | CMX_ORS | 3 |  | 0 |
| CUSTOMER_BEN_OWNER | DWH | 18 |  | 1 |
| CUSTOMER_BOARD | DWH | 41 |  | 1 |
| CUSTOMER_LATEST | DWH | 54 |  | 0 |
| CUSTOMER_PARTNER | DWH | 6 |  | 1 |
| DS_ACCOUNT_SHORT | DWH | 63 |  | 1 |
| DS_AZ_ACCOUNT_N | DWH | 46 |  | 1 |
| DS_CIF_DUP_SINGLE | DWH | 4 |  | 1 |
| DS_CUSTOMER_MASTER | DWH | 133 |  | 2 |
| DS_CUSTOMER_MASTER_EXISTS | DWH | 1 |  | 1 |
| DS_CUSTOMER_MASTER_MAXDATE | DWH | 1 |  | 0 |
| DS_LD_LOANS_DEPOSITS_N | DWH | 136 |  | 1 |
| FBNK_CUSTOMER | DWH | 4 |  | 0 |
| JOB_LOG | DWH | 7 |  | 1 |
| MASTER_T24_BUSINESS_TYPE | EXA | 3 |  | 0 |
| MASTER_T24_DISTIRCTCODE | EXA | 3 |  | 0 |
| MASTER_T24_EMPLOYERSBUSS | EXA | 2 |  | 0 |
| MASTER_T24_GENDER | EXA | 2 |  | 0 |
| MASTER_T24_PROVINCE | EXA | 2 |  | 0 |
| REG_CIF_ACCOUNT | EXA | 117 |  | 0 |
| REG_CIF_ACCOUNT | EXA | 117 |  | 1 |
| REG_CIF_ACCOUNT1 | EXA | 116 |  | 0 |
| SCMCARDPHC1 | HASANAH_CARD_ASCEND | 86 |  | 0 |
| SCMCUSTPHC1 | HASANAH_CARD_ASCEND | 106 |  | 3 |
| APP | HASANAH_CARD_FCOS | 158 | yes | 0 |
| CUST | HASANAH_CARD_FCOS | 102 | yes | 1 |
| CUST_SPOUSE | HASANAH_CARD_FCOS | 5 | yes | 0 |
| RFBIDANGUSAHA | HASANAH_CARD_FCOS | 4 | yes | 0 |
| APPL_COY_SECT | JFAST | 13 | yes | 0 |
| APPL_COY_SHAREHOLDERS | JFAST | 22 | yes | 0 |
| APPL_CUST_COY | JFAST | 38 | yes | 0 |
| APPL_CUST_IND | JFAST | 93 | yes | 2 |
| OSUSR_0AD_NOS_APP_DATA_PEMBIAYAAN1 | NOS_CLASSIC | 24 | yes | 2 |
| OSUSR_0AD_NOS_APP_PENCAIRAN1 | NOS_CLASSIC | 17 | yes | 0 |
| OSUSR_1FE_CUSTOMER | NOS_CLASSIC | 51 | yes | 1 |
| OSUSR_4DY_APP_NOS1 | NOS_CLASSIC | 139 | yes | 0 |
| OSUSR_4DY_CUSTOMER1 | NOS_CLASSIC | 56 | yes | 2 |
| OSUSR_8D4_APLIKASIGADAI | NOS_CLASSIC | 106 | yes | 1 |
| OSUSR_8D4_APLIKASIGADAI1 | NOS_CLASSIC | 106 | yes | 0 |
| OSUSR_AKI_PARAMETER_DETAIL | NOS_CLASSIC | 11 | yes | 0 |
| OSUSR_H2G_CILEM_TR_APPLICATION | NOS_CLASSIC | 38 | yes | 0 |
| OSUSR_R41_APLIKASICICILEMAS | NOS_CLASSIC | 145 | yes | 4 |
| OSUSR_STE_MGT_TR_CUSTOMER_PROFILE | NOS_CLASSIC | 31 | yes | 2 |
| OSUSR_DMR_CUSTOME2 | NOS_MEDINA | 32 | yes | 0 |
| OSUSR_L2P_APPLICA4 | NOS_MEDINA | 64 | yes | 1 |
| ALL_SCHEDULER_JOB_RUN_DETAILS | Stg_Connection | 23 |  | 0 |
| BELUM_CAIR_APPEL | Stg_Connection | 1 |  | 2 |
| BELUM_CAIR_CILEM | Stg_Connection | 1 |  | 0 |
| BELUM_CAIR_GADAI | Stg_Connection | 1 |  | 0 |
| BELUM_CAIR_MEDINA | Stg_Connection | 1 |  | 0 |
| BELUM_CAIR_MIGOL | Stg_Connection | 1 |  | 0 |
| BELUM_CAIR_MIGOL_TOPUP | Stg_Connection | 1 |  | 0 |
| BELUM_CAIR_PRAPEN | Stg_Connection | 1 |  | 0 |
| CLONE_DWH_STATUS | Stg_Connection | 3 |  | 2 |
| COPY_CLS_BOOKING_OFFICE | Stg_Connection | 5 |  | 0 |
| COPY_EFAS_T_BIDANG_USAHA_SME | Stg_Connection | 15 |  | 0 |
| COPY_EFAS_T_LKN_SME | Stg_Connection | 113 |  | 0 |
| COPY_EFAS_T_PEMEGANG_SAHAM | Stg_Connection | 15 |  | 0 |
| COPY_LAS_M_BIDANG_USAHA | Stg_Connection | 9 |  | 0 |
| COPY_LAS_M_GOL_DEBITUR_LBU | Stg_Connection | 3 |  | 0 |
| COPY_LAS_M_JABATAN | Stg_Connection | 7 |  | 0 |
| COPY_LAS_M_PEKERJAAN | Stg_Connection | 9 |  | 0 |
| COPY_LAS_M_STATUS_GELAR_LAS | Stg_Connection | 4 |  | 0 |
| COPY_LAS_T_APLIKASI | Stg_Connection | 20 |  | 0 |
| COPY_LAS_T_CIF | Stg_Connection | 5 |  | 0 |
| COPY_LAS_T_CIF_BADAN_USAHA | Stg_Connection | 63 |  | 0 |
| COPY_LAS_T_CIF_PERORANGAN | Stg_Connection | 98 |  | 0 |
| COPY_LAS_T_CIF_SDN_PERORANGAN | Stg_Connection | 91 |  | 0 |
| COPY_LAS_T_KREDIT | Stg_Connection | 111 |  | 0 |
| COPY_LAS_T_USER | Stg_Connection | 25 |  | 0 |
| CORE_JABATAN_PENGURUS | Stg_Connection | 2 |  | 1 |
| CUSTOMER_ALL | Stg_Connection | 115 |  | 26 |
| CUSTOMER_ALL_BAK | Stg_Connection | 115 |  | 1 |
| CUSTOMER_ALL_BKP | Stg_Connection | 115 |  | 0 |
| CUSTOMER_ALL_BKP_LAGI | Stg_Connection | 115 |  | 4 |
| CUSTOMER_ALL_BU | Stg_Connection | 115 |  | 4 |
| CUSTOMER_ALL_LAGI | Stg_Connection | 115 |  | 1 |
| CUSTOMER_ALL_LAGI1 | Stg_Connection | 115 |  | 0 |
| CUSTOMER_BSI_SMART | Stg_Connection | 49 |  | 2 |
| C_BO_BUSINESS_TYPE_DQ | Stg_Connection | 25 |  | 1 |
| C_BO_CONTACT_RELATION_DQ | Stg_Connection | 16 |  | 1 |
| C_BO_COUNTRY_DQ | Stg_Connection | 28 |  | 1 |
| C_BO_CUSTOMER_APPROVE_DQ | Stg_Connection | 16 |  | 1 |
| C_BO_DISTRICT_DQ | Stg_Connection | 27 |  | 1 |
| C_BO_ECONOMY_SECTOR_DQ | Stg_Connection | 28 |  | 1 |
| C_BO_EDUCATION_DQ | Stg_Connection | 29 |  | 1 |
| C_BO_EMPLOYER_BUSINESS_DQ | Stg_Connection | 16 |  | 1 |
| C_BO_GENDER_DQ | Stg_Connection | 30 |  | 1 |
| C_BO_GUARANTOR_CODE_DQ | Stg_Connection | 24 |  | 1 |
| C_BO_JENIS_PRODUCT | Stg_Connection | 2 |  | 1 |
| C_BO_JOBTITLE_DQ | Stg_Connection | 23 |  | 1 |
| C_BO_LBUS_TYPE_DQ | Stg_Connection | 24 |  | 1 |
| C_BO_LEGAL_TYPE_DQ | Stg_Connection | 28 |  | 1 |
| C_BO_MANAGEMENT_BOARD_DQ | Stg_Connection | 16 |  | 1 |
| C_BO_MARITAL_STATUS_DQ | Stg_Connection | 32 |  | 1 |
| C_BO_POSITION_DQ | Stg_Connection | 26 |  | 1 |
| C_BO_PROVINCE_DQ | Stg_Connection | 24 |  | 1 |
| C_BO_RANGE_OF_FUND_DQ | Stg_Connection | 21 |  | 1 |
| C_BO_RELIGION_DQ | Stg_Connection | 29 |  | 1 |
| C_BO_RISK_LEVEL_DQ | Stg_Connection | 16 |  | 1 |
| C_BO_SECTOR_DQ | Stg_Connection | 25 |  | 1 |
| C_BO_SID_RELATION_BANK_DQ | Stg_Connection | 16 |  | 1 |
| C_BO_SOURCE_OF_FUND_DQ | Stg_Connection | 20 |  | 1 |
| C_BO_SUB_DISTRICT_DQ | Stg_Connection | 20 |  | 1 |
| C_LDG_BENEFICIAL_APPIK_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_BYOND_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_B_SMART_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_CORE_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_DPST_STG | Stg_Connection | 23 |  | 1 |
| C_LDG_BENEFICIAL_EXA_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_HC_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_JFAST_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_NOSM_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_BENEFICIAL_NOS_STG | Stg_Connection | 23 |  | 3 |
| C_LDG_BENEFICIAL_PMBYN_STG | Stg_Connection | 23 |  | 1 |
| C_LDG_BENEFICIAL_SCIF_STG | Stg_Connection | 23 |  | 1 |
| C_LDG_BENEFICIAL_TABGIRO_STG | Stg_Connection | 23 |  | 1 |
| C_LDG_BENEFICIAL_WISE_STG | Stg_Connection | 23 |  | 2 |
| C_LDG_CONTACT_APPIK_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_BYOND_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_B_SMART_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_CORE_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_DPST_STG | Stg_Connection | 9 |  | 1 |
| C_LDG_CONTACT_EXA_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_HC_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_JFAST_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_NOSM_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CONTACT_NOS_STG | Stg_Connection | 9 |  | 3 |
| C_LDG_CONTACT_PMBYN_STG | Stg_Connection | 9 |  | 1 |
| C_LDG_CONTACT_SCIF_STG | Stg_Connection | 9 |  | 1 |
| C_LDG_CONTACT_TABGIRO_STG | Stg_Connection | 9 |  | 1 |
| C_LDG_CONTACT_WISE_STG | Stg_Connection | 9 |  | 2 |
| C_LDG_CUSTOMER_APPIK_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_BYOND_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_B_SMART_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_CORE_STG | Stg_Connection | 65 |  | 2 |
| C_LDG_CUSTOMER_DPST_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_EXA_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_HC_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_JFAST_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_NOSM_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_NOS_STG | Stg_Connection | 61 |  | 3 |
| C_LDG_CUSTOMER_PMBYN_STG | Stg_Connection | 70 |  | 2 |
| C_LDG_CUSTOMER_SCIF_STG | Stg_Connection | 68 |  | 0 |
| C_LDG_CUSTOMER_SCIF_STG1 | Stg_Connection | 69 |  | 0 |
| C_LDG_CUSTOMER_SCIF_STG2 | Stg_Connection | 70 |  | 2 |
| C_LDG_CUSTOMER_TABGIRO_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_CUSTOMER_WISE_STG | Stg_Connection | 61 |  | 2 |
| C_LDG_PASANGAN_APPIK_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_BYOND_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_B_SMART_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_CORE_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_DPST_STG | Stg_Connection | 10 |  | 1 |
| C_LDG_PASANGAN_EXA_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_HC_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_JFAST_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_NOSM_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PASANGAN_NOS_STG | Stg_Connection | 10 |  | 3 |
| C_LDG_PASANGAN_PMBYN_STG | Stg_Connection | 10 |  | 1 |
| C_LDG_PASANGAN_SCIF_STG | Stg_Connection | 10 |  | 1 |
| C_LDG_PASANGAN_TABGIRO_STG | Stg_Connection | 10 |  | 1 |
| C_LDG_PASANGAN_WISE_STG | Stg_Connection | 10 |  | 2 |
| C_LDG_PENGURUS_APPIK_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_BYOND_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_B_SMART_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_CORE_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_DPST_STG | Stg_Connection | 24 |  | 1 |
| C_LDG_PENGURUS_EXA_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_HC_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_JFAST_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_NOSM_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PENGURUS_NOS_STG | Stg_Connection | 24 |  | 3 |
| C_LDG_PENGURUS_PMBYN_STG | Stg_Connection | 24 |  | 1 |
| C_LDG_PENGURUS_SCIF_STG | Stg_Connection | 24 |  | 1 |
| C_LDG_PENGURUS_TABGIRO_STG | Stg_Connection | 24 |  | 1 |
| C_LDG_PENGURUS_WISE_STG | Stg_Connection | 24 |  | 2 |
| C_LDG_PERUSAHAAN_APPIK_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_PERUSAHAAN_BYOND_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_PERUSAHAAN_B_SMART_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_PERUSAHAAN_CORE_STG | Stg_Connection | 18 |  | 2 |
| C_LDG_PERUSAHAAN_DPST_STG | Stg_Connection | 16 |  | 1 |
| C_LDG_PERUSAHAAN_EXA_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_PERUSAHAAN_HC_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_PERUSAHAAN_JFAST_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_PERUSAHAAN_NOSM_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_PERUSAHAAN_NOS_STG | Stg_Connection | 16 |  | 3 |
| C_LDG_PERUSAHAAN_PMBYN_STG | Stg_Connection | 16 |  | 1 |
| C_LDG_PERUSAHAAN_SCIF_STG | Stg_Connection | 16 |  | 1 |
| C_LDG_PERUSAHAAN_TABGIRO_STG | Stg_Connection | 16 |  | 1 |
| C_LDG_PERUSAHAAN_WISE_STG | Stg_Connection | 16 |  | 2 |
| C_LDG_SUPERCIF_APPIK_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_BYOND_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_B_SMART_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_CORE_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_DPST_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_EXA_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_HC_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_JFAST_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_NOSM_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_NOS_STG | Stg_Connection | 7 |  | 3 |
| C_LDG_SUPERCIF_PMBYN_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_SCIF_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_TABGIRO_STG | Stg_Connection | 7 |  | 2 |
| C_LDG_SUPERCIF_WISE_STG | Stg_Connection | 7 |  | 2 |
| CopyOf_DUMMY_SOURCE | Stg_Connection | 3 |  | 0 |
| DQ_NAMING_SRC_SYSTEM | Stg_Connection | 2 |  | 0 |
| DS_ACCOUNT_SHORT_CLONE | Stg_Connection | 6 |  | 2 |
| DS_AZ_ACCOUNT_N_CLONE | Stg_Connection | 6 |  | 2 |
| DS_CIF_DUP_CLONE | Stg_Connection | 4 |  | 2 |
| DS_CUSTOMER_BEN_OWNER_CLONE | Stg_Connection | 17 |  | 1 |
| DS_CUSTOMER_BOARD_CLONE | Stg_Connection | 22 |  | 1 |
| DS_CUSTOMER_MASTER_CLONE | Stg_Connection | 63 |  | 0 |
| DS_CUSTOMER_PARTNER_CLONE | Stg_Connection | 5 |  | 1 |
| DS_CUST_MSTR_CLONE_PARTITION | Stg_Connection | 68 |  | 2 |
| DS_CUST_MSTR_EXCEPT | Stg_Connection | 3 |  | 1 |
| DS_LD_LOANS_DEPOSITS_N_CLONE | Stg_Connection | 6 |  | 2 |
| DUMMY_SOURCE | Stg_Connection | 1 |  | 10 |
| DUMMY_TARGET | Stg_Connection | 2 |  | 17 |
| DUMMY_TARGET_DATE | Stg_Connection | 5 |  | 1 |
| HC_ASSCEND | Stg_Connection | 106 |  | 0 |
| HC_ASSCEND | Stg_Connection | 106 |  | 0 |
| HIST_APPEL | Stg_Connection | 102 | yes | 3 |
| HIST_APPEL | Stg_Connection | 102 |  | 0 |
| HIST_APPEL_TESTING | Stg_Connection | 104 |  | 0 |
| HIST_BSI_SMART | Stg_Connection | 102 | yes | 2 |
| HIST_BSI_SMART | Stg_Connection | 102 |  | 0 |
| HIST_BYOND | Stg_Connection | 102 | yes | 2 |
| HIST_BYOND | Stg_Connection | 102 |  | 0 |
| HIST_CORE_BANKING | Stg_Connection | 105 | yes | 3 |
| HIST_CORE_BANKING | Stg_Connection | 105 |  | 0 |
| HIST_CORE_BANKING_2 | Stg_Connection | 105 |  | 2 |
| HIST_CORE_BANKING_TESTING | Stg_Connection | 105 | yes | 0 |
| HIST_DEPOSITO | Stg_Connection | 2 |  | 1 |
| HIST_EXA | Stg_Connection | 102 | yes | 3 |
| HIST_EXA | Stg_Connection | 102 |  | 0 |
| HIST_HC_ASSCEND | Stg_Connection | 102 | yes | 2 |
| HIST_HC_ASSCEND | Stg_Connection | 102 |  | 0 |
| HIST_HC_FCOS | Stg_Connection | 102 | yes | 2 |
| HIST_HC_FCOS | Stg_Connection | 102 |  | 0 |
| HIST_JFAST | Stg_Connection | 102 | yes | 3 |
| HIST_JFAST | Stg_Connection | 102 |  | 0 |
| HIST_LOAN | Stg_Connection | 4 | yes | 1 |
| HIST_LOAN | Stg_Connection | 7 |  | 0 |
| HIST_LOAN | Stg_Connection | 7 |  | 0 |
| HIST_NOS_CILEM | Stg_Connection | 102 | yes | 2 |
| HIST_NOS_GADAI | Stg_Connection | 102 | yes | 2 |
| HIST_NOS_GADAI | Stg_Connection | 102 |  | 0 |
| HIST_NOS_MEDINA | Stg_Connection | 102 | yes | 2 |
| HIST_NOS_MEDINA | Stg_Connection | 102 |  | 0 |
| HIST_NOS_MIGOL | Stg_Connection | 102 | yes | 2 |
| HIST_NOS_MIGOL | Stg_Connection | 102 |  | 0 |
| HIST_NOS_MIGOL_TOPUP | Stg_Connection | 102 | yes | 2 |
| HIST_NOS_MIGOL_TOPUP | Stg_Connection | 102 |  | 0 |
| HIST_NOS_PRAPEN | Stg_Connection | 102 | yes | 2 |
| HIST_NOS_PRAPEN | Stg_Connection | 102 |  | 0 |
| HIST_NOS_SLA_REALTIME | Stg_Connection | 102 | yes | 2 |
| HIST_NOS_SLA_REALTIME | Stg_Connection | 102 |  | 0 |
| HIST_TAB_ACCOUNT | Stg_Connection | 5 |  | 1 |
| HIST_WISE | Stg_Connection | 102 | yes | 3 |
| HIST_WISE | Stg_Connection | 102 |  | 0 |
| PRF_APPEL | Stg_Connection | 163 |  | 1 |
| PRF_BSI_SMART | Stg_Connection | 163 |  | 1 |
| PRF_BYOND | Stg_Connection | 163 |  | 1 |
| PRF_CORE_BANKING | Stg_Connection | 163 |  | 1 |
| PRF_CUSTOMER360 | Stg_Connection | 163 |  | 0 |
| PRF_CUSTOMER360_OLD | Stg_Connection | 156 |  | 1 |
| PRF_CUSTOMER361 | Stg_Connection | 163 |  | 1 |
| PRF_EXA | Stg_Connection | 163 |  | 1 |
| PRF_HC_ASSCEND | Stg_Connection | 163 |  | 1 |
| PRF_HC_FCOS | Stg_Connection | 163 |  | 1 |
| PRF_JFAST | Stg_Connection | 163 |  | 1 |
| PRF_NOS_CLASSIC_CILEM | Stg_Connection | 163 |  | 1 |
| PRF_NOS_CLASSIC_GADAI | Stg_Connection | 163 |  | 1 |
| PRF_NOS_CLASSIC_MIGOL | Stg_Connection | 163 |  | 1 |
| PRF_NOS_CLASSIC_MIGOL_TOPUP | Stg_Connection | 163 |  | 1 |
| PRF_NOS_CLASSIC_PRAPEN | Stg_Connection | 163 |  | 1 |
| PRF_NOS_CLASSIC_REALTIME | Stg_Connection | 163 |  | 1 |
| PRF_NOS_MEDINA | Stg_Connection | 163 |  | 1 |
| PRF_WISE | Stg_Connection | 163 |  | 1 |
| P_GLOBAL_PARAM | Stg_Connection | 3 |  | 1 |
| REGION_CITY_BSI_SMART | Stg_Connection | 7 |  | 1 |
| REGION_PROVINCE_BSI_SMART | Stg_Connection | 5 |  | 1 |
| RELASI_XML | Stg_Connection | 4 |  | 0 |
| REPL_APPEL | Stg_Connection | 102 |  | 5 |
| REPL_APPEL_CAIR | Stg_Connection | 102 |  | 2 |
| REPL_BSI_SMART | Stg_Connection | 102 |  | 4 |
| REPL_BYOND | Stg_Connection | 102 |  | 3 |
| REPL_CORE_BANKING | Stg_Connection | 107 |  | 0 |
| REPL_CORE_BANKING | Stg_Connection | 107 |  | 2 |
| REPL_CORE_BANKING1 | Stg_Connection | 107 |  | 3 |
| REPL_CORE_BANKING_2 | Stg_Connection | 107 |  | 1 |
| REPL_CORE_BANKING_BU | Stg_Connection | 107 |  | 1 |
| REPL_DEPOSITO | Stg_Connection | 18 |  | 3 |
| REPL_DEPOSITO | Stg_Connection | 17 |  | 0 |
| REPL_EXA | Stg_Connection | 102 |  | 2 |
| REPL_EXA | Stg_Connection | 102 |  | 0 |
| REPL_EXA | Stg_Connection | 102 |  | 1 |
| REPL_HC_ASSCEND | Stg_Connection | 102 |  | 5 |
| REPL_HC_FCOS | Stg_Connection | 102 |  | 2 |
| REPL_HC_FCOS | Stg_Connection | 102 |  | 1 |
| REPL_JFAST | Stg_Connection | 102 |  | 3 |
| REPL_LOAN | Stg_Connection | 19 |  | 3 |
| REPL_LOAN | Stg_Connection | 18 |  | 0 |
| REPL_NOS_CILEM | Stg_Connection | 102 |  | 4 |
| REPL_NOS_GADAI | Stg_Connection | 102 |  | 3 |
| REPL_NOS_MEDINA | Stg_Connection | 102 |  | 2 |
| REPL_NOS_MEDINA | Stg_Connection | 102 |  | 1 |
| REPL_NOS_MIGOL | Stg_Connection | 102 |  | 2 |
| REPL_NOS_MIGOL | Stg_Connection | 102 |  | 2 |
| REPL_NOS_MIGOL_TOPUP | Stg_Connection | 102 |  | 2 |
| REPL_NOS_MIGOL_TOPUP | Stg_Connection | 102 |  | 2 |
| REPL_NOS_PRAPEN | Stg_Connection | 102 |  | 2 |
| REPL_NOS_PRAPEN | Stg_Connection | 102 |  | 2 |
| REPL_NOS_SLA_REALTIME | Stg_Connection | 102 |  | 3 |
| REPL_SUPERCIF | Stg_Connection | 16 |  | 1 |
| REPL_SUPERCIF | Stg_Connection | 16 |  | 0 |
| REPL_SUPERCIF_ALL | Stg_Connection | 2 |  | 0 |
| REPL_SUPERCIF_SINGLE | Stg_Connection | 2 |  | 1 |
| REPL_SURROUNDING_STATUS | Stg_Connection | 4 |  | 0 |
| REPL_TABUNGAN | Stg_Connection | 7 |  | 0 |
| REPL_TAB_ACCOUNT | Stg_Connection | 18 |  | 3 |
| REPL_TAB_ACCOUNT | Stg_Connection | 18 |  | 0 |
| REPL_WISE | Stg_Connection | 102 |  | 3 |
| REPL_WISE_CLONE | Stg_Connection | 12 |  | 2 |
| SAMPLE_DATA_CUSTOMER_R24 | Stg_Connection | 13 |  | 0 |
| STG_APPEL | Stg_Connection | 103 |  | 3 |
| STG_APPEL | Stg_Connection | 106 |  | 0 |
| STG_APPEL1 | Stg_Connection | 103 |  | 0 |
| STG_BSI_SMART | Stg_Connection | 103 |  | 3 |
| STG_BSI_SMART | Stg_Connection | 106 |  | 0 |
| STG_BSI_SMART1 | Stg_Connection | 103 |  | 0 |
| STG_BYOND | Stg_Connection | 103 |  | 3 |
| STG_BYOND | Stg_Connection | 106 |  | 0 |
| STG_BYOND1 | Stg_Connection | 103 |  | 0 |
| STG_CORE_BANKING | Stg_Connection | 107 |  | 4 |
| STG_CORE_BANKING | Stg_Connection | 106 |  | 0 |
| STG_CORE_BANKING1 | Stg_Connection | 107 |  | 0 |
| STG_DEPOSITO | Stg_Connection | 18 |  | 3 |
| STG_DEPOSITO1 | Stg_Connection | 18 |  | 0 |
| STG_EXA | Stg_Connection | 103 |  | 3 |
| STG_EXA | Stg_Connection | 106 |  | 0 |
| STG_EXA1 | Stg_Connection | 103 |  | 0 |
| STG_HC_ASSCEND | Stg_Connection | 103 |  | 3 |
| STG_HC_ASSCEND | Stg_Connection | 106 |  | 0 |
| STG_HC_ASSCEND1 | Stg_Connection | 103 |  | 0 |
| STG_HC_FCOS | Stg_Connection | 103 |  | 3 |
| STG_HC_FCOS | Stg_Connection | 106 |  | 0 |
| STG_HC_FCOS1 | Stg_Connection | 103 |  | 0 |
| STG_JFAST | Stg_Connection | 103 |  | 3 |
| STG_JFAST | Stg_Connection | 106 |  | 0 |
| STG_JFAST1 | Stg_Connection | 103 |  | 0 |
| STG_LOAN | Stg_Connection | 19 |  | 3 |
| STG_LOAN1 | Stg_Connection | 19 |  | 0 |
| STG_NOS_CILEM | Stg_Connection | 106 |  | 0 |
| STG_NOS_CLASSIC_CILEM | Stg_Connection | 103 |  | 3 |
| STG_NOS_CLASSIC_CILEM1 | Stg_Connection | 103 |  | 0 |
| STG_NOS_CLASSIC_GADAI | Stg_Connection | 103 |  | 3 |
| STG_NOS_CLASSIC_GADAI1 | Stg_Connection | 103 |  | 0 |
| STG_NOS_CLASSIC_MIGOL | Stg_Connection | 103 |  | 3 |
| STG_NOS_CLASSIC_MIGOL1 | Stg_Connection | 103 |  | 0 |
| STG_NOS_CLASSIC_MIGOL_TOPUP | Stg_Connection | 103 |  | 4 |
| STG_NOS_CLASSIC_MIGOL_TOPUP1 | Stg_Connection | 103 |  | 0 |
| STG_NOS_CLASSIC_PRAPEN | Stg_Connection | 103 |  | 3 |
| STG_NOS_CLASSIC_PRAPEN1 | Stg_Connection | 103 |  | 0 |
| STG_NOS_CLASSIC_REALTIME | Stg_Connection | 103 |  | 3 |
| STG_NOS_CLASSIC_REALTIME1 | Stg_Connection | 103 |  | 0 |
| STG_NOS_GADAI | Stg_Connection | 106 |  | 0 |
| STG_NOS_MEDINA | Stg_Connection | 103 |  | 3 |
| STG_NOS_MEDINA | Stg_Connection | 106 |  | 0 |
| STG_NOS_MEDINA1 | Stg_Connection | 103 |  | 0 |
| STG_NOS_MIGOL | Stg_Connection | 106 |  | 0 |
| STG_NOS_MIGOL_TOPUP | Stg_Connection | 106 |  | 0 |
| STG_NOS_PRAPEN | Stg_Connection | 106 |  | 0 |
| STG_NOS_SLA_REALTIME | Stg_Connection | 106 |  | 0 |
| STG_SUPERCIF | Stg_Connection | 17 |  | 4 |
| STG_SUPERCIF1 | Stg_Connection | 17 |  | 0 |
| STG_SUPERCIF_ALL | Stg_Connection | 2 |  | 0 |
| STG_SUPERCIF_SINGLE | Stg_Connection | 2 |  | 0 |
| STG_SUPERCIF_SINGLE1 | Stg_Connection | 2 |  | 0 |
| STG_TAB_ACCOUNT | Stg_Connection | 18 |  | 3 |
| STG_TAB_ACCOUNT1 | Stg_Connection | 18 |  | 0 |
| STG_WISE | Stg_Connection | 103 |  | 4 |
| STG_WISE | Stg_Connection | 106 |  | 0 |
| STG_WISE1 | Stg_Connection | 103 |  | 0 |
| TABLE_REFRESH_CONTROL | Stg_Connection | 5 | yes | 29 |
| TABLE_REFRESH_CONTROL | Stg_Connection | 6 |  | 0 |
| TABLE_REFRESH_CONTROL1 | Stg_Connection | 6 |  | 0 |
| TEMP_AA | Stg_Connection | 3 |  | 0 |
| TEMP_BB | Stg_Connection | 5 |  | 0 |
| TES_DULU | Stg_Connection | 8 |  | 0 |
| T_MAX_UPDATE_CORE | Stg_Connection | 2 |  | 1 |
| V_CORE_BANKING | Stg_Connection | 101 |  | 0 |
| V_FBNK_CUSTOMER | Stg_Connection | 101 |  | 0 |
| V_LAST_UPDATE_REPL_CORE_BANKING | Stg_Connection | 1 |  | 0 |
| V_REPL_WISE_CLONE | Stg_Connection | 102 |  | 1 |
| V_WF_STATUS | Stg_Connection | 3 |  | 0 |
| V_WORKFLOW_STATUS | Stg_Connection | 5 |  | 3 |
| WF_STATUS | Stg_Connection | 3 |  | 2 |
| WISE_BELUM_CAIR | Stg_Connection | 102 |  | 2 |
| WORKFLOW_RUNNING_STATUS | Stg_Connection | 6 |  | 1 |
| WORKFLOW_RUNNING_STATUS_CORE | Stg_Connection | 5 |  | 1 |
| WORKLOW_RUNNING_STATUS | Stg_Connection | 5 |  | 0 |
| WORKLOW_RUNNING_STATUS_BAK | Stg_Connection | 5 |  | 0 |
| alamat | Stg_Connection | 5 |  | 0 |
| customer_test_rule | Stg_Connection | 6 |  | 0 |
| hc_asscend | Stg_Connection | 106 |  | 0 |
| table_test_regex | Stg_Connection | 3 |  | 0 |
| target_jenis_kelamin | Stg_Connection | 2 |  | 0 |
| target_profile_baru | Stg_Connection | 2 |  | 0 |
| test_baim | Stg_Connection | 2 |  | 0 |
| test_coba_coba | Stg_Connection | 2 |  | 0 |
| TBL_APLIKASI | WISE_GRIYA | 42 | yes | 2 |
| TBL_BRANCH | WISE_GRIYA | 32 | yes | 0 |
| TBL_KABUPATEN | WISE_GRIYA | 14 |  | 0 |
| TBL_KECAMATAN | WISE_GRIYA | 13 | yes | 0 |
| TBL_KELURAHAN | WISE_GRIYA | 14 | yes | 0 |
| TBL_LOOKUP | WISE_GRIYA | 14 | yes | 0 |
| TBL_LOOKUP1 | WISE_GRIYA | 14 | yes | 0 |
| TBL_PROVINSI | WISE_GRIYA | 12 | yes | 0 |
| CLS_BOOKING_OFFICE | iKurma_Appel | 5 |  | 0 |
| EFAS_T_BIDANG_USAHA_SME | iKurma_Appel | 15 |  | 0 |
| EFAS_T_LKN_SME | iKurma_Appel | 113 | yes | 0 |
| EFAS_T_PEMEGANG_SAHAM | iKurma_Appel | 15 | yes | 0 |
| LAS_M_BIDANG_USAHA | iKurma_Appel | 9 |  | 0 |
| LAS_M_GOL_DEBITUR_LBU | iKurma_Appel | 3 |  | 0 |
| LAS_M_JABATAN | iKurma_Appel | 7 | yes | 0 |
| LAS_M_PEKERJAAN | iKurma_Appel | 9 | yes | 0 |
| LAS_M_STATUS_GELAR_LAS | iKurma_Appel | 4 |  | 0 |
| LAS_T_APLIKASI | iKurma_Appel | 20 | yes | 6 |
| LAS_T_CIF | iKurma_Appel | 5 | yes | 0 |
| LAS_T_CIF_BADAN_USAHA | iKurma_Appel | 63 | yes | 0 |
| LAS_T_CIF_PERORANGAN | iKurma_Appel | 98 | yes | 0 |
| LAS_T_CIF_SDN_PERORANGAN | iKurma_Appel | 91 | yes | 0 |
| LAS_T_KREDIT | iKurma_Appel | 111 | yes | 0 |
| LAS_T_USER | iKurma_Appel | 25 | yes | 0 |
| APP_STATUS_WEBSERVICE | ikurma_Amanah | 42 |  | 4 |

Column-level definitions of all tables: workbook sheet `Table_Columns`.

---
_MDM_BSI-DOC-02 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
