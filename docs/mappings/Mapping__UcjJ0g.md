# Mapping `Mapping`

> Column-level specification of one mapping: flow, transformations, SQL and column mapping.

| Field | Value |
|---|---|
| Document | MDM_BSI-MAP-Mapping__UcjJ0g |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_Landing |
| Layer | X Other |
| Run by workflow(s) | **none** |
| Transformations | 4 |
| Target columns mapped | 2 |
| Max data errors | (default) |
| Parameters | - |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nRead_BELUM_CAIR_APPEL[("Read_BELUM_CAIR_APPEL<br/>Source")]
  nWrite_BELUM_CAIR_APPEL_CMX[["Write_BELUM_CAIR_APPEL_CMX<br/>Target"]]
  nExpression --> nWrite_BELUM_CAIR_APPEL_CMX
  nRead_BELUM_CAIR_APPEL --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Read_BELUM_CAIR_APPEL | Source | `BELUM_CAIR_APPEL` @ Stg_Connection, 1 ports |
| Write_BELUM_CAIR_APPEL_CMX | Target | `BELUM_CAIR_APPEL_CMX` @ CMX_ORS; load=Normal |
| Read_BELUM_CAIR_APPEL1 | Source | `BELUM_CAIR_APPEL` @ Stg_Connection, 1 ports; **SQL override** (SEMI) |

## Source SQL overrides

**Read_BELUM_CAIR_APPEL1** (`BELUM_CAIR_APPEL` @ Stg_Connection)

```sql
SELECT MAINCUS FROM C_LDG_CUSTOMER_SCIF_STG
```


## Expressions

| Transformation | Port | Type | Expression |
|---|---|---|---|
| Expression | SRC_SYSTEM | string(255) | `'IKURMA APPEL'` |

## Target `BELUM_CAIR_APPEL_CMX`

DB columns: 2, mapped: 2, primary key: **none defined**

### Column mapping

| Target column | Port type | DB type(len) | Source column(s) | Rule / logic |
|---|---|---|---|---|
| CIF | string(255) | nvarchar2(255) | BELUM_CAIR_APPEL.CIF |  |
| SRC_SYSTEM | string(255) | nvarchar2(255) | (constant / system value) | Expression.SRC_SYSTEM = 'IKURMA APPEL' |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-27 | Low | SQL override aliases differ from source port names (positional match is OK, names misleading) |
| F-33 | Low | Mappings that no workflow runs (copies / stubs) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MAP-Mapping__UcjJ0g | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
