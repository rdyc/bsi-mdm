# Mapplet `r_indv_tempat_lahir_bo`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_tempat_lahir_bo |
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
| Inputs | Jenis_Pekerjaan, Tipe_nasabah, Tempat_Lahir_bo, Nama_Ibu_Kandung, Nama_Lengkap, Nama_Identitas |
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
        -- (
            --UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' --OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' --OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' --
        ) = 1 IN (UPPER(Jenis_Pekerjaan), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN')
        AND ISNULL(Tempat_Lahir_bo) = 0
        AND LENGTH(LTRIM(RTRIM(Tempat_Lahir_bo))) >= 2
        AND REG_MATCH(UPPER(Tempat_Lahir_bo), '^[A-Za-z ]+$')
        AND UPPER(Tempat_Lahir_bo)<> UPPER(Nama_Ibu_Kandung)
        AND UPPER(Tempat_Lahir_bo) <> UPPER(Nama_Lengkap)
        AND UPPER(Tempat_Lahir_bo) <> UPPER(Nama_Identitas),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_nasabah = 'R', IIF( --( --UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' --OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' --OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' --) = 1 IN (UPPER(Jenis_Pekerjaan), 'PELAJAR/MAHASISWA', 'IBU RUMAH TANGGA', 'ORANG TANPA PEKERJAAN') AND ISNULL(Tempat_Lahir_bo) = 0 AND LENGTH(LTRIM(RTRIM(Tempat_Lahir_bo))) >= 2 AND REG_MATCH(U... |

---
_MDM_BSI-MPL-r_indv_tempat_lahir_bo | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
