# Mapplet `r_nindv_nomor_identitas_pengurus_penanggungjawab`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_nomor_identitas_pengurus_penanggungjawab |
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
| Inputs | nomor_identitas_pengurus, jenis_identitas_pengurus, jenis_kelamin_pengurus, tgl_lahir_pengurus, Tipe_Nasabah |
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
        UPPER(jenis_identitas_pengurus)= 'KTP'
        AND ISNULL(nomor_identitas_pengurus)=0
        AND REG_MATCH(nomor_identitas_pengurus, '^[0-9]+$')
        AND LENGTH(nomor_identitas_pengurus) = 16
        AND SUBSTR(TO_CHAR(tgl_lahir_pengurus, 'YYYY'), 3, 2) = SUBSTR(nomor_identitas_pengurus, 11, 2)
        AND IIF(
            TO_INTEGER(SUBSTR(nomor_identitas_pengurus, 7, 2)) > 40,
            'FEMALE',
            'MALE'
        ) =UPPER(jenis_kelamin_pengurus)
        AND SUBSTR(nomor_identitas_pengurus, 1, 3) != '000'
        AND SUBSTR(nomor_identitas_pengurus, 13, 4) != '0000'
        AND REG_MATCH(
            nomor_identitas_pengurus,
            '.*(0{9}|1{9}|2{9}|3{9}|4{9}|5{9}|6{9}|7{9}|8{9}|9{9}).*'
        ) = 0
        AND REG_MATCH(
            nomor_identitas_pengurus,
            '(012345|123456|234567|345678|456789|567890|987654|876543|765432|654321|543210)'
        ) = 0
        AND IN (
            SUBSTR(nomor_identitas_pengurus, 1, 2),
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
            '94',
            '65'
        )
        AND NOT REG_MATCH(
            nomor_identitas_pengurus,
            '.*(9999|000000000000000|12345|111111|22222|666666|888888).*'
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
    Tipe_Nasabah !='R',
    IIF(
        UPPER(jenis_identitas_pengurus)= 'KTP' --not blank
        AND ISNULL(nomor_identitas_pengurus)=0 --only number
        AND REG_MATCH(nomor_identitas_pengurus, '^[0-9]+$') --length = 16
        AND LENGTH(nomor_identitas_pengurus) = 16,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' AND ISNULL(nomor_identitas_pengurus)=0 AND REG_MATCH(nomor_identitas_pengurus, '^[0-9]+$') AND LENGTH(nomor_identitas_pengurus) = 16 AND SUBSTR(TO_CHAR(tgl_lahir_pengurus, 'YYYY') , 3, 2) = SUBSTR(nomor_identitas_pengurus, 11, 2) AND IIF(TO_INTEGER(SUBSTR(nomor_identitas_pengurus, 7, 2)) > 40, 'FEMALE', 'MALE... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( Tipe_Nasabah !='R', IIF( UPPER(jenis_identitas_pengurus )= 'KTP' --not blank AND ISNULL(nomor_identitas_pengurus)=0 --only number AND REG_MATCH(nomor_identitas_pengurus, '^[0-9]+$') --length = 16 AND LENGTH(nomor_identitas_pengurus) = 16 , 'TRUE' , 'FALSE') , 'OTHERS' ) |

---
_MDM_BSI-MPL-r_nindv_nomor_identitas_pengurus_penanggungjawab | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
