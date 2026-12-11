# Mapplet `r_nindv_kode_pos`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_kode_pos |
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
| Inputs | kode_pos, Tipe_Nasabah |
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
    Tipe_Nasabah !='R',
    IIF(
        ISNULL(Kode_pos) = 1
        OR REG_MATCH(Kode_pos, '^[0-9]+$') = 1
        OR LENGTH(Kode_pos) <> 5
        OR REG_MATCH(Kode_pos, '^([0-9])\1{4}$')
        OR REG_MATCH(
            Kode_pos,
            '^(01234|12345|23456|34567|45678|56789|98765|87654|76543|65432|54321|43210)$'
        ),
        'FALSE',
        'TRUE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R',
    IIF(
        ISNULL(Kode_pos) = 1
        AND LENGTH(LTRIM(RTRIM(Kode_pos))) != 5
        AND REG_MATCH(Kode_pos, '^[0-9]+$') = 0
        AND REG_MATCH(Kode_pos, '^([0-9])\1{4}$')
        AND REG_MATCH(
            Kode_pos,
            '^(01234|12345|23456|34567|45678|56789|98765|87654|76543|65432|54321|43210)$'
        ) = 1,
        'FALSE',
        'TRUE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(Kode_pos) = 1 OR REG_MATCH(Kode_pos,'^[0-9]+$') = 1 OR LENGTH(Kode_pos) <> 5 OR REG_MATCH(Kode_pos,'^([0-9])\1{4}$') OR REG_MATCH(Kode_pos,'^(01234\|12345\|23456\|34567\|45678\|56789\|98765\|87654\|76543\|65432\|54321\|43210)$'), 'FALSE', 'TRUE' ),'OTHERS') |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Kode_pos) = 1 AND LENGTH(LTRIM(RTRIM(Kode_pos))) != 5 AND REG_MATCH(Kode_pos, '^[0-9]+$') = 0 AND REG_MATCH(Kode_pos, '^([0-9])\1{4}$') AND REG_MATCH(Kode_pos, '^(01234\|12345\|23456\|34567\|45678\|56789\|98765\|87654\|76543\|65432\|54321\|43210)$') = 1, 'FALSE', 'TRUE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_nindv_kode_pos | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
