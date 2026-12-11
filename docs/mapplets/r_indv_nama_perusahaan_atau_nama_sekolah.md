# Mapplet `r_indv_nama_perusahaan_atau_nama_sekolah`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_nama_perusahaan_atau_nama_sekolah |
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
| Inputs | Nama_Perusahaan_1, Status_Pekerjaan, Tipe_nasabah |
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
    Tipe_Nasabah = 'R',
    IIF(
        UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED'
        AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED'
        OR (
            ISNULL(Nama_Perusahaan_1) = 0
            AND LENGTH(LTRIM(RTRIM(Nama_Perusahaan_1))) >= 3
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'NA'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'N/A'
            AND REG_MATCH(Nama_Perusahaan_1, '.*[^A-Za-z0-9 ]+.*') = 1
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PEMILIK'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'TANI'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'WARUNG'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'RUMAH'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'V'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'SEMBAKO'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'LAINNYA'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PETANI'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'SAWAH'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'KONVEKSI'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PETERNAKAN'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'ORANG TUA'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'JASA CUCI AC'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'IBU RUMAH TANGGA'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'WIRASWASTA'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'IRT'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PERUSAHAAN'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PEGAWAI NEGERI'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PERKEBUNAN'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PERDAGANGAN'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'TIDAK ADA'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'INTERIOR'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'KEBUN SAWIT'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PEDAGANG'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'JASA ANGKUTAN'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'USAHA'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PRODUKSI KERUPUK'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'DAGANG'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'DISTRIK NAVIGASI'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'GURU TK'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'RUMAH SAKIT UMUM'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'DIRI SENDIRI'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PAKAIAN JADI'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'APOTEK'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PENSIUNAN'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'FROZEN FOOD'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'NAMA PT'
            AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'NOTARIS PPAT'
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
        IN(UPPER(LTRIM(RTRIM(Status_Pekerjaan))), 'EMPLOYED', 'SELF EMPLOYED')
        AND ISNULL(Nama_Perusahaan_1) = 0,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' OR ( ISNULL(Nama_Perusahaan_1) = 0 AND LENGTH(LTRIM(RTRIM(Nama_Perusahaan_1))) >= 3 AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'NA' AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'N/A' AND REG_MATCH(Nama_Perusahaan_1, '.*[^A-Za-z0-9 ]+... |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Status_Pekerjaan))), 'EMPLOYED', 'SELF EMPLOYED') AND ISNULL(Nama_Perusahaan_1) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_indv_nama_perusahaan_atau_nama_sekolah | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
