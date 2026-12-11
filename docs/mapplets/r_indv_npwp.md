# Mapplet `r_indv_npwp`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_npwp |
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
| Inputs | NPWP, Tipe_Nasabah, CIF, Jenis_identitas |
| Outputs | output, output_lama |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_HIST_LOAN["Lookup_HIST_LOAN<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_HIST_LOAN --> nExpression
  ninput --> nExpression
  ninput --> nLookup_HIST_LOAN
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |
| Lookup_HIST_LOAN | Lookup | `HIST_LOAN` @ Stg_Connection; cond `CIF = CIF1`; multi-match=returnAny; persistent cache=false |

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
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND Amount > 50000000
        AND ISNULL(NPWP) = 0
        AND LENGTH(LTRIM(RTRIM(NPWP))) > 0
        AND REG_MATCH(NPWP, '^[0-9]{15,16}$')
        AND NOT REG_MATCH(NPWP, '.*([0-9])\1{8}.*')
        AND NOT REG_MATCH(NPWP, '.*([0-9])\1{5}.*')
        AND NOT REG_MATCH(NPWP, '^(123123|0000000).*')
        AND NOT REG_MATCH(NPWP, '.*(0000000|12345678).*'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND Amount > 50000000
        AND -- tidak kosong ISNULL(NPWP) =0
        AND LENGTH(LTRIM(RTRIM(NPWP))) > 0 -- hanya angka 15 atau 16 digit
        AND REG_MATCH(NPWP, '^[0-9]{15,16}$') -- tidak berisi angka berulang 9x
        AND NOT REG_MATCH(NPWP, '.*([0-9])\1{8}.*') -- tidak berisi angka berulang 6x
        AND NOT REG_MATCH(NPWP, '.*([0-9])\1{5}.*'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| output | LKP:HIST_LOAN.AMOUNT | Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND Amount > 50000000 AND ISNULL(NPWP) = 0 AND LENGTH(LTRIM(RTRIM(NPWP))) > 0 AND REG_MATCH(NPWP, '^[0-9]{15,16}$') AND NOT REG_MATCH(NPWP, '.*([0-9])\1{8}.*') AND NOT REG_MATCH(NPWP, '.*([0-9])\1{5}.*') AND NOT REG_MATCH(NPWP, '^(123123\|0000000).*') AND NOT REG_MAT... |
| output_lama | LKP:HIST_LOAN.AMOUNT | Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND Amount > 50000000 AND -- tidak kosong ISNULL(NPWP) =0 AND LENGTH(LTRIM(RTRIM(NPWP))) > 0 -- hanya angka 15 atau 16 digit AND REG_MATCH(NPWP, '^[0-9]{15,16}$') -- tidak berisi angka berulang 9x AND NOT REG_MATCH(NPWP, '.*([0-9])\1{8}.*') -- tidak berisi angka... |

---
_MDM_BSI-MPL-r_indv_npwp | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
