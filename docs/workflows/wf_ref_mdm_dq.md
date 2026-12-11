# Workflow `wf_ref_mdm_dq`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_ref_mdm_dq |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | Data_Reference |
| In application(s) | App_Main_Process |
| Tasks | Start 1, End 1, ParallelAndGateway 1, Mapping 26, ExclusiveGateway 1, Assignment 1 |
| Sequence flows | 54 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | (not set) |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 25 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nm_ref_province[["m_ref_province"]]
  nm_ref_district[["m_ref_district"]]
  nm_ref_business_type[["m_ref_business_type"]]
  nm_ref_contact_relation[["m_ref_contact_relation"]]
  nm_ref_country[["m_ref_country"]]
  nm_ref_economy_sector[["m_ref_economy_sector"]]
  nm_ref_education[["m_ref_education"]]
  nm_ref_gender[["m_ref_gender"]]
  nm_ref_jobtitle[["m_ref_jobtitle"]]
  nm_ref_lbus_type[["m_ref_lbus_type"]]
  nm_ref_legal_type[["m_ref_legal_type"]]
  nm_ref_position[["m_ref_position"]]
  nm_ref_range_of_fund[["m_ref_range_of_fund"]]
  nExclusive_Gateway{"Exclusive_Gateway"}
  nm_jenis_product[["m_jenis_product"]]
  nm_ref_customer_approve[["m_ref_customer_approve"]]
  nm_ref_employer_business[["m_ref_employer_business"]]
  nm_ref_guarantor_code[["m_ref_guarantor_code"]]
  nm_ref_religion[["m_ref_religion"]]
  nm_ref_risk_level[["m_ref_risk_level"]]
  nm_ref_sector[["m_ref_sector"]]
  nm_ref_sub_district[["m_ref_sub_district"]]
  nm_ref_source_of_fund[["m_ref_source_of_fund"]]
  nm_ref_marital_status[["m_ref_marital_status"]]
  nat_get_status("at_get_status")
  nm_write_status[["m_write_status"]]
  nm_ref_sid_relation_bank[["m_ref_sid_relation_bank"]]
  nm_ref_management_board[["m_ref_management_board"]]
  nStart_Event --> nInclusive_Gateway
  nInclusive_Gateway -->|default| nm_ref_business_type
  nInclusive_Gateway --> nm_ref_contact_relation
  nInclusive_Gateway --> nm_ref_country
  nInclusive_Gateway --> nm_ref_district
  nInclusive_Gateway --> nm_ref_economy_sector
  nInclusive_Gateway --> nm_ref_education
  nInclusive_Gateway --> nm_ref_gender
  nInclusive_Gateway --> nm_ref_jobtitle
  nInclusive_Gateway --> nm_ref_lbus_type
  nInclusive_Gateway --> nm_ref_legal_type
  nInclusive_Gateway --> nm_ref_position
  nInclusive_Gateway --> nm_ref_province
  nInclusive_Gateway --> nm_ref_range_of_fund
  nInclusive_Gateway --> nm_jenis_product
  nInclusive_Gateway --> nm_ref_customer_approve
  nInclusive_Gateway --> nm_ref_sub_district
  nInclusive_Gateway --> nm_ref_employer_business
  nInclusive_Gateway --> nm_ref_sector
  nInclusive_Gateway --> nm_ref_risk_level
  nInclusive_Gateway --> nm_ref_religion
  nInclusive_Gateway --> nm_ref_guarantor_code
  nInclusive_Gateway --> nm_ref_marital_status
  nInclusive_Gateway --> nm_ref_source_of_fund
  nInclusive_Gateway --> nm_ref_sid_relation_bank
  nInclusive_Gateway --> nm_ref_management_board
  nm_ref_province --> nExclusive_Gateway
  nm_ref_district --> nExclusive_Gateway
  nm_ref_business_type --> nExclusive_Gateway
  nm_ref_contact_relation --> nExclusive_Gateway
  nm_ref_country --> nExclusive_Gateway
  nm_ref_economy_sector --> nExclusive_Gateway
  nm_ref_education --> nExclusive_Gateway
  nm_ref_gender --> nExclusive_Gateway
  nm_ref_jobtitle --> nExclusive_Gateway
  nm_ref_lbus_type --> nExclusive_Gateway
  nm_ref_legal_type --> nExclusive_Gateway
  nm_ref_position --> nExclusive_Gateway
  nm_ref_range_of_fund --> nExclusive_Gateway
  nExclusive_Gateway --> nat_get_status
  nm_jenis_product --> nExclusive_Gateway
  nm_ref_customer_approve --> nExclusive_Gateway
  nm_ref_employer_business --> nExclusive_Gateway
  nm_ref_guarantor_code --> nExclusive_Gateway
  nm_ref_religion --> nExclusive_Gateway
  nm_ref_risk_level --> nExclusive_Gateway
  nm_ref_sector --> nExclusive_Gateway
  nm_ref_sub_district --> nExclusive_Gateway
  nm_ref_source_of_fund --> nExclusive_Gateway
  nm_ref_marital_status --> nExclusive_Gateway
  nat_get_status --> nm_write_status
  nm_write_status --> nEnd_Event
  nm_ref_sid_relation_bank --> nExclusive_Gateway
  nm_ref_management_board --> nExclusive_Gateway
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
| v_status | string | Please enter default value |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| Inclusive_Gateway | ParallelAndGateway |  |
| m_ref_province | Mapping | runs mapping `m_ref_province` |
| m_ref_district | Mapping | runs mapping `m_ref_district` |
| m_ref_business_type | Mapping | runs mapping `m_ref_business_type` |
| m_ref_contact_relation | Mapping | runs mapping `m_ref_contact_relation` |
| m_ref_country | Mapping | runs mapping `m_ref_country` |
| m_ref_economy_sector | Mapping | runs mapping `m_ref_economy_sector` |
| m_ref_education | Mapping | runs mapping `m_ref_education` |
| m_ref_gender | Mapping | runs mapping `m_ref_gender` |
| m_ref_jobtitle | Mapping | runs mapping `m_ref_jobtitle` |
| m_ref_lbus_type | Mapping | runs mapping `m_ref_lbus_type` |
| m_ref_legal_type | Mapping | runs mapping `m_ref_legal_type` |
| m_ref_position | Mapping | runs mapping `m_ref_position` |
| m_ref_range_of_fund | Mapping | runs mapping `m_ref_range_of_fund` |
| Exclusive_Gateway | ExclusiveGateway |  |
| m_jenis_product | Mapping | runs mapping `m_jenis_product` |
| m_ref_customer_approve | Mapping | runs mapping `m_ref_customer_approve` |
| m_ref_employer_business | Mapping | runs mapping `m_ref_employer_business` |
| m_ref_guarantor_code | Mapping | runs mapping `m_ref_guarantor_code` |
| m_ref_religion | Mapping | runs mapping `m_ref_religion` |
| m_ref_risk_level | Mapping | runs mapping `m_ref_risk_level` |
| m_ref_sector | Mapping | runs mapping `m_ref_sector` |
| m_ref_sub_district | Mapping | runs mapping `m_ref_sub_district` |
| m_ref_source_of_fund | Mapping | runs mapping `m_ref_source_of_fund` |
| m_ref_marital_status | Mapping | runs mapping `m_ref_marital_status` |
| at_get_status | Assignment | see **E1** below |
| m_write_status | Mapping | runs mapping `m_write_status` |
| m_ref_sid_relation_bank | Mapping | runs mapping `m_ref_sid_relation_bank` |
| m_ref_management_board | Mapping | runs mapping `m_ref_management_board` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
DECODE(
    $var:v_status_1,
    0,
    'm_ref_marital_status FAILED',
    'm_ref_marital_status SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_2,
    0,
    'm_ref_source_of_fund FAILED',
    'm_ref_source_of_fund SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_3,
    0,
    'm_ref_sub_district FAILED',
    'm_ref_sub_district SUCCESS'
)
|| ';'
|| DECODE($var:v_status_4, 0, 'm_ref_sector FAILED', 'm_ref_sector SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_5,
    0,
    'm_ref_risk_level FAILED',
    'm_ref_risk_level SUCCESS'
)
|| ';'
|| DECODE($var:v_status_6, 0, 'm_ref_religion FAILED', 'm_ref_religion SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_7,
    0,
    'm_ref_guarantor_code FAILED',
    'm_ref_guarantor_code SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_8,
    0,
    'm_ref_employer_business FAILED',
    'm_ref_employer_business SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_9,
    0,
    'm_ref_customer_approve FAILED',
    'm_ref_customer_approve SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_10,
    0,
    'm_jenis_product FAILED',
    'm_jenis_product SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_11,
    0,
    'm_ref_range_of_fund FAILED',
    'm_ref_range_of_fund SUCCESS'
)
|| ';'
|| DECODE($var:v_status_12, 0, 'm_ref_position FAILED', 'm_ref_position SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_13,
    0,
    'm_ref_legal_type FAILED',
    'm_ref_legal_type SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_14,
    0,
    'm_ref_lbus_type FAILED',
    'm_ref_lbus_type SUCCESS'
)
|| ';'
|| DECODE($var:v_status_15, 0, 'm_ref_jobtitle FAILED', 'm_ref_jobtitle SUCCESS')
|| ';'
|| DECODE($var:v_status_16, 0, 'm_ref_gender FAILED', 'm_ref_gender SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_17,
    0,
    'm_ref_education FAILED',
    'm_ref_education SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_18,
    0,
    'm_ref_economy_sector FAILED',
    'm_ref_economy_sector SUCCESS'
)
|| ';'
|| DECODE($var:v_status_19, 0, 'm_ref_country FAILED', 'm_ref_country SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_20,
    0,
    'm_ref_contact_relation FAILED',
    'm_ref_contact_relation SUCCESS'
)
|| ';'
|| DECODE(
    $var:v_status_21,
    0,
    'm_ref_business_type FAILED',
    'm_ref_business_type SUCCESS'
)
|| ';'
|| DECODE($var:v_status_22, 0, 'm_ref_district FAILED', 'm_ref_district SUCCESS')
|| ';'
|| DECODE($var:v_status_23, 0, 'm_ref_province FAILED', 'm_ref_province SUCCESS')
|| ';'
|| DECODE(
    $var:v_status_24,
    0,
    'm_ref_sid_relation_bank FAILED',
    'm_ref_sid_relation_bank SUCCESS'
)
```


## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 26 mapping tasks) | Session settings | dateFormat=MM/DD/YYYY HH24:MI:SS; highPrecisionEnabled=true; optimizationLevel=-1; overrideTracingLevel=normal; sessionLogSaveRunCount=1; sessionLogSaveType=TIMESTAMP; sortOrder=binary |
| (all 26 mapping tasks) | Empty session boxes | clusterIdentifier, javaClasspath, sessionLogFileDirectory(receiving) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| m_ref_province and 25 more | input | sessionLogFileDirectory | ${par:LogDir} | Parameter |
| m_ref_province | output | taskStatus | v_status_23 | taskStatus |
| m_ref_district | output | taskStatus | v_status_22 | taskStatus |
| m_ref_business_type | output | taskStatus | v_status_21 | taskStatus |
| m_ref_contact_relation | output | taskStatus | v_status_20 | taskStatus |
| m_ref_country | output | taskStatus | v_status_19 | taskStatus |
| m_ref_economy_sector | output | taskStatus | v_status_18 | taskStatus |
| m_ref_education | output | taskStatus | v_status_17 | taskStatus |
| m_ref_gender | output | taskStatus | v_status_16 | taskStatus |
| m_ref_jobtitle | output | taskStatus | v_status_15 | taskStatus |
| m_ref_lbus_type | output | taskStatus | v_status_14 | taskStatus |
| m_ref_legal_type | output | taskStatus | v_status_13 | taskStatus |
| m_ref_position | output | taskStatus | v_status_12 | taskStatus |
| m_ref_range_of_fund | output | taskStatus | v_status_11 | taskStatus |
| m_jenis_product | output | taskStatus | v_status_10 | taskStatus |
| m_ref_customer_approve | output | taskStatus | v_status_9 | taskStatus |
| m_ref_employer_business | output | taskStatus | v_status_8 | taskStatus |
| m_ref_guarantor_code | output | taskStatus | v_status_7 | taskStatus |
| m_ref_religion | output | taskStatus | v_status_6 | taskStatus |
| m_ref_risk_level | output | taskStatus | v_status_5 | taskStatus |
| m_ref_sector | output | taskStatus | v_status_4 | taskStatus |
| m_ref_sub_district | output | taskStatus | v_status_3 | taskStatus |
| m_ref_source_of_fund | output | taskStatus | v_status_2 | taskStatus |
| m_ref_marital_status | output | taskStatus | v_status_1 | taskStatus |
| at_get_status | output | ExpressionName | v_status | expression |
| m_write_status | input | p_id | ${var:seedContainer/WF_SYS_InstanceID} | Variable |
| m_write_status | input | p_workflow_name | ${var:seedContainer/WF_SYS_WorkflowName} | Variable |
| m_write_status | input | p_start_date | ${var:seedContainer/WF_SYS_StartTime} | Variable |
| m_write_status | input | p_status | ${var:v_status} | Variable |
| m_ref_sid_relation_bank | output | taskStatus | v_status_24 | taskStatus |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| Inclusive_Gateway | m_ref_business_type |  | yes |
| Inclusive_Gateway | m_ref_contact_relation |  |  |
| Inclusive_Gateway | m_ref_country |  |  |
| Inclusive_Gateway | m_ref_district |  |  |
| Inclusive_Gateway | m_ref_economy_sector |  |  |
| Inclusive_Gateway | m_ref_education |  |  |
| Inclusive_Gateway | m_ref_gender |  |  |
| Inclusive_Gateway | m_ref_jobtitle |  |  |
| Inclusive_Gateway | m_ref_lbus_type |  |  |
| Inclusive_Gateway | m_ref_legal_type |  |  |
| Inclusive_Gateway | m_ref_position |  |  |
| Inclusive_Gateway | m_ref_province |  |  |
| Inclusive_Gateway | m_ref_range_of_fund |  |  |
| Inclusive_Gateway | m_jenis_product |  |  |
| Inclusive_Gateway | m_ref_customer_approve |  |  |
| Inclusive_Gateway | m_ref_sub_district |  |  |
| Inclusive_Gateway | m_ref_employer_business |  |  |
| Inclusive_Gateway | m_ref_sector |  |  |
| Inclusive_Gateway | m_ref_risk_level |  |  |
| Inclusive_Gateway | m_ref_religion |  |  |
| Inclusive_Gateway | m_ref_guarantor_code |  |  |
| Inclusive_Gateway | m_ref_marital_status |  |  |
| Inclusive_Gateway | m_ref_source_of_fund |  |  |
| Inclusive_Gateway | m_ref_sid_relation_bank |  |  |
| Inclusive_Gateway | m_ref_management_board |  |  |
| m_ref_province | Exclusive_Gateway |  |  |
| m_ref_district | Exclusive_Gateway |  |  |
| m_ref_business_type | Exclusive_Gateway |  |  |
| m_ref_contact_relation | Exclusive_Gateway |  |  |
| m_ref_country | Exclusive_Gateway |  |  |
| m_ref_economy_sector | Exclusive_Gateway |  |  |
| m_ref_education | Exclusive_Gateway |  |  |
| m_ref_gender | Exclusive_Gateway |  |  |
| m_ref_jobtitle | Exclusive_Gateway |  |  |
| m_ref_lbus_type | Exclusive_Gateway |  |  |
| m_ref_legal_type | Exclusive_Gateway |  |  |
| m_ref_position | Exclusive_Gateway |  |  |
| m_ref_range_of_fund | Exclusive_Gateway |  |  |
| Exclusive_Gateway | at_get_status |  |  |
| m_jenis_product | Exclusive_Gateway |  |  |
| m_ref_customer_approve | Exclusive_Gateway |  |  |
| m_ref_employer_business | Exclusive_Gateway |  |  |
| m_ref_guarantor_code | Exclusive_Gateway |  |  |
| m_ref_religion | Exclusive_Gateway |  |  |
| m_ref_risk_level | Exclusive_Gateway |  |  |
| m_ref_sector | Exclusive_Gateway |  |  |
| m_ref_sub_district | Exclusive_Gateway |  |  |
| m_ref_source_of_fund | Exclusive_Gateway |  |  |
| m_ref_marital_status | Exclusive_Gateway |  |  |
| at_get_status | m_write_status |  |  |
| m_write_status | End_Event |  |  |
| m_ref_sid_relation_bank | Exclusive_Gateway |  |  |
| m_ref_management_board | Exclusive_Gateway |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-22 | Medium | Early stages have no shared data but still run in sequence |
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_ref_mdm_dq | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
