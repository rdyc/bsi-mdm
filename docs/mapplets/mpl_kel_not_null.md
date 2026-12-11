# Mapplet `mpl_kel_not_null`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kel_not_null |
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
| Inputs | O_KELURAHAN |
| Outputs | KELURAHAN |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nStandardizer --> nExpression
  ninput --> nStandardizer
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: KELURAHAN -> KELURAHAN via Reference_Alamat |
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_KELURAHAN | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
LTRIM(
    REPLACESTR(
        1,
        REPLACESTR(
            1,
            REG_REPLACE(UPPER(KELURAHAN), '[;|]', ''),
            'KELURAHAN',
            ''
        ),
        'DS/KEL.',
        'DESA/KELURAHAN'
    )
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KELURAHAN | (from mapplet input ports) | Expression.O_KELURAHAN = LTRIM(REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(KELURAHAN), '[;\|]', ''),'KELURAHAN' , ''), 'DS/KEL.', 'DESA/KELURAHAN')); Standardizer.KELURAHAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A |

---
_MDM_BSI-MPL-mpl_kel_not_null | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
