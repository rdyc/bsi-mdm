# Mapping `m_ds_customer_board`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_ds_customer_board |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S01_Core_Banking |
| Layer | L1 Source extract (core-banking DWH clone) |
| Run by workflow(s) | wf_p_clone_customer_board |
| Transformations | 2 |
| Target columns mapped | 22 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nRead_CUSTOMER_BOARD[("Read_CUSTOMER_BOARD<br/>Source")]
  nWrite_DS_CUSTOMER_BOARD_CLONE[["Write_DS_CUSTOMER_BOARD_CLONE<br/>Target"]]
  nRead_CUSTOMER_BOARD --> nWrite_DS_CUSTOMER_BOARD_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_CUSTOMER_BOARD | Source | `CUSTOMER_BOARD` @ DWH, 41 ports |
| Write_DS_CUSTOMER_BOARD_CLONE | Target | `DS_CUSTOMER_BOARD_CLONE` @ Stg_Connection; load=Normal; truncate |

## Target `DS_CUSTOMER_BOARD_CLONE`

DB columns: 22, mapped: 22, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| BD_NAME | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_NAME |  |
| BD_GENDER | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_GENDER |  |
| BD_POSITION | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_POSITION |  |
| BD_LEG_ID | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_LEG_ID |  |
| BD_ID_EXP_DTE | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_ID_EXP_DTE |  |
| BD_TAX_NO | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_TAX_NO |  |
| BD_ADDRESS | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_ADDRESS |  |
| BD_TOWN_CNTRY | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_TOWN_CNTRY |  |
| BD_COUNTRY | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_COUNTRY |  |
| BD_DISTRICT_CD | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_DISTRICT_CD |  |
| BD_RES_COUNTRY | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_RES_COUNTRY |  |
| BD_TELP | string(255) | varchar2(255) | CUSTOMER_BOARD.BD_TELP |  |
| AML_POB | string(255) | varchar2(255) | CUSTOMER_BOARD.AML_POB |  |
| AML_DOB | string(255) | varchar2(255) | CUSTOMER_BOARD.AML_DOB |  |
| AML_WNI_WNA | string(255) | varchar2(255) | CUSTOMER_BOARD.AML_WNI_WNA |  |
| AML_LEGAL_TYPE | string(255) | varchar2(255) | CUSTOMER_BOARD.AML_LEGAL_TYPE |  |
| AML_PROVINCE | string(255) | varchar2(255) | CUSTOMER_BOARD.AML_PROVINCE |  |
| CIF | string(255) | varchar2(255) | CUSTOMER_BOARD.CIF_NO |  |
| AS_OF_DT | string(255) | varchar2(255) | CUSTOMER_BOARD.AS_OF_DT |  |
| DATE_TIME | string(255) | varchar2(255) | CUSTOMER_BOARD.DATE_TIME |  |
| OW_LEG_ID | string(255) | varchar2(255) | CUSTOMER_BOARD.OW_LEG_ID |  |
| OW_NAME | string(255) | varchar2(255) | CUSTOMER_BOARD.OW_NAME |  |

---
_MDM_BSI-MAP-m_ds_customer_board | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
