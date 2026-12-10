# Mapplet `mpl_kecamatan_isnull`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kecamatan_isnull |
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
| Inputs | KECAMATAN, ALAMAT, O_ALAMAT |
| Outputs | KECAMATAN, ALAMAT, O_ALAMAT |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nLabeler["Labeler<br/>Labeler"]
  nParser["Parser<br/>Parser"]
  nStandardizer1["Standardizer1<br/>TokenStandardiser"]
  nStandardizer2["Standardizer2<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer2
  nExpression1 --> noutput
  nLabeler --> nParser
  nParser --> nExpression1
  nStandardizer1 --> nLabeler
  nStandardizer2 --> nStandardizer1
  ninput --> nExpression
  ninput --> noutput
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Expression1 | Expression | 2 output expressions |
| Labeler | Labeler | Labeler (token) |
| Parser | Parser | Parser (pattern) |
| Standardizer1 | TokenStandardiser | Standardizer1: OUTPUT_KECAMATAN -> OUTPUT_KECAMATAN via Reference_Kecamatan |
| Standardizer2 | TokenStandardiser | Standardizer1: ALAMAT -> OUTPUT_KECAMATAN via built-in op |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | OUTPUT_KECAMATAN | 'IIF(ISNULL(KECAMATAN) OR LTRIM(KECAMATAN)='',UPPER(ALAMAT))' |
| Expression1 | OUT_KECAMATAN | 'REG_REPLACE(UPPER(KECAMATAN),'[\\|;!@#$%&*()?/]','')' |
| Expression1 | ALAMAT | 'LTRIM(REPLACESTR(1,Overflow, ';', ''))' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KECAMATAN | (from mapplet input ports) | Expression1.OUT_KECAMATAN = REG_REPLACE(UPPER(KECAMATAN),'[\\|;!@#$%&*()?/]','') |
| ALAMAT | (from mapplet input ports) | Expression1.ALAMAT = LTRIM(REPLACESTR(1,Overflow, ';', '')) |
| O_ALAMAT | (from mapplet input ports) |  |

---
_MDM_BSI-MPL-mpl_kecamatan_isnull | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
