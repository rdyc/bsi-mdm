# Mapplet `mpl_prov_not_null`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_prov_not_null |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | mpl_alamat_gabungan |
| Inputs | O_PROVINSI |
| Outputs | O_PROVINSI |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  nStandardizer1["Standardizer1<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nStandardizer --> nStandardizer1
  nStandardizer1 --> nExpression
  ninput --> nStandardizer
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: PROVINSI -> PROVINSI via Reference_Alamat |
| Expression | Expression | 1 output expressions |
| Standardizer1 | TokenStandardiser | Standardizer1: PROVINSI -> PROVINSI via Reference_Provinsi |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_PROVINSI | 'LTRIM(REPLACESTR(1,REG_REPLACE(PROVINSI, '[;\\|]', ''),'PROVINSI' , ''))' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| O_PROVINSI | (from mapplet input ports) | Expression.O_PROVINSI = LTRIM(REPLACESTR(1,REG_REPLACE(PROVINSI, '[;\\|]', ''),'PROVINSI' , '')); Standardizer1.PROVINSI <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEnLVzEfG7z-AauAse1A; Standardizer.PROVINSI <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A |

---
_MDM_BSI-MPL-mpl_prov_not_null | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
