# Mapplet `r_nindv_namapengurus_namapenanggungjawab`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_namapengurus_namapenanggungjawab |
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
| Inputs | Nama_pengurus, Tipe_Nasabah |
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
        ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0
        AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2
        AND REG_MATCH(UPPER(Nama_pengurus), '^[A-Za-z ]+$')
        AND NOT IN(
            UPPER(Nama_pengurus),
            'NAMA_LENGKAP',
            'NAMA BRIS',
            'NAMA BNIS',
            'PENGURUS',
            'DIREKTUR',
            'KETUA',
            'ANGGOTA',
            'KOPERASI',
            'PEMILIK',
            'NO NAME',
            'IBU',
            'ANGGOTA KOPERASI'
        )
        AND UPPER(SUBSTR(LTRIM(RTRIM(Nama_pengurus)), 1, 4)) <> 'NAMA',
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
        ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0
        AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2
        AND REG_MATCH(UPPER(Nama_pengurus), '^[A-Za-z ]+$'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF(Tipe_Nasabah !='R', IIF(ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0 AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2 AND REG_MATCH(UPPER(Nama_pengurus), '^[A-Za-z ]+$') AND NOT IN(UPPER(Nama_pengurus), 'NAMA_LENGKAP', 'NAMA BRIS', 'NAMA BNIS', 'PENGURUS', 'DIREKTUR', 'KETUA', 'ANGGOTA', 'KOPERASI', 'PEMILIK', 'NO NAME', 'IBU', 'ANGGOTA KOPERASI') AND UPPER(SUBSTR(LTRIM(RTRIM(Nama_pen... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF(Tipe_Nasabah !='R', IIF(ISNULL(LTRIM(RTRIM(Nama_pengurus)))=0 AND LENGTH(LTRIM(RTRIM(Nama_pengurus))) >= 2 AND REG_MATCH(UPPER(Nama_pengurus), '^[A-Za-z ]+$') , 'TRUE', 'FALSE'),'OTHERS') |

---
_MDM_BSI-MPL-r_nindv_namapengurus_namapenanggungjawab | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
