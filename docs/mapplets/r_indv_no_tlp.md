# Mapplet `r_indv_no_tlp`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_no_tlp |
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
| Inputs | No_telp_1, Tipe_Nasabah, Jenis_Identitas |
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
    UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(No_telp_1) = 0
        AND LENGTH(No_telp_1) >= 6
        AND REG_MATCH(No_telp_1, '^[0-9]+$')
        AND INSTR(No_telp_1, '000000') = 0
        AND INSTR(No_telp_1, '111111') = 0
        AND INSTR(No_telp_1, '222222') = 0
        AND INSTR(No_telp_1, '333333') = 0
        AND INSTR(No_telp_1, '444444') = 0
        AND INSTR(No_telp_1, '555555') = 0
        AND INSTR(No_telp_1, '666666') = 0
        AND INSTR(No_telp_1, '777777') = 0
        AND INSTR(No_telp_1, '888888') = 0
        AND INSTR(No_telp_1, '999999') = 0,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(No_telp_1) = 0
        AND LENGTH(No_telp_1) >= 6
        AND REG_MATCH(No_telp_1, '^[0-9]+$')
        AND INSTR(No_telp_1, '000000') = 0
        AND INSTR(No_telp_1, '111111') = 0
        AND INSTR(No_telp_1, '222222') = 0
        AND INSTR(No_telp_1, '333333') = 0
        AND INSTR(No_telp_1, '444444') = 0
        AND INSTR(No_telp_1, '555555') = 0
        AND INSTR(No_telp_1, '666666') = 0
        AND INSTR(No_telp_1, '777777') = 0
        AND INSTR(No_telp_1, '888888') = 0
        AND INSTR(No_telp_1, '999999') = 0,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(No_telp_1) = 0 AND LENGTH(No_telp_1) >= 6 AND REG_MATCH(No_telp_1, '^[0-9]+$') AND INSTR(No_telp_1 ,'000000') = 0 AND INSTR(No_telp_1 ,'111111') = 0 AND INSTR(No_telp_1 ,'222222') = 0 AND INSTR(No_telp_1 ,'333333') = 0 AND INSTR(No_telp_1 ,'444444') = 0 AN... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(No_telp_1) = 0 AND LENGTH(No_telp_1) >= 6 AND REG_MATCH(No_telp_1, '^[0-9]+$') AND INSTR(No_telp_1 ,'000000') = 0 AND INSTR(No_telp_1 ,'111111') = 0 AND INSTR(No_telp_1 ,'222222') = 0 AND INSTR(No_telp_1 ,'333333') = 0 AND INSTR(No_telp_1 ,'444444') =... |

---
_MDM_BSI-MPL-r_indv_no_tlp | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
