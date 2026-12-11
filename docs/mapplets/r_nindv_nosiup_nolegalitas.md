# Mapplet `r_nindv_nosiup_nolegalitas`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_nosiup_nolegalitas |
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
| Inputs | Input_SIUP, Tipe_Nasabah |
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
    Tipe_Nasabah !='R',
    IIF(
        ISNULL(Input_SIUP) = 0
        AND LTRIM(RTRIM(Input_SIUP)) != '0'
        AND REG_MATCH(UPPER(LTRIM(RTRIM(Input_SIUP))), '^[^A-Za-z0-9]+$') = 0
        AND REG_MATCH(LTRIM(RTRIM(Input_SIUP)), '.*[0-9].*'),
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
        ISNULL(Input_SIUP) = 0
        AND LTRIM(RTRIM(Input_SIUP)) <> '0'
        AND REG_MATCH(LTRIM(RTRIM(Input_SIUP)), '^[0-9]+$'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah !='R', IIF( ISNULL(Input_SIUP) = 0 AND LTRIM(RTRIM(Input_SIUP)) != '0' AND REG_MATCH(UPPER(LTRIM(RTRIM(Input_SIUP))), '^[^A-Za-z0-9]+$') = 0 AND REG_MATCH(LTRIM(RTRIM(Input_SIUP)), '.*[0-9].*'), 'TRUE', 'FALSE' ), 'OTHERS' ) |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(Input_SIUP) = 0 AND LTRIM(RTRIM(Input_SIUP)) <> '0' AND REG_MATCH(LTRIM(RTRIM(Input_SIUP)), '^[0-9]+$'), 'TRUE', 'FALSE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_nindv_nosiup_nolegalitas | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
