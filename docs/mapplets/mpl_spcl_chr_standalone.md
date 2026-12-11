# Mapplet `mpl_spcl_chr_standalone`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_spcl_chr_standalone |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_DEPOSITO, m_LOAN, m_SUPERCIF, m_TAB_ACCOUNT |
| Inputs | TEMPAT_LAHIR |
| Outputs | TEMPAT_LAHIR |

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
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_TEMPAT_LAHIR | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REPLACESTR(
    1,
    REG_REPLACE(UPPER(TEMPAT_LAHIR), '[!@#$%&*()_?/]', ''),
    'CIF TIDAK DIGUNAKAN',
    ''
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| TEMPAT_LAHIR | (from mapplet input ports) | Expression.O_TEMPAT_LAHIR = REPLACESTR(1,REG_REPLACE(UPPER(TEMPAT_LAHIR),'[!@#$%&*()_?/]',''), 'CIF TIDAK DIGUNAKAN', '') |

---
_MDM_BSI-MPL-mpl_spcl_chr_standalone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
