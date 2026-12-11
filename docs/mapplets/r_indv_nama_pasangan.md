# Mapplet `r_indv_nama_pasangan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_nama_pasangan |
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
| Inputs | CIF, Status_Perkawinan, Nama_Pasangan, Nama_Lengkap, Nama_Identitas, Tempat_Lahir, Tipe_Nasabah, Jenis_Identitas |
| Outputs | Output |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_HIST_LOAN1["Lookup_HIST_LOAN1<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_HIST_LOAN1 --> nExpression
  ninput --> nExpression
  ninput --> nLookup_HIST_LOAN1
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Lookup_HIST_LOAN1 | Lookup | `HIST_LOAN` @ Stg_Connection; cond `CIF = CIF1`; multi-match=returnAny; persistent cache=false |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_Nasabah = 'R',
    IIF(
        INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0
        AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED'
        AND ISNULL(AMOUNT) = 0
        AND AMOUNT>0
        AND ISNULL(Nama_Pasangan) = 0
        AND LENGTH(LTRIM(RTRIM(Nama_Pasangan))) > 0
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> UPPER(LTRIM(RTRIM(Nama_Identitas)))
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> UPPER(LTRIM(RTRIM(Tempat_Lahir)))
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> UPPER(LTRIM(RTRIM(Nama_Lengkap)))
        AND REG_MATCH(Nama_Pasangan, '.*[^A-Za-z0-9 ]+.*') = 0
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'CIFTIDAKDIGUNAKAN'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'CIFGANDA'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'NO NAME'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'IBU'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'A'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'B'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'AN'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'NA'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'NN'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'N'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'NAMA'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'NAMA ISTRI'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'NAMA SUAMI'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'NAMA PASANGAN'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'SUAMI'
        AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> 'ISTRI',
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | LKP:HIST_LOAN.AMOUNT | Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( INSTR(UPPER(LTRIM(RTRIM(Jenis_Identitas))), 'NOMOR INDU') = 0 AND UPPER(LTRIM(RTRIM(Status_Perkawinan))) = 'MARRIED' AND ISNULL(AMOUNT) = 0 AND AMOUNT>0 AND ISNULL(Nama_Pasangan) = 0 AND LENGTH(LTRIM(RTRIM(Nama_Pasangan))) > 0 AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> UPPER(LTRIM(RTRIM(Nama_Identitas))) AND UPPER(LTRIM(RTRIM(Nama_Pasangan))) <> UPP... |

---
_MDM_BSI-MPL-r_indv_nama_pasangan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
