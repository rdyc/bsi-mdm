# Mapplet `r_nindv_npwp_pengurus`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_npwp_pengurus |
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
| Inputs | Input_npwp_pengurus, Tipe_Nasabah |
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
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R',
    IIF(
        ISNULL(input_npwp_pengurus) = 0
        AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16)
        AND REG_MATCH(input_npwp_pengurus, '^[0-9]+$')
        AND NOT REG_MATCH(input_npwp_pengurus, '^([0-9])\1{8}$') --
        AND NOT REG_MATCH(
            input_npwp_pengurus,
            '(012345|123456|234567|345678|456789)'
        ) --
        AND NOT REG_MATCH(
            input_npwp_pengurus,
            '(987654|876543|765432|654321|543210)'
        ) --
        AND NOT REG_MATCH(input_npwp_pengurus, '012345678') --
        AND NOT REG_MATCH(input_npwp_pengurus, '123456789') --
        AND NOT REG_MATCH(input_npwp_pengurus, '987654321') --
        AND NOT REG_MATCH(input_npwp_pengurus, '876543210'),
        ,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R',
    IIF(
        ISNULL(input_npwp_pengurus) = 0
        AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16)
        AND REG_MATCH(input_npwp_pengurus, '^[0-9]+$')
        AND NOT REG_MATCH(input_npwp_pengurus, '^([0-9])\1{8}$') --
        AND NOT REG_MATCH(
            input_npwp_pengurus,
            '(012345|123456|234567|345678|456789)'
        ) --
        AND NOT REG_MATCH(
            input_npwp_pengurus,
            '(987654|876543|765432|654321|543210)'
        ) --
        AND NOT REG_MATCH(input_npwp_pengurus, '012345678') --
        AND NOT REG_MATCH(input_npwp_pengurus, '123456789') --
        AND NOT REG_MATCH(input_npwp_pengurus, '987654321') --
        AND NOT REG_MATCH(input_npwp_pengurus, '876543210'),
        ,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R', IIF( ISNULL(input_npwp_pengurus) = 0 AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16) AND REG_MATCH(input_npwp_pengurus, '^[0-9]+$') AND NOT REG_MATCH(input_npwp_pengurus, '^([0-9])\1{8}$') -- AND NOT REG_MATCH(input_npwp_pengurus, '(012345\|123456\|234567\|345678\|456789)') -- AND NOT REG_MATCH(input_npwp_... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) !='R', IIF( ISNULL(input_npwp_pengurus) = 0 AND (LENGTH(input_npwp_pengurus) = 15 OR LENGTH(input_npwp_pengurus) = 16) AND REG_MATCH(input_npwp_pengurus, '^[0-9]+$') AND NOT REG_MATCH(input_npwp_pengurus, '^([0-9])\1{8}$') -- AND NOT REG_MATCH(input_npwp_pengurus, '(012345\|123456\|234567\|345678\|456789)') -- AND NOT REG_MATCH(input_... |

---
_MDM_BSI-MPL-r_nindv_npwp_pengurus | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
