# Mapplet `r_indv_nama_ibu_kandung`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_nama_ibu_kandung |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Reusable_Rules |
| Used by | m_prf_view_customer_360_bak, mpl_rules |
| Inputs | nama_ibu_kandung, nama_identitas, nama_lengkap, tempat_lahir, Tipe_Nasabah |
| Outputs | output, output_lama |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | output | see **E1** below |
| Expression | output_lama | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_nasabah = 'R',
    IIF(
        ISNULL(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) = 0
        AND LENGTH(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) > 3
        AND NOT IN(
            UPPER(LTRIM(RTRIM(nama_ibu_kandung))),
            'IBU',
            'MAMA',
            'MAMI',
            'MAMAH',
            'BUNDA',
            'UMI',
            'UMMU',
            'FULAN',
            'FULANAH',
            'SITI HAWA',
            'EMAK',
            'AN',
            'NA',
            'KTP',
            'TANTE',
            'AA',
            'AAA',
            'AAAAAA'
        )
        AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UPPER(LTRIM(RTRIM(nama_identitas)))
        AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UPPER(LTRIM(RTRIM(nama_lengkap)))
        AND REG_MATCH(nama_ibu_kandung, '^[A-Za-z ]+$')
        AND NOT REG_MATCH(
            UPPER(RTRIM(LTRIM(nama_ibu_kandung))),
            '^(DR|H|HJ|MR|MRS|MS|NY|TN)(\s|$).*|.*(^|\s)(BIN|BINTI|IBN)(\s|$).*|.*(^|\s)(ST|SE|SKOM|SH|SIP|SPSI|SPD|DRA|MT|MM|MKOM|MH|MPD|PHD|DR|IR|APT|CPA|AK|MBA|LLM|DRS|HC)$' --'^(\b(DR|H|HJ|MR|MRS|MS|NY|TN)\b).*|^.+\b(BIN|BINTI|IBN)\b.+$|.*\b(ST|SE|SKOM|SH|SIP|SPSI|SPD|DRA|MT|MM|MKOM|MH|MPD|PHD|DR|IR|APT|CPA|AK|MBA|LLM|DRS|HC)\b$'
        )
        AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UPPER(LTRIM(RTRIM(tempat_lahir))),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    Tipe_nasabah = 'R',
    IIF(
        ISNULL(nama_ibu_kandung) = 0
        AND LENGTH(LTRIM(RTRIM(nama_ibu_kandung))) >= 3
        AND NOT IN(
            UPPER(LTRIM(RTRIM(nama_ibu_kandung))),
            'IBU',
            'MAMA',
            'MAMI',
            'MAMAH',
            'BUNDA',
            'UMI',
            'UMMU',
            'FULAN',
            'FULANAH',
            'SITI HAWA',
            'EMAK',
            'AN',
            'NA',
            'KTP'
        )
        AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UPPER(LTRIM(RTRIM(nama_identitas)))
        AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UPPER(LTRIM(RTRIM(nama_lengkap)))
        AND REG_MATCH(UPPER(nama_ibu_kandung), '^[A-Za-z ]+$')
        AND NOT REG_MATCH(
            UPPER(nama_ibu_kandung),
            '^(\b(DR|H|HJ|MR|MRS|MS|NY|TN)\b).*|^.+\b(BIN|BINTI|IBN)\b.+$|.*\b(ST|SE|SKOM|SH|SIP|SPSI|SPD|DRA|MT|MM|MKOM|MH|MPD|PHD|DR|APT|CPA|AK|MBA|LLM|DRS|HC)\b$'
        ),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| output | (from mapplet input ports) | Expression.output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) = 0 AND LENGTH(UPPER(LTRIM(RTRIM(nama_ibu_kandung)))) > 3 AND NOT IN( UPPER(LTRIM(RTRIM(nama_ibu_kandung))), 'IBU','MAMA','MAMI','MAMAH','BUNDA','UMI','UMMU', 'FULAN','FULANAH','SITI HAWA','EMAK','AN','NA', 'KTP','TANTE','AA','AAA','AAAAAA' ) AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UPPER(LTRIM(RTRI... |
| output_lama | (from mapplet input ports) | Expression.output_lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(nama_ibu_kandung) = 0 AND LENGTH(LTRIM(RTRIM(nama_ibu_kandung))) >= 3 AND NOT IN( UPPER(LTRIM(RTRIM(nama_ibu_kandung))), 'IBU','MAMA','MAMI','MAMAH','BUNDA','UMI','UMMU', 'FULAN','FULANAH','SITI HAWA','EMAK','AN','NA', 'KTP' ) AND UPPER(LTRIM(RTRIM(nama_ibu_kandung))) <> UPPER(LTRIM(RTRIM(nama_identitas))) AND UPPER(LTRIM(RTRIM(nama_ibu... |

---
_MDM_BSI-MPL-r_indv_nama_ibu_kandung | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
