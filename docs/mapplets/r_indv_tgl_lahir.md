# Mapplet `r_indv_tgl_lahir`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_tgl_lahir |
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
| Inputs | tgl_lahir, jenis_identitas, nomor_identitas, Tipe_Nasabah, jenis_kelamin |
| Outputs | output, output_lama |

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
        AND ISNULL(Tgl_Lahir) = 0
        AND TO_INTEGER(DATE_DIFF(SYSDATE, Tgl_Lahir, 'YY')) >= 10
        AND SUBSTR(Nomor_Identitas, 11, 2) = TO_CHAR(Tgl_Lahir, 'YY')
        AND TO_INTEGER(TO_CHAR(Tgl_Lahir, 'YYYY')) >= 1900,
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
        AND -- tidak kosong ISNULL(Tgl_Lahir) = 0 -- usia min. 17th
        AND DATE_DIFF(SYSDATE, Tgl_Lahir, 'Y') >10,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| output | (from mapplet input ports) | Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Tgl_Lahir) = 0 AND TO_INTEGER(DATE_DIFF(SYSDATE,Tgl_Lahir,'YY')) >= 10 AND SUBSTR(Nomor_Identitas,11,2) = TO_CHAR(Tgl_Lahir,'YY') AND TO_INTEGER(TO_CHAR(Tgl_Lahir,'YYYY')) >= 1900, 'TRUE', 'FALSE' ), 'OTHERS') |
| output_lama | (from mapplet input ports) | Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND -- tidak kosong ISNULL(Tgl_Lahir) = 0 -- usia min. 17th AND DATE_DIFF(SYSDATE,Tgl_Lahir,'Y') >10, 'TRUE', 'FALSE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_indv_tgl_lahir | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
