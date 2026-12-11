# Mapplet `mpl_kabupaten`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kabupaten |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | mpl_alamat_gabungan |
| Inputs | ALAMAT, KABUPATEN, O_ALAMAT |
| Outputs | OUT_KABUPATEN, ALAMAT, O_ALAMAT |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nLabeler["Labeler<br/>Labeler"]
  nParser1["Parser1<br/>Parser"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  nStandardizer3["Standardizer3<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nExpression1 --> nStandardizer
  nLabeler --> nParser1
  nParser1 --> nExpression
  nStandardizer --> nStandardizer3
  nStandardizer3 --> nLabeler
  ninput --> nExpression1
  ninput --> noutput
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression1 | Expression | 1 output expressions |
| Standardizer3 | TokenStandardiser | KABUPATEN: OUT_KABUPATEN -> OUT_KABUPATEN via Reference_Kota_Kabupaten |
| Parser1 | Parser | Parser (pattern) |
| Labeler | Labeler | Labeler (token) |
| Expression | Expression | 2 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: OUT_KABUPATEN -> OUT_KABUPATEN via built-in op |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression1 | OUT_KABUPATEN | `IIF(ISNULL(KABUPATEN) OR LTRIM(KABUPATEN) = '', UPPER(ALAMAT))` |
| Expression | OUT_KABUPATEN | see **E1** below |
| Expression | ALAMAT | `LTRIM(REPLACESTR(1,Overflow, ';', ''))` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REPLACESTR(
    1,
    REG_REPLACE(UPPER(KABUPATEN), '[|;!@#$%&*()?/]', ''),
    'KAB.',
    'KABUPATEN '
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| OUT_KABUPATEN | (from mapplet input ports) | Expression.OUT_KABUPATEN = REPLACESTR(1,REG_REPLACE(UPPER(KABUPATEN),'[\|;!@#$%&*()?/]',''),'KAB.','KABUPATEN ') |
| O_ALAMAT | (from mapplet input ports) |  |
| ALAMAT | (from mapplet input ports) | Expression.ALAMAT = LTRIM(REPLACESTR(1,Overflow, ';', '')) |

---
_MDM_BSI-MPL-mpl_kabupaten | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
