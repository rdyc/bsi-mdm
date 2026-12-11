# 08 Findings and recommendations

> Findings, evidence and recommendations, ordered by severity.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-08 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

Scope: **everything in the export** - with the emphasis you asked for on data mappings. 41 findings: 1 Critical, 4 High, 17 Medium, 18 Low, 1 Info.

> [!NOTE]
> **Reading guide.** Confidence tells you how a finding was established. **Confirmed in export**: visible in the XML or dictionary files and re-checked against the raw XML. **Needs verification**: depends on something outside the export (database defaults, data, product behaviour). Nothing here was run against a database or a domain.

**Severity key:** [!!] **Critical** | [!] **High** | [~] **Medium** | [-] **Low** | [i] **Info**

## Summary

| ID | Severity | Category | Title | Objects | Confidence |
|---|---|---|---|---|---|
| F-01 | Critical | Security | Plaintext password stored in workflow variable | 1 | Confirmed in export |
| F-02 | High | Data Mapping | Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables | 15 | Confirmed in export (business intent to be confirmed) |
| F-03 | High | Data Mapping | SQL override column order differs from source port order (values bound to the wrong port) | 2 | Confirmed in export (binding behaviour to be confirmed by a test run) |
| F-04 | High | Performance | The main workflow runs its stages one after another | 1 | Needs verification |
| F-05 | High | Security | Batch orchestration runs as the domain Administrator account | 1 | Confirmed in export |
| F-06 | Medium | Configuration | Environment markers are inconsistent (workflows point at more than one environment) | 2 | Confirmed in export |
| F-07 | Medium | Data Mapping | CUSTOMER_ALL.DATE_OPEN_CIF is never populated; the date is routed into TANGGAL_CIF instead | 1 | Needs verification (intent) |
| F-08 | Medium | Data Mapping | CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE has no source | 4 | Confirmed in export |
| F-09 | Medium | Data Mapping | Control character inside expressions (stray character in a cleansing regular expression) | 10 | Needs verification |
| F-10 | Medium | Data Mapping | NOT NULL ROWID_OBJECT is not mapped in 79 targets (94 mapping/target pairs) | 24 | Needs verification (DB side) |
| F-11 | Medium | Data Mapping | Profiling column R_INDV_NMR_IDENTITAS_PSNGN has no source in 1 of 18 m_prf_* mappings | 1 | Confirmed in export |
| F-12 | Medium | Data Mapping | Source precision larger than target column precision (possible truncation) | 36 | Needs verification (data-dependent) |
| F-13 | Medium | Data Mapping | String assigned to DATE column without an explicit TO_DATE (implicit conversion) | 6 | Confirmed in export |
| F-14 | Medium | Data Mapping | Unconnected input ports feed downstream logic (always NULL) | 4 | Confirmed in export |
| F-15 | Medium | Data Mapping | Update-else-insert targets have no primary key defined in the table definition | 18 | Needs verification (DB side) |
| F-16 | Medium | Data Quality | Profile rule binding points at a different rule mapplet than its name says | 18 | Confirmed in export |
| F-17 | Medium | Data Quality | Profiles carry the task name of another profile (task name / profiled object not updated) | 16 | Confirmed in export |
| F-18 | Medium | Data Quality | Reference_Gelar_Belakang.dic: a variant is listed under two different standard titles | 1 | Confirmed in dictionary file |
| F-19 | Medium | Orchestration | Recovery is on, but some mapping tasks are marked not restartable | 16 | Needs verification |
| F-20 | Medium | Orchestration | Workflows that are not part of any application (cannot be deployed/started by infacmd wfs) | 4 | Confirmed in export |
| F-21 | Medium | Orchestration | infacmd calls name an application or a workflow that is not in this export | 3 | Needs verification |
| F-22 | Medium | Performance | Early stages have no shared data but still run in sequence | 4 | Needs verification |
| F-23 | Low | Configuration | Pushdown optimisation is set on 10 of 285 mappings and not on the rest | 10 | Needs verification |
| F-24 | Low | Data Mapping | Date written to character column without explicit TO_CHAR (format = session default) | 1 | Confirmed in export |
| F-25 | Low | Data Mapping | Numeric/double port written to character column without explicit conversion | 106 | Confirmed in export |
| F-26 | Low | Data Mapping | Persistent lookup cache on CMX_ORS reference tables | 32 | Needs verification (cache refresh) |
| F-27 | Low | Data Mapping | SQL override aliases differ from source port names (positional match is OK, names misleading) | 7 | Confirmed in export |
| F-28 | Low | Data Quality | Empty dictionary file | 4 | Confirmed in export |
| F-29 | Low | Data Quality | Profile descriptions state a rule count that the export does not show | 16 | Needs verification |
| F-30 | Low | Data Quality | Reference tables defined but referenced by no standardiser or lookup | 10 | Confirmed in export |
| F-31 | Low | Hygiene | 20 landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them | 20 | Confirmed in export |
| F-32 | Low | Hygiene | 289 workflow variables are declared but never read or written | 39 | Confirmed in export |
| F-33 | Low | Hygiene | Mappings that no workflow runs (copies / stubs) | 32 | Confirmed in export |
| F-34 | Low | Hygiene | Mapplets that are never instantiated | 2 | Confirmed in export |
| F-35 | Low | Hygiene | Table definitions imported twice (same name, same connection) | 55 | Confirmed in export |
| F-36 | Low | Orchestration | A command asks for more output than the task captures | 1 | Needs verification |
| F-37 | Low | Orchestration | Recovery is not enabled on 16 of 49 workflows | 16 | Needs verification |
| F-38 | Low | Orchestration | Status is exchanged through log files in hard-coded OS paths | 1 | Confirmed in export |
| F-39 | Low | Performance | A profiling mapping holds 36 reference lookups | 1 | Needs verification |
| F-40 | Low | Performance | Workflow status is read and written by launching a full mapping each time | 1 | Needs verification |
| F-41 | Info | Hygiene | 221 of 621 imported table definitions are not used by any mapping | 50 | Confirmed in export |


## F-01 Plaintext password stored in workflow variable

**Severity:** [!!] **Critical**

* **Category:** Security  
* **Confidence:** Confirmed in export  
* **Objects (1):** `wf_main`

**What we found.** Workflow variable(s) ['v_pwd'] hold a clear-text password as the initial value, in 1 workflows. The same account (user shown in v_user) is used for every infacmd call. The value is present in the exported XML and therefore in any file share / repository the export is stored in. (Value is masked in these documents.)

**Evidence.** Workflows: wf_main

**Recommendation.** Rotate the password now. Pass it at run time instead (infacmd -pd with an environment variable from a protected profile / $INFA_DEFAULT_DOMAIN_PASSWORD, or a vault-backed parameter) and do not use the Administrator account for batch execution; create a service account with only the privileges required.

## F-02 Name titles (GELAR_DEPAN / GELAR_BELAKANG) are lost between STG and the MDM landing tables

**Severity:** [!] **High**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export (business intent to be confirmed)  
* **Objects (15):** `m_cust_all`, `m_ldg_customer_appik`, `m_ldg_customer_b_smart`, `m_ldg_customer_byond`, `m_ldg_customer_core`, `m_ldg_customer_dpst`, `m_ldg_customer_exa`, `m_ldg_customer_hc`, `m_ldg_customer_jfast`, `m_ldg_customer_nos`, `m_ldg_customer_nosm`, `m_ldg_customer_pembiayaan`, `m_ldg_customer_scif`, `m_ldg_customer_tabungan`, `m_ldg_customer_wise`

**What we found.** GELAR_DEPAN / GELAR_BELAKANG exist in 10 of the 20 staging tables that m_cust_all reads and in the C_LDG_CUSTOMER_* landing tables (the MDM side), but NOT in CUSTOMER_ALL or in the 14 C_LDG_CUSTOMER_*_STG tables in between. In m_cust_all 32 Expression input ports named GELAR_* have no source (they are not read from STG and are not written to CUSTOMER_ALL). The 14 m_ldg_customer_* mappings correctly leave the landing GELAR columns unmapped because their source table has no such column. Effect: titles extracted by the title mapplets are dropped, and the MDM landing columns are always NULL.

**Evidence.** m_cust_all: 32 unconnected GELAR ports; CUSTOMER_ALL and C_LDG_CUSTOMER_*_STG have no GELAR columns; landing tables have them

**Recommendation.** Add GELAR_DEPAN/GELAR_BELAKANG to CUSTOMER_ALL and to the C_LDG_CUSTOMER_*_STG tables, read them in m_cust_all, pass them in m_cust_all_to_ldg_* and map them in m_ldg_customer_*; or remove the columns from the landing tables if titles are out of scope.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-02 (60 rows)._

## F-03 SQL override column order differs from source port order (values bound to the wrong port)

**Severity:** [!] **High**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export (binding behaviour to be confirmed by a test run)  
* **Objects (2):** `m_NOS_CLASSIC_GADAI`, `m_int_bsi_smart_old`

**What we found.** A relational source with a custom SQL query binds result columns to ports by position. In these sources the select list returns columns in a different order than the ports, so the value of one column is loaded into another column.

**Evidence.** m_NOS_CLASSIC_GADAI/Read_REPL_NOS_CLASSIC_GADAI1: pos 101: SQL "processed_date" feeds port "update_time"; pos 102: SQL "update_time" feeds port "processed_date" | m_int_bsi_smart_old/Read_customer: SQL returns 102 columns, source has 101 ports

**Recommendation.** Reorder the select list (or the ports) so both are identical, then re-test. Add a regression check comparing STG.UPDATE_TIME vs STG.PROCESSED_DATE after load.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-03 (2 rows)._

## F-04 The main workflow runs its stages one after another

**Severity:** [!] **High**

* **Category:** Performance  
* **Confidence:** Needs verification  
* **Objects (1):** `wf_main`

**What we found.** wf_main starts 24 child workflows with infacmd startWorkflow -w, which waits for each child to finish (24 of 24 calls wait). Of the 9 child workflows that are not sources, only 1 pair(s) may run at the same time; every other stage waits for the stage before it. 15 source workflows may all run together. The run time of the serial stages therefore adds up instead of overlapping.

**Evidence.** Order: wf_clone_dwh_dev -> wf_ref_mdm_dq -> wf_customer -> wf_core_banking -> [15 source workflows in parallel]. Pairs allowed to overlap: wf_run_job_mdm + wf_profiling

**Recommendation.** Start with the stages that share no data and move them behind one parallel gateway. In the data of this export, wf_ref_mdm_dq, wf_customer and wf_core_banking share no table with each other apart from orchestration status tables (see the finding on independent early stages). The time saved depends on how long each stage takes; measure the stage times first.

## F-05 Batch orchestration runs as the domain Administrator account

**Severity:** [!] **High**

* **Category:** Security  
* **Confidence:** Confirmed in export  
* **Objects (1):** `wf_main`

**What we found.** v_user = Administrator in the orchestration workflows; all infacmd startWorkflow / ps execute calls use it.

**Evidence.** Workflow variable v_user

**Recommendation.** Use a dedicated least-privilege service account.

## F-06 Environment markers are inconsistent (workflows point at more than one environment)

**Severity:** [~] **Medium**

* **Category:** Configuration  
* **Confidence:** Confirmed in export  
* **Objects (2):** `wf_main`, `wf_run_maping`

**What we found.** The workflow variables v_service_name / v_domain_name / v_mrs_name name DEV and PROD. The project annotation says INFA_BSI_MRS_PROD. A workflow that points at a different environment than the rest runs against the wrong domain or repository when it is started there.

**Evidence.** DEV: 2 workflow(s) (wf_main, wf_run_maping); PROD: 19 workflow(s) (wf_core_banking, wf_main_independent, wf_main_pll, wf_main_pll_cleansing ...); project annotation: INFA_BSI_MRS_PROD

**Recommendation.** Move service, domain and repository names into one environment parameter file, and check which workflows are meant for which environment before the next promotion.

## F-07 CUSTOMER_ALL.DATE_OPEN_CIF is never populated; the date is routed into TANGGAL_CIF instead

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Needs verification (intent)  
* **Objects (1):** `m_cust_all`

**What we found.** In the LOAN, DEPOSITO, SUPERCIF and TABUNGAN branches the Union port that receives Expression.DATE_OPEN_CIF is TANGGAL_CIF, and the Union port DATE_OPEN_CIF of those groups has no input. Target DATE_OPEN_CIF therefore has no source in any of the 20 branches. No downstream mapping reads it, so there is no impact today.

**Evidence.** Union ports TANGGAL_CIF (4 groups) fed by Expression_{LOAN,DEPOSITO,SUPERCIF,TABUNGAN}.DATE_OPEN_CIF

**Recommendation.** Confirm the business intent. If TANGGAL_CIF is the master date, drop DATE_OPEN_CIF from CUSTOMER_ALL; otherwise rewire.

## F-08 CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE has no source

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export  
* **Objects (4):** `CopyOf_m_cust_all`, `m_cust_all`, `m_cust_all_rec`, `m_cust_all_superif`

**What we found.** The target column is mapped, but the Expression port feeding it has no upstream link, so it is NULL for every row. The same port is unconnected in the APPEL and JFAST branches (see F-14) - the other branches have no such port at all, so the column is empty for every source.

**Evidence.** CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE; CUSTOMER_ALL.DATE_OF_FINANCING; CUSTOMER_ALL.DATE_OPEN_DEPOSITO; CUSTOMER_ALL.PRIORITY; CUSTOMER_ALL.NO_TLP_HP; CUSTOMER_ALL.DESA_KELURAHAN; CUSTOMER_ALL.KECAMATAN; CUSTOMER_ALL.PROVINSI; CUSTOMER_ALL.KABUPATEN; CUSTOMER_ALL.KODE_POS; CUSTOMER_ALL.NEGARA; CUSTOMER_ALL.SUMBER_DANA; CUSTOMER_ALL.JUMLAH_SUMBER_DANA; CUSTOMER_ALL.JENIS_PEKERJAAN; CUSTOMER_ALL.NPWP; CUSTOMER_ALL.STATUS_PERKAWINAN; CUSTOMER_ALL.PENDIDIKAN; CUSTOMER_ALL.JENIS_IDENTITAS; CUSTOMER_ALL.GOL_NASABAH_LBUS; CUSTOMER_ALL.NAMA_INSTANSI; CUSTOMER_ALL.ALAMAT_PERUSAHAAN; CUSTOMER_ALL.TANGGAL_LAHIR_BO; CUSTOMER_ALL.NO_IDENTITAS_BO; CUSTOMER_ALL.HUBUNGAN_NASABAH_SISWA_EXA; CUSTOMER_ALL.JENIS_IDENTITAS_BO; CUSTOMER_ALL.TEMPAT_LAHIR_BO; CUSTOMER_ALL.PEKERJAAN_BO; CUSTOMER_ALL.NAMA_WALI; CUSTOMER_ALL.ALAMAT_SESUAI_DOMISILI_BO; CUSTOMER_ALL.TGL_EXPIRED_ID_YYYYMMDD; CUSTOMER_ALL.KEWARGANEGARAAN_BO; CUSTOMER_ALL.SUMBER_DANA_BO; CUSTOMER_ALL.NO_TELP_SELULER_BO; CUSTOMER_ALL.ALAMAT_TEMPAT_KERJA_BO; CUSTOMER_ALL.NO_TLP_TEMPAT_KERJA_BO; CUSTOMER_ALL.JENIS_KELAMIN_BO; CUSTOMER_ALL.STATUS_PERNIKAHAN_BO; CUSTOMER_ALL.NOMOR_IDENTITAS_PASANGAN; CUSTOMER_ALL.NAMA_PASANGAN; CUSTOMER_ALL.NAMA_LENGKAP; CUSTOMER_ALL.NO_AKTA; CUSTOMER_ALL.TGL_AKTA; CUSTOMER_ALL.NO_SIUP_NO_LEGALITAS; CUSTOMER_ALL.TGL_TERBIT_SIUP_LEGALITAS; CUSTOMER_ALL.NO_TELP_KANTOR; CUSTOMER_ALL.BIDANG_USAHA_BD; CUSTOMER_ALL.BENTUK_BADAN_USAHA; CUSTOMER_ALL.NAMA_PENGURUS; CUSTOMER_ALL.NOMOR_IDENTITAS_PENGURUS; CUSTOMER_ALL.JENIS_KELAMIN_PENGURUS; CUSTOMER_ALL.ALAMAT_PENGURUS; CUSTOMER_ALL.KOTA_PENGURUS; CUSTOMER_ALL.TEMPAT_LAHIR_PENGURUS; CUSTOMER_ALL.TGL_LAHIR_PENGURUS; CUSTOMER_ALL.NEGARA_PENGURUS; CUSTOMER_ALL.KEWARGANEGARAAN_PENGURUS; CUSTOMER_ALL.JENIS_IDENTITAS_PENGURUS; CUSTOMER_ALL.NO_HP_PENGURUS; CUSTOMER_ALL.NPWP_PENGURUS; CUSTOMER_ALL.JABATAN_PENGURUS; CUSTOMER_ALL.JENIS_PEKERJAAN_PENGURUS; CUSTOMER_ALL.PROVINSI_PENGURUS; CUSTOMER_ALL.KECAMATAN_PENGURUS; CUSTOMER_ALL.KELURAHAN_PENGURUS; CUSTOMER_ALL.KODE_POS_PENGURUS; CUSTOMER_ALL.TEMPAT_PENDIRIAN; CUSTOMER_ALL.ACCOUNT_OFFICER; CUSTOMER_ALL.NEGARA_1; CUSTOMER_ALL.NO_TELP_1; CUSTOMER_ALL.EMAIL; CUSTOMER_ALL.BIDANG_USAHA; CUSTOMER_ALL.STATUS_PEKERJAAN; CUSTOMER_ALL.TGL_EXPIRED_ID; CUSTOMER_ALL.NAMA_PERUSAHAAN_1; CUSTOMER_ALL.GOLONGAN_NASABAH_SID; CUSTOMER_ALL.BAHASA_YANG_DIGUNAKAN; CUSTOMER_ALL.AGAMA; CUSTOMER_ALL.RT_RW; CUSTOMER_ALL.KELOMPOK_NASABAH; CUSTOMER_ALL.RISK_PROFILE; CUSTOMER_ALL.CONSENT_NASABAH; CUSTOMER_ALL.NO_ALTERNATE; CUSTOMER_ALL.KODE_CABANG; CUSTOMER_ALL.TANGGAL_LAHIR_PASANGAN; CUSTOMER_ALL.JUMLAH_TANGGUNGAN; CUSTOMER_ALL.CABANG_STAFF_BEKERJA; CUSTOMER_ALL.LAPORAN_KEUANGAN; CUSTOMER_ALL.TGL_BERAKHIR_LEGALITAS; CUSTOMER_ALL.PENDUDUK; CUSTOMER_ALL.NIP_KARYAWAN; CUSTOMER_ALL.STATUS_CIF_TERPAKAI; CUSTOMER_ALL.FLAG_PAJAK; CUSTOMER_ALL.NAMA_IBU_KANDUNG_NO_TITLE; CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE; CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE; CUSTOMER_ALL_BKP_LAGI.NAMA_PASANGAN_NO_TITLE; CUSTOMER_ALL.NAMA_PASANGAN_NO_TITLE

**Recommendation.** Add the column to the STG tables and read it in m_cust_all, or remove it from CUSTOMER_ALL and from the STG pasangan landing mappings.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-08 (97 rows)._

## F-09 Control character inside expressions (stray character in a cleansing regular expression)

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Needs verification  
* **Objects (10):** `CopyOf_mpl_alamat_new`, `mpl_alamat`, `mpl_alamat_gabungan`, `mpl_alamat_new`, `mpl_nama`, `mpl_nama_ibu_kandung`, `mpl_nama_lengkap`, `mpl_nama_no_title`, `mpl_nama_pengurus`, `mpl_spcl_chr`

**What we found.** 19 expressions in 10 mapplets contain a non-printing control character (x1a). It sits inside a character class such as [\t\r\n\<0x1A>!@#$%^&*?"<>], which looks like a stray keystroke in the editor. The mappings that use these mapplets carry the same text. It is most likely not intended, so the cleansing regex may not do what it reads like.

**Evidence.** CopyOf_mpl_alamat_new/Expression3.NEW_ALAMAT: ..._REPLACE(ALAMAT, '[\r\n\t<0x1A>!@#$%^*?<>"]...; mpl_alamat/Expression3.O_ALAMAT_PERUSAHAAN: ...,'GANG.','GANG '),'[\r\n\<0x1A>\t!@#$%&*()_...; mpl_alamat/Expression3.O_ALAMAT_SESUAI_DOMISILI_BO: ...,'GANG.','GANG '),'[\r\n\<0x1A>\t!@#$%&*()_...; mpl_alamat_gabungan/Expression3.NEW_ALAMAT: ..._REPLACE(ALAMAT, '[\t\r\n<0x1A>!@#$%^&*?<>]... ...

**Recommendation.** Open each listed mapplet in Developer, delete the stray character from the expression, and re-test the address and name cleansing on sample rows. Whether the character matters at run time depends on how the regex engine treats it: Needs verification.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-09 (19 rows)._

## F-10 NOT NULL ROWID_OBJECT is not mapped in 79 targets (94 mapping/target pairs)

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Needs verification (DB side)  
* **Objects (24):** `CopyOf_m_cust_all`, `m_cust_all`, `m_cust_all_nvl`, `m_cust_all_nvl_ASSCEND`, `m_cust_all_nvl_FCOS`, `m_cust_all_nvl_asscend_lagi`, `m_cust_all_nvl_fcos_lagi`, `m_cust_all_rec`, `m_cust_all_superif`, `m_cust_all_to_ldg_appik`, `m_cust_all_to_ldg_bsi_smart`, `m_cust_all_to_ldg_byond`, `m_cust_all_to_ldg_core_banking`, `m_cust_all_to_ldg_deposito`, `m_cust_all_to_ldg_exa` ...

**What we found.** Target columns defined NOT NULL are not mapped. Works only if the database supplies a default/sequence/trigger.

**Evidence.** 79 targets in 24 mappings, e.g. CUSTOMER_ALL, C_LDG_BENEFICIAL_APPIK_STG, C_LDG_BENEFICIAL_BYOND_STG, C_LDG_BENEFICIAL_B_SMART_STG, C_LDG_BENEFICIAL_CORE_STG

**Recommendation.** Confirm a default/trigger exists on every listed table (STG and landing). Otherwise map it explicitly.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-10 (94 rows)._

## F-11 Profiling column R_INDV_NMR_IDENTITAS_PSNGN has no source in 1 of 18 m_prf_* mappings

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export  
* **Objects (1):** `m_prf_view_customer_360_bak`

**What we found.** In 1 of the 18 m_prf_* mappings the Expression output of this column is "X = X" but no rule/mapplet output is wired to that input, so the PRF_* column is always NULL. The column name matches the spouse identity-number rule (nmr identitas pasangan).

**Evidence.** 1 mappings: m_prf_view_customer_360_bak

**Recommendation.** Wire the matching rule mapplet output to the Expression, or drop the column from PRF_* and from the profile.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-11 (1 rows)._

## F-12 Source precision larger than target column precision (possible truncation)

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Needs verification (data-dependent)  
* **Objects (36):** `CopyOf_m_cust_all`, `CopyOf_m_int_appel_ikurma1`, `CopyOf_m_int_nos_prapen`, `m_SUPERCIF`, `m_cust_all`, `m_cust_all_superif`, `m_cust_all_to_ldg_appik`, `m_cust_all_to_ldg_bsi_smart`, `m_cust_all_to_ldg_byond`, `m_cust_all_to_ldg_core_banking`, `m_cust_all_to_ldg_deposito`, `m_cust_all_to_ldg_exa`, `m_cust_all_to_ldg_hc`, `m_cust_all_to_ldg_jfast`, `m_cust_all_to_ldg_nos` ...

**What we found.** The source port is longer than the target column (most often 4000 to 255, 2 to 1, 500 to 255). Safe only if the data is guaranteed to fit; otherwise Oracle raises ORA-12899. Note: 138 of 285 mappings have maximumDataErrors=1 (147 use the default); in Developer this is the number of non-fatal errors tolerated before the mapping fails, so a single oversized value may fail the whole load rather than reject one row - please confirm in your DIS version.

**Evidence.** 221 links; most frequent (src->target): 4000->255 (172), 2->1 (15), 500->255 (9), 10485760->255 (6), 255->50 (4), 255->2 (3)

**Recommendation.** For columns that carry codes/dates add a length check (LENGTH(col)<=N) routed to a reject table, or widen the target. Full list in the workbook (sheet Findings_Rows).

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-12 (221 rows)._

## F-13 String assigned to DATE column without an explicit TO_DATE (implicit conversion)

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export  
* **Objects (6):** `CopyOf_m_int_nos_classic_cilem`, `m_int_bsi_smart_old`, `m_int_exa`, `m_int_nos_classic_cilem`, `m_int_nos_medina`, `m_int_wise`

**What we found.** A string port is written to a date column with no TO_DATE in the mapping. The conversion then depends on the date format configured for the run (the workflow tasks here use MM/DD/YYYY HH24:MI:SS), so source text in another format (for example YYYYMMDD) would fail or be misread.

**Evidence.** 32 links, e.g. REPL_NOS_CILEM.TGL_TERBIT_SIUP_LEGALITAS, REPL_NOS_CILEM.TGL_TERBIT_SIUP_LEGALITAS, REPL_NOS_MEDINA.TANGGAL_LAHIR_BO, REPL_NOS_MEDINA.TGL_EXPIRED_ID_YYYYMMDD, REPL_NOS_MEDINA.TGL_AKTA, REPL_NOS_MEDINA.TGL_TERBIT_SIUP_LEGALITAS

**Recommendation.** Wrap with TO_DATE(<col>, '<explicit format>') and route unparsable values to a reject/DQ branch.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-13 (32 rows)._

## F-14 Unconnected input ports feed downstream logic (always NULL)

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export  
* **Objects (4):** `CopyOf_m_cust_all`, `CopyOf_m_int_hc_asscend`, `m_cust_all`, `m_cust_all_rec`

**What we found.** Input ports with no upstream link but with a downstream link. Those values are NULL for the whole branch.

**Evidence.** 176 ports in ['CopyOf_m_cust_all', 'CopyOf_m_int_hc_asscend', 'm_cust_all', 'm_cust_all_rec']; e.g. Expression_CORE_BANKING.GELAR_DEPAN, Expression_CORE_BANKING.GELAR_BELAKANG, Expression_NOS_MIGOL_TOPUP.GELAR_DEPAN, Expression_NOS_MIGOL_TOPUP.GELAR_BELAKANG, Expression_WISE.GELAR_DEPAN, Expression_WISE.GELAR_BELAKANG, Expression_APPEL.GELAR_DEPAN, Expression_APPEL.GELAR_BELAKANG

**Recommendation.** Connect the ports, or remove them from the Union / target so intent is explicit. If NULL is intended, set an explicit NULL expression.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-14 (176 rows)._

## F-15 Update-else-insert targets have no primary key defined in the table definition

**Severity:** [~] **Medium**

* **Category:** Data Mapping  
* **Confidence:** Needs verification (DB side)  
* **Objects (18):** `m_repl_hist_appik`, `m_repl_hist_bsi_smart`, `m_repl_hist_byond`, `m_repl_hist_deposito`, `m_repl_hist_exa`, `m_repl_hist_hc_asscend`, `m_repl_hist_hc_fcos`, `m_repl_hist_jfast`, `m_repl_hist_loan`, `m_repl_hist_nos_classic_cilem`, `m_repl_hist_nos_gadai`, `m_repl_hist_nos_medina`, `m_repl_hist_nos_migol`, `m_repl_hist_nos_migol_top_up`, `m_repl_hist_nos_prapen` ...

**What we found.** Update-else-insert writes to HIST_* tables that have no primary/unique key in the imported definition. With no key defined, the update-else-insert has no key columns to match on; whether it inserts duplicates or updates every row depends on how the key was set in the Developer target properties, which the export does not show. Overall 488 of 621 imported table definitions have no PK.

**Evidence.** 18 targets e.g. HIST_APPEL, HIST_BSI_SMART, HIST_BYOND, HIST_DEPOSITO, HIST_EXA, HIST_HC_ASSCEND

**Recommendation.** Mark the business key (CIF + the identifying date/flag columns) as primary key in the HIST_* definitions and add the matching unique index in the DB.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-15 (18 rows)._

## F-16 Profile rule binding points at a different rule mapplet than its name says

**Severity:** [~] **Medium**

* **Category:** Data Quality  
* **Confidence:** Confirmed in export  
* **Objects (18):** `PRF_APPEL_IKURMA`, `PRF_BSI_SMART`, `PRF_BYOND`, `PRF_CORE_BANKING`, `PRF_EXA`, `PRF_HC_ASSCEND`, `PRF_HC_FCOS`, `PRF_JFAST`, `PRF_NOS_CILEM`, `PRF_NOS_GADAI`, `PRF_NOS_MEDINA`, `PRF_NOS_MIGOL`, `PRF_NOS_MIGOL_TOPUP`, `PRF_NOS_PRAPEN`, `PRF_NOS_SLA_REALTIME` ...

**What we found.** In 15 of 18 profiles the rule binding named r_indv_desa_kelurahan is bound to mapplet r_indv_kelurahan (the other profiles use the matching name). The mapplet that does carry the name r_indv_desa_kelurahan is bound by no profile (it is also listed under the unused-mapplets finding). The rule expressions in the two mapplets are the same apart from whitespace, but their input and output port precisions differ (Desa_Kelurahan: 255 in r_indv_desa_kelurahan vs 100 in r_indv_kelurahan; Tipe_Nasabah: 10 in r_indv_desa_kelurahan vs 100 in r_indv_kelurahan). Every profile binds the same set of 102 rule mapplets, so the results are probably the same today, but a change to the mapplet named r_indv_desa_kelurahan will not reach 15 of the profiles.

**Evidence.** r_indv_desa_kelurahan -> r_indv_kelurahan (x15)

**Recommendation.** Re-point the binding to the mapplet with the matching name and delete the duplicate (or rename it), so there is one definition of the rule.

## F-17 Profiles carry the task name of another profile (task name / profiled object not updated)

**Severity:** [~] **Medium**

* **Category:** Data Quality  
* **Confidence:** Confirmed in export  
* **Objects (16):** `PRF_BSI_SMART`, `PRF_BYOND`, `PRF_EXA`, `PRF_HC_ASSCEND`, `PRF_HC_FCOS`, `PRF_JFAST`, `PRF_NOS_CILEM`, `PRF_NOS_GADAI`, `PRF_NOS_MEDINA`, `PRF_NOS_MIGOL`, `PRF_NOS_MIGOL_TOPUP`, `PRF_NOS_PRAPEN`, `PRF_NOS_SLA_REALTIME`, `PRF_VIEW_CUSTOMER360`, `PRF_VIEW_CUSTOMER361` ...

**What we found.** In 16 of 18 profiles the ProfileTask name differs from the profile name; 14 of them carry the name PRF_APPEL_IKURMA. Others: PRF_PL (2). The profiled object does not match the profile name for: PRF_NOS_CILEM profiles HIST_APPEL; PRF_VIEW_CUSTOMER361 profiles VIEW_CUSTOMER360 - so those quality results describe another source.

**Evidence.** PRF_BSI_SMART: task=PRF_APPEL_IKURMA record=HIST_BSI_SMART; PRF_BYOND: task=PRF_APPEL_IKURMA record=HIST_BYOND; PRF_EXA: task=PRF_APPEL_IKURMA record=HIST_EXA; PRF_HC_ASSCEND: task=PRF_APPEL_IKURMA record=HIST_HC_ASSCEND; PRF_HC_FCOS: task=PRF_APPEL_IKURMA record=HIST_HC_FCOS ...

**Recommendation.** Rename the tasks to match their profile and re-point any profile whose record does not match its name, so results are not attributed to the wrong profile.

## F-18 Reference_Gelar_Belakang.dic: a variant is listed under two different standard titles

**Severity:** [~] **Medium**

* **Category:** Data Quality  
* **Confidence:** Confirmed in dictionary file  
* **Objects (1):** `Reference_Gelar_Belakang.dic`

**What we found.** A standardiser replaces a variant by the standard value of the entry that contains it. When one variant appears under two entries the result depends on row order. Example: variant "SPO." is listed under both "S.PD." and "A.MD.KG." - one of them (a typo of SPD) will win, so the wrong academic title can be written to the customer name.

**Evidence.** SPO.: |A.MD.KG.| / |S.PD.|; MBA.: |M.B.A.| / |MBA|; S.BC.IP.: |A.MD.PIK.| / |S.BC.IP.|; SMHK.: |SM.HK.| / |SMHK.|; AP.: |A.P| / |AP.|

**Recommendation.** Remove the shared variant from the entry that does not own it, then re-run the standardiser regression.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-18 (5 rows)._

## F-19 Recovery is on, but some mapping tasks are marked not restartable

**Severity:** [~] **Medium**

* **Category:** Orchestration  
* **Confidence:** Needs verification  
* **Objects (16):** `wf_customer`, `wf_data_cleansing`, `wf_source_appik`, `wf_source_byond`, `wf_source_exa`, `wf_source_fcos`, `wf_source_hc_asscend`, `wf_source_jfast`, `wf_source_nos_cicil_emas`, `wf_source_nos_gadai`, `wf_source_nos_medina`, `wf_source_nos_migol`, `wf_source_nos_migol_top_up`, `wf_source_nos_prapen`, `wf_source_nos_sla_realtime` ...

**What we found.** In 16 workflows recovery is enabled (enableRecovery=true) and 37 mapping tasks inside them carry allowtaskrestart=false. The two settings pull in opposite directions: the workflow can be recovered, but these tasks are flagged as not to be run again. What the Data Integration Service does with such a task when it recovers the workflow is a product behaviour that the export does not show.

**Evidence.** wf_data_cleansing: 20 task(s), e.g. m_NOS_CLASSIC_PRAPEN; wf_customer: 2 task(s), e.g. m_int_core_banking_sp; wf_source_wise: 2 task(s), e.g. m_wise_clone; wf_source_nos_cicil_emas: 1 task(s), e.g. m_int_nos_classic_cilem; wf_source_nos_gadai: 1 task(s), e.g. m_int_nos_gadai; wf_source_nos_prapen: 1 task(s), e.g. m_int_nos_prapen

**Recommendation.** Decide per task whether it can be repeated safely. If it can, set allowtaskrestart to true. If it cannot (for example it appends rows), keep it false and write down how a failed run is recovered. Test one failure in a non-production domain.

## F-20 Workflows that are not part of any application (cannot be deployed/started by infacmd wfs)

**Severity:** [~] **Medium**

* **Category:** Orchestration  
* **Confidence:** Confirmed in export  
* **Objects (4):** `CopyOf_wf_cust_all_to_ldg`, `CopyOf_wf_ldg_pt_dq_mdm`, `wf_main`, `wf_source_bsi_smart_old`

**What we found.** startWorkflow only works for workflows in a deployed Application. CopyOf_wf_cust_all_to_ldg, CopyOf_wf_ldg_pt_dq_mdm, wf_main, wf_source_bsi_smart_old are in none. CopyOf_wf_ldg_pt_dq_mdm is started by another workflow with infacmd (which only works for a deployed application); check that it is deployed elsewhere. CopyOf_wf_cust_all_to_ldg, wf_main, wf_source_bsi_smart_old are called by no other workflow.

**Evidence.** CopyOf_wf_cust_all_to_ldg, CopyOf_wf_ldg_pt_dq_mdm, wf_main, wf_source_bsi_smart_old

**Recommendation.** Add them to an application or remove them (wf_int_surrounding/wf_hist_surrounding duplicate what wf_source_* + wf_core_banking do).

## F-21 infacmd calls name an application or a workflow that is not in this export

**Severity:** [~] **Medium**

* **Category:** Orchestration  
* **Confidence:** Needs verification  
* **Objects (3):** `wf_main`, `wf_main_independent`, `wf_run_maping`

**What we found.** The variable v_apps_name is set to "App_Main" in wf_main, wf_main_independent; "App_wf_run_maping" in wf_run_maping, which is not an application in this export; 46 command task(s) in those workflows pass it to infacmd -a. wf_clone_dwh_dev is started by name but no workflow of that name is defined here (wf_clone_dwh_dev: wf_main/ct_run_clone_dwh). The export holds these applications: App_Main_Independent, App_Main_Process, App_Recover_Data, App_Rerun_Mapping, App_p_clone_dwh. These names may exist in the target domain under another export or project, and the export cannot show that. If they do not exist there, the command fails when it runs.

**Evidence.** v_apps_name=App_Main; v_apps_name=App_wf_run_maping; -wf wf_clone_dwh_dev

**Recommendation.** Check in the target domain that every application name used in v_apps_name is deployed, and that wf_clone_dwh_dev (or its replacement) exists. If the applications were renamed, update v_apps_name (one place per workflow) and the command text.

## F-22 Early stages have no shared data but still run in sequence

**Severity:** [~] **Medium**

* **Category:** Performance  
* **Confidence:** Needs verification  
* **Objects (4):** `wf_core_banking`, `wf_customer`, `wf_main`, `wf_ref_mdm_dq`

**What we found.** These workflow pairs read and write different tables (ignoring the status, control and dummy tables), but wf_main runs them one after the other: wf_ref_mdm_dq / wf_customer; wf_ref_mdm_dq / wf_core_banking; wf_customer / wf_core_banking. Tables counted exclude TABLE_REFRESH_CONTROL, WORKFLOW_RUNNING_STATUS and the DUMMY_* placeholders. wf_customer reads 2 and writes 0 data table(s) (2 of its 4 mappings only run a stored procedure from the pre/post SQL of a dummy target).

**Evidence.** wf_ref_mdm_dq: reads 25, writes 25 data tables; wf_customer: reads 2, writes 0 data tables; wf_core_banking: reads 7, writes 6 data tables

**Recommendation.** Run them behind one parallel gateway if the stored procedures they call (SP_MAIN_JOB_CORE_BANKING, SP_MAIN_JOB_HIST_CORE_BANKING) do not depend on each other. The procedure bodies are not in the export, so a hidden dependency cannot be excluded: check with the database owner.

## F-23 Pushdown optimisation is set on 10 of 285 mappings and not on the rest

**Severity:** [-] **Low**

* **Category:** Configuration  
* **Confidence:** Needs verification  
* **Objects (10):** `CopyOf_m_cust_all`, `Mapping1`, `m_CORE_BANKING`, `m_cust_all`, `m_cust_all_rec`, `m_cust_all_superif`, `m_rec_core_banking`, `m_rec_wise`, `m_wise_clone`, `m_wise_clone_rec`

**What we found.** The mapping-level optimiser setting pushdownType = source is stored on these mappings only. It includes m_cust_all, the 20-way union that builds CUSTOMER_ALL. Whether it takes effect depends on the optimisation level of the workflow task that runs the mapping, which is -1 on all 509 mapping tasks in the export, and on the product version. The export does not show which.

**Evidence.** m_CORE_BANKING, Mapping1, m_cust_all_rec, m_cust_all_superif, m_rec_core_banking, m_rec_wise, m_wise_clone_rec, CopyOf_m_cust_all, m_cust_all, m_wise_clone

**Recommendation.** Confirm whether pushdown is intended for these mappings. If not, clear it; if it is, document why only these 10 use it.

## F-24 Date written to character column without explicit TO_CHAR (format = session default)

**Severity:** [-] **Low**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export  
* **Objects (1):** `m_ds_ld_loans_deposits_n`

**What we found.** Output text format depends on the session date format (default MM/DD/YYYY HH24:MI:SS here), not on any explicit rule.

**Evidence.** 1 links

**Recommendation.** Use TO_CHAR(date, 'YYYY-MM-DD') or the format the Hub expects.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-24 (1 rows)._

## F-25 Numeric/double port written to character column without explicit conversion

**Severity:** [-] **Low**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export  
* **Objects (106):** `CopyOf_m_int_nos_migol`, `m_cust_all_to_ldg_appik`, `m_cust_all_to_ldg_bsi_smart`, `m_cust_all_to_ldg_byond`, `m_cust_all_to_ldg_core_banking`, `m_cust_all_to_ldg_deposito`, `m_cust_all_to_ldg_exa`, `m_cust_all_to_ldg_hc`, `m_cust_all_to_ldg_jfast`, `m_cust_all_to_ldg_nos`, `m_cust_all_to_ldg_nos_medina`, `m_cust_all_to_ldg_nos_rec`, `m_cust_all_to_ldg_pmbyn`, `m_cust_all_to_ldg_supercif`, `m_cust_all_to_ldg_tabungan` ...

**What we found.** Mostly ROWID_OBJECT (84 of 315): ROWID_OBJECT is char(14) in the Hub, but passes through a double port. A double is exact only up to ~15 digits, so long ROWID values could be altered or formatted in scientific notation.

**Evidence.** 315 links in 106 mappings

**Recommendation.** Declare the port as string(14) (or TO_CHAR) end-to-end.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-25 (315 rows)._

## F-26 Persistent lookup cache on CMX_ORS reference tables

**Severity:** [-] **Low**

* **Category:** Data Mapping  
* **Confidence:** Needs verification (cache refresh)  
* **Objects (32):** `r_indv_jenis_identitas`, `r_indv_jenis_identitas_bo`, `r_indv_jenis_kelamin_bo`, `r_indv_jenis_pekerjaan`, `r_indv_jumlah_sumber_dana`, `r_indv_kabupaten`, `r_indv_kewarganegaraan_bo`, `r_indv_negara`, `r_indv_pekerjaan_bo`, `r_indv_pendidikan`, `r_indv_provinsi`, `r_indv_status_perkawinan`, `r_indv_status_pernikahan_bo`, `r_indv_sumber_dana`, `r_indv_sumber_dana_bo` ...

**What we found.** 32 lookups cache C_BO_* hub tables persistently. After the m_ref_* refresh the cache must be rebuilt or the old reference values continue to be used.

**Evidence.** r_indv_jenis_identitas x1, r_indv_jenis_identitas_bo x1, r_indv_jenis_kelamin_bo x1, r_indv_jenis_pekerjaan x1, r_indv_jumlah_sumber_dana x1, r_indv_kabupaten x1

**Recommendation.** Disable persistence, or make "recache from source" part of wf_ref_mdm_dq.

## F-27 SQL override aliases differ from source port names (positional match is OK, names misleading)

**Severity:** [-] **Low**

* **Category:** Data Mapping  
* **Confidence:** Confirmed in export  
* **Objects (7):** `CopyOf_m_int_nos_prapen`, `Mapping`, `m_CORE_BANKING`, `m_int_bsi_smart`, `m_int_hc_asscend`, `m_int_jfast`, `m_int_nos_prapen`

**What we found.** Position and count match, only the names differ. Works today, but any later re-order will silently mis-map data, and lineage tools show wrong names.

**Evidence.** m_CORE_BANKING/Read_REPL_CORE_BANKING1 | Mapping/Read_BELUM_CAIR_APPEL1 | CopyOf_m_int_nos_prapen/Read_OSUSR_0AD_NOS_APP_DATA_PEMBIAYAAN1 | m_int_nos_prapen/Read_OSUSR_0AD_NOS_APP_DATA_PEMBIAYAAN1 | Mapping/Read_SCMCUSTPHC | m_int_hc_asscend/Read_SCMCUSTPHC | Mapping/Read_DUMMY_TARGET | m_int_bsi_smart/Read_CUSTOMER_BSI_SMART | m_int_jfast/Read_APPL_CUST_BADAN_USAHA

**Recommendation.** Align aliases with the port names; keep the same order.

_Full row-level list: workbook sheet `Findings_Rows`, filter by ID F-27 (9 rows)._

## F-28 Empty dictionary file

**Severity:** [-] **Low**

* **Category:** Data Quality  
* **Confidence:** Confirmed in export  
* **Objects (4):** `Reference_Alamat.dic`, `Reference_Kota_Kabupaten.dic`, `Reference_Provinsi.dic`, `indv_nama_ibu_kandung_lama.dic`

**What we found.** indv_nama_ibu_kandung_lama.dic is 0 bytes and the reference table of the same name is unused.

**Evidence.** Reference_Alamat.dic, Reference_Kota_Kabupaten.dic, Reference_Provinsi.dic, indv_nama_ibu_kandung_lama.dic

**Recommendation.** Delete or populate.

## F-29 Profile descriptions state a rule count that the export does not show

**Severity:** [-] **Low**

* **Category:** Data Quality  
* **Confidence:** Needs verification  
* **Objects (16):** `PRF_APPEL_IKURMA`, `PRF_BSI_SMART`, `PRF_BYOND`, `PRF_CORE_BANKING`, `PRF_EXA`, `PRF_HC_ASSCEND`, `PRF_HC_FCOS`, `PRF_JFAST`, `PRF_NOS_CILEM`, `PRF_NOS_GADAI`, `PRF_NOS_MEDINA`, `PRF_NOS_MIGOL`, `PRF_NOS_MIGOL_TOPUP`, `PRF_NOS_PRAPEN`, `PRF_NOS_SLA_REALTIME` ...

**What we found.** 16 profile descriptions say "608 Rules Applied" (93 audit + 200 regulator for individuals, 100 audit + 215 regulator for non-individuals). Each of these profiles contains 102 rule bindings producing 160 rule outputs. The audit/regulator split is not stored in the export, so the 608 figure cannot be reproduced from the file.

**Evidence.** PRF_WISE: 102 bindings, 160 outputs; description: 608

**Recommendation.** Confirm what the 608 counts (for example one rule per audit or regulator requirement mapped to a column) and either correct the description or add the missing rules.

## F-30 Reference tables defined but referenced by no standardiser or lookup

**Severity:** [-] **Low**

* **Category:** Data Quality  
* **Confidence:** Confirmed in export  
* **Objects (10):** `Reference_Alamat_Gabungan`, `Reference_Cleansing_Custom_String`, `Reference_Consent_Nasabah`, `Reference_Hubungan_Nasabah_Bank_1`, `Reference_Kelompok_Nasabah_1`, `Reference_Kelurahan`, `Reference_Kelurahan_1`, `indv_nama_ibu_kandung_lama`, `reff_jenis_pekerjaan`, `reff_negara`

**What we found.** Reference_Kelurahan(_1) are not used although two kelurahan mapplets (mpl_kel_not_null, mpl_kelurahan_isnull) exist - they presumably match against another table. Reference_Cleansing_Custom_String, reff_jenis_pekerjaan, reff_negara and indv_nama_ibu_kandung_lama are also unused.

**Evidence.** indv_nama_ibu_kandung_lama, reff_jenis_pekerjaan, reff_negara, Reference_Alamat_Gabungan, Reference_Cleansing_Custom_String, Reference_Consent_Nasabah, Reference_Hubungan_Nasabah_Bank_1, Reference_Kelompok_Nasabah_1, Reference_Kelurahan, Reference_Kelurahan_1

**Recommendation.** Confirm they are retired, otherwise wire them in. Remove from the project to reduce import size.

## F-31 20 landing mappings (m_ldg_*) are not run by any workflow, and no stage table feeds them

**Severity:** [-] **Low**

* **Category:** Hygiene  
* **Confidence:** Confirmed in export  
* **Objects (20):** `m_ldg_beneficial_dpst`, `m_ldg_beneficial_pembiayaan`, `m_ldg_beneficial_scif`, `m_ldg_beneficial_tabungan`, `m_ldg_contact_dpst`, `m_ldg_contact_pembiayaan`, `m_ldg_contact_scif`, `m_ldg_contact_tabungan`, `m_ldg_pasangan_dpst`, `m_ldg_pasangan_pembiayaan`, `m_ldg_pasangan_scif`, `m_ldg_pasangan_tabunga`, `m_ldg_pengurus_dpst`, `m_ldg_pengurus_pembiayaan`, `m_ldg_pengurus_scif` ...

**What we found.** The unscheduled mappings are the contact / beneficial / pasangan / pengurus / perusahaan mappings of the deposit, financing, supercif and savings sources. The matching m_cust_all_to_ldg_* mappings for those sources only write the CUSTOMER and SUPERCIF stage tables, so these mappings have nothing to read. They are consistent dead code, not lost data. Two naming oddities: "m_ldg_pasangan_tabunga" (typo) and a tabungan/TABGIRO naming mix.

**Evidence.** m_ldg_beneficial_dpst, m_ldg_beneficial_pembiayaan, m_ldg_beneficial_scif, m_ldg_beneficial_tabungan, m_ldg_contact_dpst, m_ldg_contact_pembiayaan, m_ldg_contact_scif, m_ldg_contact_tabungan, m_ldg_pasangan_dpst, m_ldg_pasangan_pembiayaan ...

**Recommendation.** Delete them, or document that deposit/financing/savings sources are customer + supercif only.

## F-32 289 workflow variables are declared but never read or written

**Severity:** [-] **Low**

* **Category:** Hygiene  
* **Confidence:** Confirmed in export  
* **Objects (39):** `CopyOf_wf_cust_all_to_ldg`, `CopyOf_wf_ldg_pt_dq_mdm`, `wf_core_banking`, `wf_customer`, `wf_data_cleansing`, `wf_ldg_pt_dq_mdm_rec`, `wf_main`, `wf_main_independent`, `wf_main_pll`, `wf_main_pll_cleansing`, `wf_main_pll_customer_all`, `wf_main_pll_ldq_dq_mdm`, `wf_main_pll_run_job_mdm`, `wf_p_clone_account_short`, `wf_p_clone_az_account_n` ...

**What we found.** 289 variables in 39 of 49 workflows are not used in any command, expression, condition, binding or output of the workflow that declares them. Most sit in the wf_main_pll_* and recover workflows, which look like copies of wf_main with its full variable list kept. They do no harm, but they make each workflow harder to read and to compare with its parent.

**Evidence.** wf_ldg_pt_dq_mdm_rec: 56 of 79; wf_main_pll_run_job_mdm: 32 of 37; wf_main_pll_ldq_dq_mdm: 30 of 37; wf_main_pll_customer_all: 28 of 37; wf_main_pll_cleansing: 26 of 37

**Recommendation.** Remove the unused variables when the workflows are next changed.

## F-33 Mappings that no workflow runs (copies / stubs)

**Severity:** [-] **Low**

* **Category:** Hygiene  
* **Confidence:** Confirmed in export  
* **Objects (32):** `CopyOf_m_cust_all`, `CopyOf_m_int_appel_ikurma1`, `CopyOf_m_int_hc_asscend`, `CopyOf_m_int_nos_classic_cilem`, `CopyOf_m_int_nos_migol`, `CopyOf_m_int_nos_prapen`, `CopyOf_m_update_table_refresh_control`, `Mapping`, `Mapping2`, `m_call_sp_archive_customer_hist_delete`, `m_cek_wise_belum_cair`, `m_count_dwh_clone`, `m_cust_all_bkp`, `m_cust_all_bkp_lagi`, `m_cust_all_nvl` ...

**What we found.** CopyOf_m_int_appel_ikurma is an exact copy of m_int_appel_ikurma; M_int_appel_ikurma_2 has no sources/targets; ResourceGetMapping is the REST placeholder.

**Evidence.** CopyOf_m_cust_all, CopyOf_m_int_appel_ikurma1, CopyOf_m_int_hc_asscend, CopyOf_m_int_nos_classic_cilem, CopyOf_m_int_nos_migol, CopyOf_m_int_nos_prapen, CopyOf_m_update_table_refresh_control, Mapping, Mapping, Mapping, Mapping, Mapping, Mapping, Mapping2, m_call_sp_archive_customer_hist_delete, m_cek_wise_belum_cair, m_count_dwh_clone, m_cust_all_bkp, m_cust_all_bkp_lagi, m_cust_all_nvl, m_cust_all_nvl_ASSCEND, m_cust_all_nvl_FCOS, m_cust_all_nvl_asscend_lagi, m_cust_all_nvl_fcos_lagi, m_ds_customer_clone_maxdate, m_ds_customer_master_part_except, m_insert_into_table_wf_status, m_int_appel_ikurma_bak, m_int_bsi_smart_old, m_kab_prov_exa, m_prf_view_customer_360_bak, m_rec_core_banking, m_rec_wise, m_recover_lagi, m_repl_hist_tabungan, m_update_table_refresh_control, m_wise_belum_cair

**Recommendation.** Delete copies and empty stubs; keep one version per mapping.

## F-34 Mapplets that are never instantiated

**Severity:** [-] **Low**

* **Category:** Hygiene  
* **Confidence:** Confirmed in export  
* **Objects (2):** `mpl_alamat_gabungan`, `r_indv_desa_kelurahan`

**What we found.** Unused reusable logic - and mpl_rt_rw contains hard-coded test CIFs.

**Evidence.** mpl_alamat_gabungan, r_indv_desa_kelurahan

**Recommendation.** Remove, or document as reserved.

## F-35 Table definitions imported twice (same name, same connection)

**Severity:** [-] **Low**

* **Category:** Hygiene  
* **Confidence:** Confirmed in export  
* **Objects (55):** `C_BO_BUSINESS_TYPE`, `C_BO_CONTACT_RELATION`, `C_BO_COUNTRY`, `C_BO_DISTRICT`, `C_BO_EDUCATION`, `C_BO_GENDER`, `C_BO_JOBTITLE`, `C_BO_LBUS_TYPE`, `C_BO_LEGAL_TYPE`, `C_BO_MARITAL_STATUS`, `C_BO_POSITION`, `C_BO_PROVINCE`, `C_BO_RANGE_OF_FUND`, `C_BO_SOURCE_OF_FUND`, `HC_ASSCEND` ...

**What we found.** 55 tables exist twice as separate objects. Mappings may point at either copy; edits to one are not reflected in the other.

**Evidence.** C_BO_BUSINESS_TYPE, C_BO_CONTACT_RELATION, C_BO_COUNTRY, C_BO_DISTRICT, C_BO_EDUCATION, C_BO_GENDER, C_BO_JOBTITLE, C_BO_LBUS_TYPE, C_BO_LEGAL_TYPE, C_BO_MARITAL_STATUS ...

**Recommendation.** Consolidate into a single definition and re-point mappings.

## F-36 A command asks for more output than the task captures

**Severity:** [-] **Low**

* **Category:** Orchestration  
* **Confidence:** Needs verification  
* **Objects (1):** `wf_main`

**What we found.** 2 command task(s) keep their output in a workflow variable. wf_main/ct_get_info limits the command to 4000 characters (cut -c1-4000) but the task captures only 1024 (stdOutLength). Anything past the capture limit is dropped before the workflow reads it. The export does not show how long the real output is.

**Evidence.** wf_main/ct_get_info: captures 1024, command allows 4000

**Recommendation.** Raise stdOutLength to at least the length the command can print, or shorten the output in the command. Check that the status text is not cut in a real run.

## F-37 Recovery is not enabled on 16 of 49 workflows

**Severity:** [-] **Low**

* **Category:** Orchestration  
* **Confidence:** Needs verification  
* **Objects (16):** `CopyOf_wf_cust_all_to_ldg`, `CopyOf_wf_ldg_pt_dq_mdm`, `wf_cust_all_to_ldg`, `wf_ldg_pt_dq_mdm`, `wf_ldg_pt_dq_mdm_rec`, `wf_main`, `wf_main_independent`, `wf_profiling`, `wf_recover`, `wf_recover_supercif`, `wf_ref_mdm_dq`, `wf_resume_sch_clone`, `wf_run_job_mdm`, `wf_run_maping`, `wf_source_bsi_smart` ...

**What we found.** enableRecovery is not set on 16 workflows, including wf_main, wf_main_independent, wf_run_maping. 33 workflows have it on and 3 also set auto-recovery. Without recovery, a workflow that fails part-way is started again from the beginning, so the stages that already finished run a second time. Whether that matters depends on how long they take and whether they can be repeated; the export shows neither. Note: wf_main starts its stages with infacmd and waits, so the children could have their own recovery while the parent does not.

**Evidence.** wf_ref_mdm_dq, wf_ldg_pt_dq_mdm_rec, wf_main, wf_main_independent, wf_recover, wf_recover_supercif, wf_resume_sch_clone, wf_run_job_mdm, wf_run_maping, CopyOf_wf_cust_all_to_ldg ...

**Recommendation.** List which workflows are meant to be restarted from the point of failure and turn recovery on for those. Check with the operations team how a failed wf_main run is restarted today.

## F-38 Status is exchanged through log files in hard-coded OS paths

**Severity:** [-] **Low**

* **Category:** Orchestration  
* **Confidence:** Confirmed in export  
* **Objects (1):** `wf_main`

**What we found.** Failure markers are written with echo to /home/infadq_bsi/status_wf and read with head from /app/wf_log. A path change, permission problem or stale file silently changes the branch taken.

**Evidence.** Command tasks ct_failed_*, ct_get_info

**Recommendation.** Write status to the existing WORKFLOW_RUNNING_STATUS table only (m_write_status already does), and drop the file protocol.

## F-39 A profiling mapping holds 36 reference lookups

**Severity:** [-] **Low**

* **Category:** Performance  
* **Confidence:** Needs verification  
* **Objects (1):** `m_prf_view_customer_360_bak`

**What we found.** 1 of 18 profiling mappings (m_prf_*) has lookups into CMX_ORS and staging reference tables (up to 36 in one mapping). The other 17 have none. If more profiling mappings are built from this one, the lookups will be repeated in each. Whether the lookups are cached is not stored in the export (cacheEnabled is not set), so the effect cannot be quantified here.

**Evidence.** m_prf_view_customer_360_bak=36

**Recommendation.** Check the lookup cache setting in Developer for one rule mapplet. Persistent caches (set on most of these lookups) help only when the cache file is kept between runs.

## F-40 Workflow status is read and written by launching a full mapping each time

**Severity:** [-] **Low**

* **Category:** Performance  
* **Confidence:** Needs verification  
* **Objects (1):** `wf_main`

**What we found.** Status is exchanged by starting a Data Integration Service mapping (m_get_wf_status x65, m_write_status x50, m_get_last_update_date x21, m_cek_status_dwh_repl x1, m_get_last_update_date_ms x1). That is 138 launches across all workflows, and 22 of the 23 mapping tasks in wf_main. Each launch includes job start-up, a database connection and a log entry to read or write one row, and they sit on the critical path between stages. The export has no timings, so the cost per launch is unknown.

**Evidence.** m_get_wf_status x65, m_write_status x50, m_get_last_update_date x21, m_cek_status_dwh_repl x1, m_get_last_update_date_ms x1

**Recommendation.** Time one launch of m_get_wf_status. If it is more than a second or two, ask whether a command task that reads the status table (or the exit code of startWorkflow -w, which the workflow already tests in v_exit_code) can replace it. The mapping may be used because it reads the per-mapping result, which the exit code alone may not give.

## F-41 221 of 621 imported table definitions are not used by any mapping

**Severity:** [i] **Info**

* **Category:** Hygiene  
* **Confidence:** Confirmed in export  
* **Objects (50):** `C_BO_ACCOUNT_OFFICER`, `C_BO_BRANCH`, `C_BO_CUSTOMER_RATING`, `C_BO_CUSTOMER_SEGMENT`, `C_BO_CUSTOMER_TITLE1`, `C_BO_CUSTOMER_TITLE2`, `C_BO_CUSTOMER_TYPE`, `C_BO_EMPLOYMENT_STATUS`, `C_BO_FINANCIAL_PURPOSE`, `C_BO_JENIS_PRODUCT_DQ`, `C_BO_LANGUAGE`, `C_BO_MANAGEMENT_BOARD1`, `C_BO_MONTHLY_TRANSACTION`, `C_BO_PORTFOLIO`, `C_BO_RELATION_CODE` ...

**What we found.** Mostly CMX_ORS C_BO_* lookup tables and duplicate definitions.

**Evidence.** See sheet Tables (column Used).

**Recommendation.** Optional clean-up.

---
_MDM_BSI-DOC-08 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
