# Workflow `wf_resume_sch_clone`

> One workflow: tasks, variables and sequence flows.

| Field | Value |
|---|---|
| Document | MDM_BSI-WF-wf_resume_sch_clone |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| In application(s) | App_Main_Process |
| Tasks | Start 1, End 1, ParallelAndGateway 1, ExclusiveGateway 1, Command 8 |
| Sequence flows | 18 |

## Workflow settings

| Setting | Value |
|---|---|
| Recovery (enableRecovery) | (not set) |
| Auto-recovery (enableAutoRecovery) | (not set) |
| Log level | INFO |
| First task | Start_Event |
| Variables / parameters | 2 / 0 |

## Flow

```mermaid
flowchart TD
  nStart_Event(("Start_Event"))
  nEnd_Event(("End_Event"))
  nInclusive_Gateway{{"Inclusive_Gateway"}}
  nExclusive_Gateway{"Exclusive_Gateway"}
  nct_resume_sch_clone_p_account_short["ct_resume_sch_clone_p_account_short"]
  nct_resume_sch_clone_p_az_account_n["ct_resume_sch_clone_p_az_account_n"]
  nct_resume_sch_clone_p_cif_dup["ct_resume_sch_clone_p_cif_dup"]
  nct_resume_sch_clone_p_customer["ct_resume_sch_clone_p_customer"]
  nct_resume_sch_clone_p_customer_ben_owner["ct_resume_sch_clone_p_customer_ben_owner"]
  nct_resume_sch_clone_p_customer_board["ct_resume_sch_clone_p_customer_board"]
  nct_resume_sch_clone_p_customer_partner["ct_resume_sch_clone_p_customer_partner"]
  nct_resume_sch_clone_p_ld_loans_deposits_n["ct_resume_sch_clone_p_ld_loans_deposits_n"]
  nStart_Event --> nInclusive_Gateway
  nInclusive_Gateway -->|default| nct_resume_sch_clone_p_account_short
  nInclusive_Gateway --> nct_resume_sch_clone_p_az_account_n
  nInclusive_Gateway --> nct_resume_sch_clone_p_cif_dup
  nInclusive_Gateway --> nct_resume_sch_clone_p_customer
  nInclusive_Gateway --> nct_resume_sch_clone_p_customer_ben_owner
  nInclusive_Gateway --> nct_resume_sch_clone_p_customer_board
  nInclusive_Gateway --> nct_resume_sch_clone_p_customer_partner
  nInclusive_Gateway --> nct_resume_sch_clone_p_ld_loans_deposits_n
  nExclusive_Gateway --> nEnd_Event
  nct_resume_sch_clone_p_account_short --> nExclusive_Gateway
  nct_resume_sch_clone_p_az_account_n --> nExclusive_Gateway
  nct_resume_sch_clone_p_cif_dup --> nExclusive_Gateway
  nct_resume_sch_clone_p_customer --> nExclusive_Gateway
  nct_resume_sch_clone_p_customer_ben_owner --> nExclusive_Gateway
  nct_resume_sch_clone_p_customer_board --> nExclusive_Gateway
  nct_resume_sch_clone_p_customer_partner --> nExclusive_Gateway
  nct_resume_sch_clone_p_ld_loans_deposits_n --> nExclusive_Gateway
```

## Variables

| Name | Type | Initial value |
|---|---|---|
| v_user | string | Administrator |
| v_domain_name | string | INFA_BSI_PROD |

## Tasks

| Task | Type | Detail |
|---|---|---|
| Start_Event | Start |  |
| End_Event | End |  |
| Inclusive_Gateway | ParallelAndGateway |  |
| Exclusive_Gateway | ExclusiveGateway |  |
| ct_resume_sch_clone_p_account_short | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_account_short` |
| ct_resume_sch_clone_p_az_account_n | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_az_account_n` |
| ct_resume_sch_clone_p_cif_dup | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_cif_dup` |
| ct_resume_sch_clone_p_customer | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_customer` |
| ct_resume_sch_clone_p_customer_ben_owner | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_customer_ben_owner` |
| ct_resume_sch_clone_p_customer_board | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_customer_board` |
| ct_resume_sch_clone_p_customer_partner | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_customer_partner` |
| ct_resume_sch_clone_p_ld_loans_deposits_n | Command | `source ~/.bash_profile;$INFA_HOME/isp/bin/infacmd.sh sch ResumeSchedule -dn ${var:v_domain_name} -un ${var:v_user} -scn sch_clone_p_ld_loans_deposits_n` |

## Task settings

Settings stored on each task: how the task ends, whether it may be restarted, the session settings of mapping tasks and the settings of command tasks.

| Task | Setting | Value |
|---|---|---|
| (all 8 command tasks) | Command settings | stdErrorLength=1024; stdOutLength=1024; workingDirectory=(empty) |

## Parameter and variable bindings

What each task receives (input) and where it stores its results (output). A password variable is shown by name only.

| Task | Direction | Name | Value / target | Kind |
|---|---|---|---|---|
| ct_resume_sch_clone_p_account_short and 42 more | input | v_user | ${var:v_user} | Variable |
| ct_resume_sch_clone_p_account_short and 34 more | input | v_domain_name | ${var:v_domain_name} | Variable |

## Sequence flows

| From | To | Condition | Default |
|---|---|---|---|
| Start_Event | Inclusive_Gateway |  |  |
| Inclusive_Gateway | ct_resume_sch_clone_p_account_short |  | yes |
| Inclusive_Gateway | ct_resume_sch_clone_p_az_account_n |  |  |
| Inclusive_Gateway | ct_resume_sch_clone_p_cif_dup |  |  |
| Inclusive_Gateway | ct_resume_sch_clone_p_customer |  |  |
| Inclusive_Gateway | ct_resume_sch_clone_p_customer_ben_owner |  |  |
| Inclusive_Gateway | ct_resume_sch_clone_p_customer_board |  |  |
| Inclusive_Gateway | ct_resume_sch_clone_p_customer_partner |  |  |
| Inclusive_Gateway | ct_resume_sch_clone_p_ld_loans_deposits_n |  |  |
| Exclusive_Gateway | End_Event |  |  |
| ct_resume_sch_clone_p_account_short | Exclusive_Gateway |  |  |
| ct_resume_sch_clone_p_az_account_n | Exclusive_Gateway |  |  |
| ct_resume_sch_clone_p_cif_dup | Exclusive_Gateway |  |  |
| ct_resume_sch_clone_p_customer | Exclusive_Gateway |  |  |
| ct_resume_sch_clone_p_customer_ben_owner | Exclusive_Gateway |  |  |
| ct_resume_sch_clone_p_customer_board | Exclusive_Gateway |  |  |
| ct_resume_sch_clone_p_customer_partner | Exclusive_Gateway |  |  |
| ct_resume_sch_clone_p_ld_loans_deposits_n | Exclusive_Gateway |  |  |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-37 | Low | Recovery is not enabled on 16 of 49 workflows |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-WF-wf_resume_sch_clone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
