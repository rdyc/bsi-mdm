# Mapplet `r_nindv_nama_lengkap`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_nama_lengkap |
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
| Inputs | Nama_Lengkap, Tipe_Nasabah |
| Outputs | Output, Output_lama |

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
| Expression | Output | see **E1** below |
| Expression | Output_lama | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    TIPE_NASABAH != 'R',
    IIF(
        ISNULL(NAMA_LENGKAP) = 1
        OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0
        OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN'
        OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), 1, 2) = 'PT'
        OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), 1, 2) = 'CV'
        OR REG_MATCH(
            UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),
            '^(PT\.?|CV\.?|YAYASAN|KOPERASI)\b'
        )
        OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), 1, 7) = 'YAYASAN'
        OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), 1, 8) = 'KOPERASI'
        OR REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '.*\bTBK\.?$'),
        --OR SUBSTR(
            UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),
            --LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) - 2,
            --3 --
        ) = 'TBK',
        'FALSE',
        'TRUE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    TIPE_NASABAH != 'R',
    IIF(
        ISNULL(NAMA_LENGKAP) = 1
        OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0
        OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN'
        OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), 1, 2) = 'PT'
        OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), 1, 2) = 'CV'
        OR SUBSTR(
            UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),
            LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) - 2,
            3
        ) = 'TBK',
        'FALSE',
        'TRUE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_LENGKAP) = 1 OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0 OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'PT' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'CV' OR REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^(PT\.?\|CV\.?\|YAYASAN\|KOPERASI)\b') OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGK... |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF( TIPE_NASABAH != 'R', IIF( ISNULL(NAMA_LENGKAP) = 1 OR LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) = 0 OR UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) = 'NN' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'PT' OR SUBSTR(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))),1,2) = 'CV' OR SUBSTR( UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), LENGTH(LTRIM(RTRIM(NAMA_LENGKAP))) - 2, 3 ) = 'TBK', 'FALSE', 'TRUE' ), 'OT... |

---
_MDM_BSI-MPL-r_nindv_nama_lengkap | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
