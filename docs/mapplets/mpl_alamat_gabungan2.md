# Mapplet `mpl_alamat_gabungan2`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_alamat_gabungan2 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_DEPOSITO, m_LOAN, m_TAB_ACCOUNT |
| Inputs | ALAMAT |
| Outputs | ALAMAT |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer
  nStandardizer --> noutput
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: O_ALAMAT -> O_ALAMAT via Reference_Alamat |
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | OUT_ALAMAT | `UPPER(ALAMAT)` |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| ALAMAT | (from mapplet input ports) | Standardizer.O_ALAMAT <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression.OUT_ALAMAT = UPPER(ALAMAT) |

---
_MDM_BSI-MPL-mpl_alamat_gabungan2 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
