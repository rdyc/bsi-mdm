# Mapplet `r_indv_jenis_pekerjaan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_jenis_pekerjaan |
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
| Inputs | Jenis_Pekerjaan, Tipe_Nasabah, Jenis_Identitas |
| Outputs | Output, Output_lama |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_C_BO_JOBTITLE["Lookup_C_BO_JOBTITLE<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_C_BO_JOBTITLE --> nExpression
  ninput --> nExpression
  ninput --> nLookup_C_BO_JOBTITLE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Lookup_C_BO_JOBTITLE | Lookup | `C_BO_JOBTITLE` @ CMX_ORS; cond `DESCRIPTION = Jenis_Pekerjaan`; multi-match=returnAny; persistent cache=true |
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
IIF (
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF (
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU')=0
        AND ISNULL(Jenis_Pekerjaan) = 0
        AND UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))) <> 'LAINNYA',
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF (
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(Jenis_Pekerjaan)=0,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R' , IIF ( INSTR( UPPER(LTRIM(RTRIM(Jenis_Identitas))) , 'NOMOR INDU')=0 AND ISNULL(Jenis_Pekerjaan) = 0 AND UPPER(LTRIM(RTRIM(Jenis_Pekerjaan))) <> 'LAINNYA' , 'TRUE', 'FALSE') , 'OTHERS') |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF ( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(Jenis_Pekerjaan)=0, 'TRUE', 'FALSE' ), 'OTHERS' ) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_indv_jenis_pekerjaan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
