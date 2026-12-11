# Mapplet `mpl_nomor_identitas_standalone`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nomor_identitas_standalone |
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
| Inputs | NOMOR_IDENTITAS |
| Outputs | NOMOR_IDENTITAS |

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
| Expression | O_NOMOR_IDENTITAS | `REG_REPLACE(NOMOR_IDENTITAS,'[^0-9]','')` |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NOMOR_IDENTITAS | (from mapplet input ports) | Expression.O_NOMOR_IDENTITAS = REG_REPLACE(NOMOR_IDENTITAS,'[^0-9]','') |

---
_MDM_BSI-MPL-mpl_nomor_identitas_standalone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
