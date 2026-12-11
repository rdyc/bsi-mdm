# Mapplet `r_indv_no_tlp_hp`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_no_tlp_hp |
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
| Inputs | no_tlp_hp, Tipe_Nasabah, Jenis_Identitas |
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
IIF (
    UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(no_tlp_hp) = 0
        AND LENGTH(no_tlp_hp) >= 10
        AND REG_MATCH(no_tlp_hp, '^(62)[0-9]+$')
        AND NOT REG_MATCH(ltrim(rtrim(no_tlp_hp)), '.*(\d)\1{4,}.*') --AND (
            -- INSTR(no_tlp_hp, '000000')>0
            OR -- INSTR(no_tlp_hp, '111111')>0
            OR -- INSTR(no_tlp_hp, '222222')>0
            OR -- INSTR(no_tlp_hp, '333333')>0
            OR --INSTR(no_tlp_hp, '444444')>0
            OR -- INSTR(no_tlp_hp, '555555')>0
            OR -- INSTR(no_tlp_hp, '666666')>0
            OR -- INSTR(no_tlp_hp, '777777')>0
            OR --INSTR(no_tlp_hp, '888888')>0
            OR --INSTR(no_tlp_hp, '999999')>0
        ),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF (
    UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(no_tlp_hp) = 0
        AND LENGTH(no_tlp_hp) >= 10
        AND REG_MATCH(no_tlp_hp, '^(62)[0-9]+$')
        AND INSTR(no_tlp_hp, '000000') = 0
        AND INSTR(no_tlp_hp, '111111') = 0
        AND INSTR(no_tlp_hp, '222222') = 0
        AND INSTR(no_tlp_hp, '333333') =0
        AND INSTR(no_tlp_hp, '444444') =0
        AND INSTR(no_tlp_hp, '555555') =0
        AND INSTR(no_tlp_hp, '666666') =0
        AND INSTR(no_tlp_hp, '777777') =0
        AND INSTR(no_tlp_hp, '888888') =0
        AND INSTR(no_tlp_hp, '999999') = 0,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF ( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(no_tlp_hp) = 0 AND LENGTH(no_tlp_hp) >= 10 AND REG_MATCH(no_tlp_hp, '^(62)[0-9]+$') AND NOT REG_MATCH(ltrim(rtrim(no_tlp_hp)), '.*(\d)\1{4,}.*') --AND ( -- INSTR(no_tlp_hp,'000000')>0 OR -- INSTR(no_tlp_hp,'111111')>0 OR -- INSTR(no_tlp_hp,'222222')>0 OR ... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(no_tlp_hp) = 0 AND LENGTH(no_tlp_hp) >= 10 AND REG_MATCH(no_tlp_hp, '^(62)[0-9]+$') AND INSTR(no_tlp_hp,'000000') = 0 AND INSTR(no_tlp_hp,'111111') = 0 AND INSTR(no_tlp_hp,'222222') = 0 AND INSTR(no_tlp_hp,'333333') =0 AND INSTR(no_tlp_hp,'444444') =... |

---
_MDM_BSI-MPL-r_indv_no_tlp_hp | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
