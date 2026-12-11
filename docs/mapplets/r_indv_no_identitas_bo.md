# Mapplet `r_indv_no_identitas_bo`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_no_identitas_bo |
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
| Inputs | No_Identitas_Bo, Tipe_Nasabah, Jenis_identitas, Jenis_Pekerjaan |
| Outputs | Output |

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
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_nasabah = 'R',
    IIF(
        IN(
            UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))),
            'PELAJAR/MAHASISWA',
            'IBU RUMAH TANGGA',
            'ORANG TANPA PEKERJAAN'
        )
        AND ISNULL(No_Identitas_Bo) = 0
        AND REG_MATCH(UPPER(No_Identitas_Bo), '^[A-Za-z0-9]+$')
        AND NOT (
            INSTR(No_Identitas_Bo, '9999') > 0
            OR INSTR(No_Identitas_Bo, '000000000000000') > 0
            OR INSTR(No_Identitas_Bo, '12345') > 0
            OR INSTR(No_Identitas_Bo, '22222') > 0
            OR INSTR(No_Identitas_Bo, '666666') > 0
            OR INSTR(No_Identitas_Bo, '888888') > 0
            OR INSTR(No_Identitas_Bo, '111111') > 0
        )
        AND (
            (
                UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP'
                AND REG_MATCH(No_Identitas_Bo, '^[0-9]{16}$')
                AND REG_MATCH(No_Identitas_Bo, '^000.*') = 1
                AND REG_MATCH(No_Identitas_Bo, '.*0000$') = 1
                AND REG_MATCH(
                    No_Identitas_Bo,
                    '.*(0{9}|1{9}|2{9}|3{9}|4{9}|5{9}|6{9}|7{9}|8{9}|9{9}).*'
                ) = 1
                AND REG_MATCH(
                    No_Identitas_Bo,
                    '.*(012345|123456|234567|345678|456789|567890|987654|876543|765432|654321|543210).*'
                ) = 1
                AND IN(
                    SUBSTR(No_Identitas_Bo, 1, 2),
                    '11',
                    '12',
                    '13',
                    '14',
                    '15',
                    '16',
                    '17',
                    '18',
                    '19',
                    '21',
                    '31',
                    '32',
                    '33',
                    '34',
                    '35',
                    '36',
                    '51',
                    '52',
                    '53',
                    '61',
                    '62',
                    '63',
                    '64',
                    '65',
                    '71',
                    '72',
                    '73',
                    '74',
                    '75',
                    '76',
                    '81',
                    '82',
                    '91',
                    '92',
                    '94'
                )
            )
            OR UPPER(LTRIM(RTRIM(Jenis_Identitas))) <> 'KTP'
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
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_nasabah = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN') AND ISNULL(No_Identitas_Bo) = 0 AND REG_MATCH(UPPER(No_Identitas_Bo), '^[A-Za-z0-9]+$') AND NOT ( INSTR(No_Identitas_Bo,'9999') > 0 OR INSTR(No_Identitas_Bo,'000000000000000') > 0 OR INSTR(No_Identitas_Bo,'12345') > 0 OR INSTR(No_Identitas_Bo,... |

---
_MDM_BSI-MPL-r_indv_no_identitas_bo | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
