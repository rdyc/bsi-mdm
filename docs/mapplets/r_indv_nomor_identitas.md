# Mapplet `r_indv_nomor_identitas`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_nomor_identitas |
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
| Inputs | Nomor_Identitas, Jenis_identitas, Tipe_Nasabah |
| Outputs | Output, output_lama |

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
| Expression | output_lama | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(Nomor_Identitas) = 0
        AND NOT (
            INSTR(Nomor_Identitas, '9999') > 0
            OR INSTR(Nomor_Identitas, '000000000000000') > 0
            OR INSTR(Nomor_Identitas, '12345') > 0
            OR INSTR(Nomor_Identitas, '22222') > 0
            OR INSTR(Nomor_Identitas, '666666') > 0
            OR INSTR(Nomor_Identitas, '888888') > 0
            OR INSTR(Nomor_Identitas, '111111') > 0
        )
        AND (
            (
                UPPER(LTRIM(RTRIM(Jenis_identitas))) = 'KTP'
                AND REG_MATCH(Nomor_Identitas, '^[0-9]{16}$')
                AND REG_MATCH(Nomor_Identitas, '^000.*') = 1
                AND REG_MATCH(Nomor_Identitas, '.*0000$') = 1
                AND REG_MATCH(
                    Nomor_Identitas,
                    '.*(0{9}|1{9}|2{9}|3{9}|4{9}|5{9}|6{9}|7{9}|8{9}|9{9}).*'
                ) = 1
                AND REG_MATCH(
                    Nomor_Identitas,
                    '.*(012345|123456|234567|345678|456789|567890|987654|876543|765432|654321|543210).*'
                ) = 1
                AND IN(
                    SUBSTR(Nomor_Identitas, 1, 2),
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
            OR (UPPER(LTRIM(RTRIM(Jenis_identitas))) != 'KTP')
        ),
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
        AND (
            (
                UPPER(LTRIM(RTRIM(Jenis_identitas))) != 'KTP'
                AND ISNULL(Nomor_Identitas) = 0
            )
            OR (
                UPPER(LTRIM(RTRIM(Jenis_identitas))) = 'KTP'
                AND ISNULL(Nomor_Identitas) = 0
                AND LENGTH(Nomor_Identitas) = 16
                AND REG_MATCH(Nomor_Identitas, '^[0-9]+$')
                AND NOT (
                    INSTR(Nomor_Identitas, '9999') > 0
                    OR INSTR(Nomor_Identitas, '000000000000000') > 0
                    OR INSTR(Nomor_Identitas, '12345') > 0
                    OR INSTR(Nomor_Identitas, '22222') > 0
                    OR INSTR(Nomor_Identitas, '666666') > 0
                    OR INSTR(Nomor_Identitas, '888888') > 0
                    OR INSTR(Nomor_Identitas, '111111') > 0
                )
                AND NOT (
                    REG_MATCH(Nomor_Identitas, '^000.*')
                    OR REG_MATCH(Nomor_Identitas, '.*0000$')
                    OR REG_MATCH(
                        Nomor_Identitas,
                        '.*(0{9}|1{9}|2{9}|3{9}|4{9}|5{9}|6{9}|7{9}|8{9}|9{9}).*'
                    )
                    OR REG_MATCH(
                        Nomor_Identitas,
                        '.*(012345|123456|234567|345678|456789|567890|987654|876543|765432|654321|543210).*'
                    )
                    OR IN(
                        SUBSTR(Nomor_Identitas, 1, 2),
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
            )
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
| Output | (from mapplet input ports) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Nomor_Identitas) = 0 AND NOT ( INSTR(Nomor_Identitas,'9999') > 0 OR INSTR(Nomor_Identitas,'000000000000000') > 0 OR INSTR(Nomor_Identitas,'12345') > 0 OR INSTR(Nomor_Identitas,'22222') > 0 OR INSTR(Nomor_Identitas,'666666') > 0 OR INSTR(Nomor_Identitas,'88... |
| output_lama | (from mapplet input ports) | Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ( ( UPPER(LTRIM(RTRIM(Jenis_identitas))) != 'KTP' AND ISNULL(Nomor_Identitas) = 0 ) OR ( UPPER(LTRIM(RTRIM(Jenis_identitas))) = 'KTP' AND ISNULL(Nomor_Identitas) = 0 AND LENGTH(Nomor_Identitas) = 16 AND REG_MATCH(Nomor_Identitas, '^[0-9]+$') AND NOT ( INSTR(... |

---
_MDM_BSI-MPL-r_indv_nomor_identitas | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
