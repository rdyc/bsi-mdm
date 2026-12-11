# Mapplet `mpl_kec_not_null`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kec_not_null |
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
| Inputs | O_KECAMATAN |
| Outputs | KECAMATAN |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nExpression2["Expression2<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  nStandardizer1["Standardizer1<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nExpression2
  nExpression1 --> nStandardizer
  nExpression2 --> noutput
  nStandardizer --> nStandardizer1
  nStandardizer1 --> nExpression
  ninput --> nExpression1
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: KECAMATAN -> KECAMATAN via Reference_Alamat |
| Expression | Expression | 1 output expressions |
| Standardizer1 | TokenStandardiser | Standardizer1: KECAMATAN -> KECAMATAN via Reference_Kecamatan |
| Expression1 | Expression | 1 output expressions |
| Expression2 | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_KECAMATAN | see **E1** below |
| Expression1 | O_KECAMATAN | `UPPER(KECAMATAN)` |
| Expression2 | O_KECAMATAN | `UPPER(KECAMATAN)` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
LTRIM(
    REPLACESTR(
        1,
        REPLACESTR(1, REG_REPLACE(KECAMATAN, '[;|]', ''), 'KECAMATAN', ''),
        'KOT.',
        'KOTA'
    )
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KECAMATAN | (from mapplet input ports) | Standardizer1.KECAMATAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMHQ57VzEfG7z-AauAse1A; Standardizer.KECAMATAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression1.O_KECAMATAN = UPPER(KECAMATAN) |

---
_MDM_BSI-MPL-mpl_kec_not_null | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
