# Mapplet `mpl_tipe_nasabah_standalone`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_tipe_nasabah_standalone |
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
| Inputs | TIPE_NASABAH |
| Outputs | TIPE_NASABAH |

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
| Expression | O_TIPE_NASABAH | `UPPER(Tipe_Nasabah)` |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| TIPE_NASABAH | (from mapplet input ports) | Expression.O_TIPE_NASABAH = UPPER(Tipe_Nasabah) |

---
_MDM_BSI-MPL-mpl_tipe_nasabah_standalone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
