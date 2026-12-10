# Mapping `m_jenis_product`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_jenis_product |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | Data_Reference |
| Layer | L0 Reference copy (CMX_ORS -> *_DQ) |
| Run by workflow(s) | wf_ref_mdm_dq |
| Transformations | 4 |
| Target columns mapped | 2 |
| Max data errors | 1 |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nFilter["Filter<br/>Filter"]
  nRead_C_BO_JENIS_PRODUK[("Read_C_BO_JENIS_PRODUK<br/>Source")]
  nWrite_C_BO_JENIS_PRODUCT[["Write_C_BO_JENIS_PRODUCT<br/>Target"]]
  nExpression --> nWrite_C_BO_JENIS_PRODUCT
  nFilter --> nExpression
  nRead_C_BO_JENIS_PRODUK --> nFilter
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_C_BO_JENIS_PRODUK | Source | 'C_BO_JENIS_PRODUK' @ CMX_ORS, 16 ports; filter '"C_BO_JENIS_PRODUK"."HUB_STATE_IND" = 1' |
| Write_C_BO_JENIS_PRODUCT | Target | 'C_BO_JENIS_PRODUCT' @ Stg_Connection; load=Normal; truncate |
| Filter | Filter | 'IS_NUMBER(KODE_DESKRIPSI)=1' |
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | O_KODE_DESKRIPSI | integer(10) | 'TO_INTEGER(KODE_DESKRIPSI)' |

## Target `C_BO_JENIS_PRODUCT`

DB columns: 2, mapped: 2, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| KODE_DESKRIPSI | decimal(38) | number(p,s)(38) | C_BO_JENIS_PRODUK.KODE_DESKRIPSI | Expression.O_KODE_DESKRIPSI = TO_INTEGER(KODE_DESKRIPSI); FILTER IS_NUMBER(KODE_DESKRIPSI)=1 |
| DESKRIPSI | string(50) | varchar2(50) | C_BO_JENIS_PRODUK.DESKRIPSI | FILTER IS_NUMBER(KODE_DESKRIPSI)=1 |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-11 | Medium | Source precision larger than target column precision (possible truncation) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_jenis_product | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
