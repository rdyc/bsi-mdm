# Mapplet `mpl_nama_pengurus`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nama_pengurus |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_cust_all_nvl, m_cust_all_nvl_asscend_lagi, m_cust_all_nvl_fcos_lagi |
| Inputs | NAMA_PENGURUS |
| Outputs | NAMA_PENGURUS |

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
| Expression | Expression | 2 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | NAMA_PENGURUS | `NAMA_PENGURUS` |
| Expression | O_NAMA_PENGURUS | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REPLACESTR(
    1,
    REG_REPLACE(UPPER(NAMA_PENGURUS), '[\r\n\t\!@#$%&*()?/""]', ''),
    '�',
    ''
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NAMA_PENGURUS | (from mapplet input ports) | Expression.O_NAMA_PENGURUS = REPLACESTR(1,REG_REPLACE(UPPER(NAMA_PENGURUS),'[\r\n\t\!@#$%&*()?/""]',''), '�', ''); Expression.NAMA_PENGURUS = NAMA_PENGURUS |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_nama_pengurus | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
