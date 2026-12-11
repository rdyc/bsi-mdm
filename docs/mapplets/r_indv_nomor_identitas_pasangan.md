# Mapplet `r_indv_nomor_identitas_pasangan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_nomor_identitas_pasangan |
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
| Inputs | CIF, Status_Perkawinan, Nomor_Identitas_Pasangan, Nomor_Identitas, Tipe_Nasabah, Jenis_identitas |
| Outputs | Output |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_HIST_LOAN["Lookup_HIST_LOAN<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_HIST_LOAN --> nExpression
  ninput --> nExpression
  ninput --> nLookup_HIST_LOAN
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Lookup_HIST_LOAN | Lookup | `HIST_LOAN` @ Stg_Connection; cond `CIF = CIF1`; multi-match=returnAny; persistent cache=false |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND ISNULL(AMOUNT) = 0
        AND AMOUNT>0
        AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED'
        AND ISNULL(Nomor_Identitas_Pasangan) = 0
        AND UPPER(LTRIM(RTRIM(Nomor_Identitas_Pasangan))) <> UPPER(LTRIM(RTRIM(Nomor_Identitas)))
        AND REG_MATCH(UPPER(LTRIM(RTRIM(Nomor_Identitas_Pasangan))), '^[0-9]+$'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | LKP:HIST_LOAN.AMOUNT | Expression.Output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND ISNULL(AMOUNT) = 0 AND AMOUNT>0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND ISNULL(Nomor_Identitas_Pasangan) = 0 AND UPPER(LTRIM(RTRIM(Nomor_Identitas_Pasangan))) <> UPPER(LTRIM(RTRIM(Nomor_Identitas))) AND REG_MATCH(UPPER(LTRIM(RTRIM(Nomor_Identit... |

---
_MDM_BSI-MPL-r_indv_nomor_identitas_pasangan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
