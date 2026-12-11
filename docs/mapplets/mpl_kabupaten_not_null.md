# Mapplet `mpl_kabupaten_not_null`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kabupaten_not_null |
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
| Inputs | O_KABUPATEN |
| Outputs | KABUPATEN |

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
| Standardizer | TokenStandardiser | Standardizer1: O_KABUPATEN -> O_KABUPATEN via Reference_Alamat |
| Expression | Expression | 1 output expressions |
| Standardizer1 | TokenStandardiser | Standardizer1: O_KABUPATEN -> O_KABUPATEN via Reference_Kota_Kabupaten1 |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | KABUPATEN | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
UPPER(
    REPLACESTR(
        1,
        LTRIM(REG_REPLACE(O_KABUPATEN, '[;|]', '')),
        'KAB.',
        'KABUPATEN '
    )
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KABUPATEN | (from mapplet input ports) | Expression.KABUPATEN = UPPER(REPLACESTR(1,LTRIM(REG_REPLACE(O_KABUPATEN, '[;\|]', '')),'KAB.', 'KABUPATEN ')); Standardizer1.O_KABUPATEN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:uNxPIeMvEfG7Bjwn97Umgw; Standardizer.O_KABUPATEN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A |

---
_MDM_BSI-MPL-mpl_kabupaten_not_null | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
