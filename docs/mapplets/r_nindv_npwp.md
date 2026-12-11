# Mapplet `r_nindv_npwp`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_npwp |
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
| Inputs | NOMOR_IDENTITAS_BADAN_USAHA, Tipe_Nasabah |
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
    --not empty --not empty IIF(
        ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1
        OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$')
        OR SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, 1, 2) = '00'
        OR SUBSTR(
            NOMOR_IDENTITAS_BADAN_USAHA,
            LENGTH(NOMOR_IDENTITAS_BADAN_USAHA) - 3,
            4
        ) = '0000'
        OR REG_MATCH(
            NOMOR_IDENTITAS_BADAN_USAHA,
            '.*(111111111|222222222|333333333|444444444|555555555|666666666|777777777|888888888|999999999|000000000).*'
        )
        OR REG_MATCH(
            NOMOR_IDENTITAS_BADAN_USAHA,
            '.*(01234|12345|23456|34567|45678|56789|98765|87654|76543|65432|54321).*'
        )
        OR IN(
            SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, 1, 6),
            '111111',
            '222222',
            '666666',
            '888888',
            '123456',
            '999999',
            '000000'
        )
        OR IN(
            SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, 1, 5),
            '33333',
            '44444',
            '55555',
            '77777'
        )
        OR SUBSTR(
            NOMOR_IDENTITAS_BADAN_USAHA,
            LENGTH(NOMOR_IDENTITAS_BADAN_USAHA) - 3,
            4
        ) = '1234',
        'FALSE',
        'TRUE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    Tipe_Nasabah !='R',
    IIF(
        ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1
        OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$')
        OR IN(
            SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, 1, 6),
            '111111',
            '222222',
            '666666',
            '888888',
            '123456',
            '999999',
            '000000'
        )
        OR SUBSTR(
            NOMOR_IDENTITAS_BADAN_USAHA,
            LENGTH(NOMOR_IDENTITAS_BADAN_USAHA) - 3,
            4
        ) = '1234',
        'FALSE',
        'TRUE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah !='R', --not empty --not empty IIF( ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1 OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$') OR SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, 1, 2) = '00' OR SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, LENGTH(NOMOR_IDENTITAS_BADAN_USAHA) - 3, 4) = '0000' OR REG_MATCH( NOMOR_IDENTITAS_BADAN_USAHA, '.*(111111111\|222222222\|333333333... |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF( Tipe_Nasabah !='R', IIF( ISNULL(NOMOR_IDENTITAS_BADAN_USAHA) = 1 OR NOT REG_MATCH(NOMOR_IDENTITAS_BADAN_USAHA, '^[0-9]{15,16}$') OR IN(SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA,1,6), '111111','222222','666666','888888','123456','999999','000000') OR SUBSTR(NOMOR_IDENTITAS_BADAN_USAHA, LENGTH(NOMOR_IDENTITAS_BADAN_USAHA) - 3, 4) = '1234', 'FALSE', 'TRUE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_nindv_npwp | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
