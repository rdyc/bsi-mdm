# Mapplet `mpl_kelurahan_isnull`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kelurahan_isnull |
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
| Inputs | KELURAHAN, ALAMAT, O_ALAMAT |
| Outputs | KELURAHAN, O_ALAMAT |

## Data flow

```mermaid
flowchart LR
  nExpression1["Expression1<br/>Expression"]
  nExpression2["Expression2<br/>Expression"]
  nStandardizer4["Standardizer4<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression1 --> nStandardizer4
  nExpression2 --> noutput
  nStandardizer4 --> nExpression2
  ninput --> nExpression1
  ninput --> noutput
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression1 | Expression | 1 output expressions |
| Standardizer4 | TokenStandardiser | Standardizer1: OUTPUT_KELURAHAN -> OUTPUT_KELURAHAN via built-in op |
| Expression2 | Expression | 2 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression1 | OUTPUT_KELURAHAN | `IIF(ISNULL(KELURAHAN) OR LTRIM(KELURAHAN)='',UPPER(ALAMAT))` |
| Expression2 | OUTPUT_KELURAHAN | `OUTPUT_KELURAHAN` |
| Expression2 | kelurahan | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REG_EXTRACT(OUTPUT_KELURAHAN, '.*KELURAHAN\s+([^,]+?)\s*,\s*.*', 1) --IIF(
    REG_match(UPPER(ALAMAT), '.*RT[^0-9]*([0-9]+).*')=1
    OR REG_match(UPPER(ALAMAT), '.*RW[^0-9]*([0-9]+).*')=1,
    IIF(
        ISNULL(RT_RW) OR LTRIM(RT_RW)='',
        IIF(
            ISNULL(ALAMAT) OR LTRIM(ALAMAT)='',
            RT_RW,
            CONCAT(
                CONCAT(
                    REG_EXTRACT(UPPER(ALAMAT), '.*RT[^0-9]*([0-9]+).*'),
                    ' / '
                ),
                REG_EXTRACT(UPPER(ALAMAT), '.*RW[^0-9]*([0-9]+).*')
            )
        )
    ),
    IIF(
        REG_match(UPPER(ALAMAT), '.*/[^0-9]*([0-9]+).*')=1,
        CONCAT(
            CONCAT(
                IIF(
                    ISNULL(RT_RW) OR LTRIM(RT_RW)='',
                    IIF(
                        ISNULL(ALAMAT) OR LTRIM(ALAMAT)='',
                        RT_RW,
                        REG_EXTRACT(UPPER(ALAMAT), '.*[^0-9]([0-9]+)[/].*')
                    )
                ),
                ' / '
            ),
            REG_EXTRACT(UPPER(ALAMAT), '.*[/][^0-9]*([0-9]+).*')
        ),
        NULL
    )
) --REG_EXTRACT(OUTPUT_KELURAHAN, '(?i)kelurahan\s+([^,]+?)\s*,', 1) --REG_EXTRACT(OUTPUT_KELURAHAN, '.*KELURAHAN[ ]+([^,]+)[ ],*.', 1)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| O_ALAMAT | (from mapplet input ports) |  |
| KELURAHAN | (from mapplet input ports) | Expression2.OUTPUT_KELURAHAN = OUTPUT_KELURAHAN; Standardizer4.OUTPUT_KELURAHAN <- Standardizer1 Replace Custom Strings; Expression1.OUTPUT_KELURAHAN = IIF(ISNULL(KELURAHAN) OR LTRIM(KELURAHAN)='',UPPER(ALAMAT)) |

---
_MDM_BSI-MPL-mpl_kelurahan_isnull | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
