# Mapplet `r_nindv_kecamatan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_kecamatan |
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
| Inputs | Kecamatan, Nama_Lengkap, Tipe_Nasabah |
| Outputs | Output, Output_Lama |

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
| Expression | Output_Lama | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_Nasabah != 'R',
    IIF(
        ISNULL(Kecamatan) = 0
        AND LENGTH(LTRIM(RTRIM(Kecamatan))) >= 2
        AND REG_MATCH(UPPER(Kecamatan), '.*[^A-Za-z ].*') = 1
        AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'BRIS'
        AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'BNIS'
        AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'KECAMATAN'
        AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'CLEANSING'
        AND UPPER(LTRIM(RTRIM(Kecamatan))) <> UPPER(LTRIM(RTRIM(Nama_Lengkap))),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R',
    IIF(
        ISNULL(Kecamatan) = 0
        AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2
        AND REG_MATCH(UPPER(Kecamatan), '^[A-Za-z ]+$')
        AND NOT IN(UPPER(LTRIM(RTRIM(Kecamatan))), 'BRIS', 'BNIS'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) >= 2 AND REG_MATCH(UPPER(Kecamatan), '.*[^A-Za-z ].*') = 1 AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'BRIS' AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'BNIS' AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'KECAMATAN' AND UPPER(LTRIM(RTRIM(Kecamatan))) <> 'CLEANSING' AND UPPER(LTRIM(RTRIM(Kecamatan))) <> UPPE... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kecamatan) = 0 AND LENGTH(LTRIM(RTRIM(Kecamatan))) > 2 AND REG_MATCH(UPPER(Kecamatan), '^[A-Za-z ]+$') AND NOT IN(UPPER(LTRIM(RTRIM(Kecamatan))), 'BRIS', 'BNIS'), 'TRUE', 'FALSE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_nindv_kecamatan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
