# Mapplet `mpl_gender_standalone`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_gender_standalone |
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
| Inputs | JENIS_KELAMIN |
| Outputs | JENIS_KELAMIN |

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
| Expression | Expression | 1 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: O_JENIS_KELAMIN -> O_JENIS_KELAMIN via Reference_Gender |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_JENIS_KELAMIN | `UPPER(JENIS_KELAMIN)` |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| JENIS_KELAMIN | (from mapplet input ports) | Standardizer.O_JENIS_KELAMIN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN = UPPER(JENIS_KELAMIN) |

---
_MDM_BSI-MPL-mpl_gender_standalone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
