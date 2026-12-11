# Mapplet `mpl_fraction_time`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_fraction_time |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | S09_HC_Asscend |
| Used by | CopyOf_m_int_hc_asscend, m_int_hc_asscend |
| Inputs | Time |
| Outputs | o_date |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 3 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Time | `Time` |
| Expression | Time_Int | `to_bigint(Time)` |
| Expression | o_date | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
ADD_TO_DATE(
    TO_DATE('1970-01-01 00:00:00', 'YYYY-MM-DD HH24:MI:SS'),
    'SS',
    Time_Int
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| o_date | (from mapplet input ports) | Expression.o_date = ADD_TO_DATE(TO_DATE('1970-01-01 00:00:00','YYYY-MM-DD HH24:MI:SS'),'SS',Time_Int) |

---
_MDM_BSI-MPL-mpl_fraction_time | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
