# Mapplet `CopyOf_mpl_alamat_new`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-CopyOf_mpl_alamat_new |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_SUPERCIF |
| Inputs | ALAMAT |
| Outputs | ALAMAT |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression3["Expression3<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  nStandardizer1["Standardizer1<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer1
  nExpression3 --> nStandardizer
  nStandardizer --> nExpression
  nStandardizer1 --> noutput
  ninput --> nExpression3
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression3 | Expression | 1 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: NEW_ALAMAT -> NEW_ALAMAT via Reference_Alamat |
| Expression | Expression | 1 output expressions |
| Standardizer1 | TokenStandardiser | Standardizer1: NEW_ALAMAT -> NEW_ALAMAT via built-in op |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression3 | NEW_ALAMAT | 'RTRIM(LTRIM(UPPER(REG_REPLACE(ALAMAT, '[\r\n\t!@#$%^*?<>"]', ''))))' |
| Expression | NEW_ALAMAT | 'NEW_ALAMAT' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| ALAMAT | (from mapplet input ports) | Expression.NEW_ALAMAT = NEW_ALAMAT; Standardizer.NEW_ALAMAT <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.NEW_ALAMAT = RTRIM(LTRIM(UPPER(REG_REPLACE(ALAMAT, '[\r\n\t!@#$%^*?<>"]', '')))) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-08 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-CopyOf_mpl_alamat_new | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
