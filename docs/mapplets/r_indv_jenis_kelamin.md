# Mapplet `r_indv_jenis_kelamin`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_jenis_kelamin |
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
| Inputs | Jenis_Kelamin, Jenis_Identitas, Nomor_Identitas, Tgl_Lahir, Tipe_Nasabah |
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
    UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(jenis_identitas))), 'NOMOR INDU') = 0
        AND ISNULL(Jenis_Kelamin) = 0
        AND REG_MATCH(LTRIM(RTRIM(UPPER(nomor_identitas))), '^[0-9]+$')
        AND IN(UPPER(LTRIM(RTRIM(JENIS_KELAMIN))), 'MALE', 'FEMALE')
        AND (
            UPPER(LTRIM(RTRIM(jenis_identitas))) <> 'KTP'
            OR (
                UPPER(LTRIM(RTRIM(jenis_identitas))) = 'KTP'
                AND (
                    (
                        UPPER(LTRIM(RTRIM(Jenis_Kelamin))) = 'MALE'
                        AND SUBSTR(nomor_identitas, 7, 2) = TO_CHAR(Tgl_Lahir, 'DD')
                    )
                    OR (
                        UPPER(LTRIM(RTRIM(Jenis_Kelamin))) = 'FEMALE'
                        AND SUBSTR(LTRIM(RTRIM(nomor_identitas)), 7, 2) = TO_CHAR(
                            TO_INTEGER(TO_CHAR(Tgl_Lahir, 'DD')) + 40
                        )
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

**E2**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(Jenis_Kelamin) = 0
        AND (UPPER(Jenis_Kelamin) = 'MALE' OR UPPER(Jenis_Kelamin) = 'FEMALE'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(jenis_identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Kelamin) = 0 AND REG_MATCH(LTRIM(RTRIM(UPPER(nomor_identitas))), '^[0-9]+$') AND IN(UPPER(LTRIM(RTRIM(JENIS_KELAMIN))),'MALE','FEMALE') AND ( UPPER(LTRIM(RTRIM(jenis_identitas))) <> 'KTP' OR ( UPPER(LTRIM(RTRIM(jenis_identitas))) = 'KTP' AND ( ( UPPE... |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Kelamin) = 0 AND ( UPPER(Jenis_Kelamin) = 'MALE' OR UPPER(Jenis_Kelamin) = 'FEMALE' ), 'TRUE', 'FALSE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_indv_jenis_kelamin | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
