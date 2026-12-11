# Mapplet `r_indv_jenis_identitas`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_jenis_identitas |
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
| Inputs | Jenis_Identitas, Warga_Negara, Tipe_Nasabah |
| Outputs | Output, Output_lama |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_C_BO_LEGAL_TYPE["Lookup_C_BO_LEGAL_TYPE<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_C_BO_LEGAL_TYPE --> nExpression
  ninput --> nLookup_C_BO_LEGAL_TYPE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |
| Lookup_C_BO_LEGAL_TYPE | Lookup | `C_BO_LEGAL_TYPE` @ CMX_ORS; cond `DESCRIPTION = Jenis_Identitas`; multi-match=returnAny; persistent cache=true |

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
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF(
        ISNULL(Jenis_Identitas) = 0
        AND INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND (
            (
                UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID'
                AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP'
            )
            OR (
                UPPER(LTRIM(RTRIM(Warga_Negara))) <> 'ID'
                AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'PASSPORT'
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
        AND ISNULL(Jenis_Identitas) = 0
        AND (
            (
                UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID'
                AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP'
            )
            OR (
                UPPER(LTRIM(RTRIM(Warga_Negara))) <> 'ID'
                AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'PASSPORT'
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
| Output | (from mapplet input ports) | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(Jenis_Identitas) = 0 AND INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ( (UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP') OR (UPPER(LTRIM(RTRIM(Warga_Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'PASSPORT') ) , 'TRUE', 'FALSE'), 'OTHERS') |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Identitas) = 0 AND ( ( UPPER(LTRIM(RTRIM(Warga_Negara))) = 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'KTP' ) OR ( UPPER(LTRIM(RTRIM(Warga_Negara))) <> 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas))) = 'PASSPORT' ) ), 'TRUE', 'FALSE' ), 'OTHE... |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_indv_jenis_identitas | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
