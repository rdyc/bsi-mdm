# Mapplet `r_indv_nama_perusahaan_atau_nama_sekolah`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_nama_perusahaan_atau_nama_sekolah |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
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
| Expression | Output | 'IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' OR ( ISNULL(Nama_Perusahaan_1) = 0 AND LENGTH(LTRIM(RTRIM(Nama_Perusahaan_1))) >= 3 AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'NA' AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'N/A' AND REG_MATCH(Nama_Perusahaan_1, '.*[^A-Za-z0-9 ]+.*') = 1 AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'PEMILIK' AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'TANI' AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'WARUNG' AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> '...' |
| Expression | Output_lama | 'IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Status_Pekerjaan))), 'EMPLOYED', 'SELF EMPLOYED') AND ISNULL(Nama_Perusahaan_1) = 0, 'TRUE', 'FALSE' ), 'OTHERS' )' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'EMPLOYED' AND UPPER(LTRIM(RTRIM(Status_Pekerjaan))) <> 'SELF-EMPLOYED' OR ( ISNULL(Nama_Perusahaan_1) = 0 AND LENGTH(LTRIM(RTRIM(Nama_Perusahaan_1))) >= 3 AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'NA' AND UPPER(LTRIM(RTRIM(Nama_Perusahaan_1))) <> 'N/A' AND REG_MATCH(Nama_Perusahaan_1, '.*[^A-Za-z0-9 ]+... |
| Output_lama | (from mapplet input ports) | Expression.Output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( IN(UPPER(LTRIM(RTRIM(Status_Pekerjaan))), 'EMPLOYED', 'SELF EMPLOYED') AND ISNULL(Nama_Perusahaan_1) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_indv_nama_perusahaan_atau_nama_sekolah | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
