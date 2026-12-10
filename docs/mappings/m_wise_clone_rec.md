# Mapping `m_wise_clone_rec`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-m_wise_clone_rec |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Process |
| Layer | L1 Source extract (source -> REPL_*) |
| Run by workflow(s) | wf_recover |
| Transformations | 3 |
| Target columns mapped | 12 |
| Max data errors | (default) |
| Parameters | P_UPDATED_AT=19700101132044 |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_TBL_APLIKASI[("Read_TBL_APLIKASI<br/>Source")]
  nWrite_REPL_WISE_CLONE[["Write_REPL_WISE_CLONE<br/>Target"]]
  nExpression --> nWrite_REPL_WISE_CLONE
  nRead_TBL_APLIKASI --> nExpression
  nRead_TBL_APLIKASI --> nWrite_REPL_WISE_CLONE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Read_TBL_APLIKASI | Source | 'TBL_APLIKASI' @ WISE_GRIYA, 11 ports; **SQL override** (SEMI) |
| Write_REPL_WISE_CLONE | Target | 'REPL_WISE_CLONE' @ Stg_Connection; load=Normal; truncate |
| Expression | Expression | 1 output expressions |

## Source SQL overrides

**Read_TBL_APLIKASI** (`TBL_APLIKASI` @ WISE_GRIYA)

```sql
SELECT S.NO_APLIKASI,
 S.DATA,
 S.CREATE_DATE,
 S.UPDATE_DATE,
 S.BRANCH_CODE,
 S.TIPE_CUSTOMER,
 S.NAMA_CUSTOMER,
 S.NO_KTP,
 S.CIF,
 S.JENIS_PRODUK,
 LEAST(nvl(S.UPDATE_DATE,S.CREATE_DATE ) ,nvl( S.CREATE_DATE, S.UPDATE_DATE )) AS Oldest_date
 FROM ILOS.TBL_APLIKASI S
WHERE 
--(S.CREATE_DATE > '2020-01-01' OR S.UPDATE_DATE > '2020-01-01')
FLOW_CODE IN ('LIVE-IMPLAN','LIVE-PENSIUN','LIVE')
AND CIF IS NOT NULL
--AND LEAST(nvl(S.UPDATE_DATE,S.CREATE_DATE ) ,nvl( S.CREATE_DATE, S.UPDATE_DATE ))> TIMESTAMP_FORMAT($P_UPDATED_AT,'YYYYMMDDHH24MISSFF3')
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | PROCESSED_DATE | date/time(29) | 'SYSTIMESTAMP()' |

## Target `REPL_WISE_CLONE`

DB columns: 12, mapped: 12, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| NO_APLIKASI | string(255) | varchar2(255) | TBL_APLIKASI.NO_APLIKASI |  |
| DATA | text(1048576) | clob(1048576) | TBL_APLIKASI.DATA |  |
| CREATE_DATE | date/time(29) | date(19) | TBL_APLIKASI.CREATE_DATE |  |
| UPDATE_DATE | date/time(29) | date(19) | TBL_APLIKASI.UPDATE_DATE |  |
| BRANCH_CODE | string(255) | varchar2(255) | TBL_APLIKASI.BRANCH_CODE |  |
| TIPE_CUSTOMER | string(255) | varchar2(255) | TBL_APLIKASI.TIPE_CUSTOMER |  |
| NAMA_CUSTOMER | string(255) | varchar2(255) | TBL_APLIKASI.NAMA_CUSTOMER |  |
| NO_KTP | string(255) | varchar2(255) | TBL_APLIKASI.NO_KTP |  |
| CIF | string(255) | varchar2(255) | TBL_APLIKASI.CIF |  |
| JENIS_PRODUK | string(255) | varchar2(255) | TBL_APLIKASI.JENIS_PRODUK |  |
| OLDEST_DATE | date/time(29) | date(19) | TBL_APLIKASI.OLDEST_DATE |  |
| PROCESSED_DATE | date/time(29) | timestamp(26) | (constant / system value) | Expression.PROCESSED_DATE = SYSTIMESTAMP() |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-19 | Low | Pushdown optimisation is set on 10 of 285 mappings and not on the rest |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-m_wise_clone_rec | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
