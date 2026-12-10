# Mapping `m_get_wf_status`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_get_wf_status |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | C Control / status |
| Run by workflow(s) | wf_main, wf_main_independent, wf_main_pll, wf_main_pll_cleansing, wf_main_pll_customer_all, wf_main_pll_ldq_dq_mdm, wf_repl_surrounding, wf_source_customer |
| Transformations | 3 |
| Target columns mapped | 1 |
| Max data errors | (default) |
| Parameters | P_WF_NAME=wf_cust_all_to_ldg, p_workflow_name=wf_source_exa, p_mapping_name=m_int_exa |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_V_WORKFLOW_STATUS[("Read_V_WORKFLOW_STATUS<br/>Source")]
  nWrite_DUMMY_TARGET[["Write_DUMMY_TARGET<br/>Target"]]
  nExpression --> nWrite_DUMMY_TARGET
  nRead_V_WORKFLOW_STATUS --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_V_WORKFLOW_STATUS | Source | 'V_WORKFLOW_STATUS' @ Stg_Connection, 2 ports; **SQL override** (SEMI) |
| Write_DUMMY_TARGET | Target | 'DUMMY_TARGET' @ Stg_Connection; load=Normal; truncate; preSQL 'CALL SP_REPL_SURROUNDING_STATUS ('$p_workflow_name','$p_mapping_name', 'COMPLETE...' |
| Expression | Expression | 0 output expressions |

## Source SQL overrides

**Read_V_WORKFLOW_STATUS** (`V_WORKFLOW_STATUS` @ Stg_Connection)

```sql
SELECT WF_NAME,
 CASE WHEN COUNT(CASE WHEN SUBSTR(STATUS_MAPPING,1,7)<>'SUCCESS' THEN 1 END)>0 THEN 'FAILED'
 ELSE 'SUCCESS' END AS FINAL_WF_STATUS
FROM V_WORKFLOW_STATUS
WHERE wf_name='$P_WF_NAME'
GROUP BY WF_NAME
```


## Target `DUMMY_TARGET`

DB columns: 2, mapped: 1, primary key: **none defined**

**Unmapped DB columns:** Field1

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| Field2 | string(255) | nvarchar2(255) | V_WORKFLOW_STATUS.WF_NAME |  |

---
_MDM_BSI-MAP-m_get_wf_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
