# Mapplet `r_indv_nama_lengkap`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_nama_lengkap |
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
| Inputs | nama_lengkap, nama_ibu_kandung, Tipe_Nasabah |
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
| Expression | output | 'IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPER(LTRIM(RTRIM(nama_lengkap))) <> UPPER(LTRIM(RTRIM(nama_ibu_kandung))) AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^CIF\s+.*') AND UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) != 'NN' AND NOT REG_MATCH(UPPER(RTRIM(LTRIM(nama_lengkap))), '^(DR\\|H\\|HJ\\|MR\\|MRS\\|MS\\|NY\\|TN)\b.*') AND NOT REG_MATCH(UPPER(RTRIM(LTRIM(nama_lengkap))), '^(BIN\\|BINTI\\|IBN)\b.*') --AND NOT REG_MATCH(UPPER(RTRIM(LTRIM(nama_lengkap))), '\b(ST\\|SE...' |
| Expression | output_lama | 'IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPER(LTRIM(RTRIM(nama_lengkap))) <> UPPER(LTRIM(RTRIM(nama_ibu_kandung))) AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^CIF\s+.*') AND UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) != 'NN' AND NOT REG_MATCH(UPPER(RTRIM(LTRIM(nama_lengkap))), '^(DR\\|H\\|HJ\\|MR\\|MRS\\|MS\\|NY\\|TN)\b.*') AND NOT REG_MATCH(UPPER(RTRIM(LTRIM(nama_lengkap))), '^(BIN\\|BINTI\\|IBN)\b.*') --AND NOT REG_MATCH(UPPER(RTRIM(LTRIM(nama_lengkap))), '\b(ST\\|SE...' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| output | (from mapplet input ports) | Expression.output = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPER(LTRIM(RTRIM(nama_lengkap))) <> UPPER(LTRIM(RTRIM(nama_ibu_kandung))) AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^CIF\s+.*') AND UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) != 'NN' AND NOT REG_MATCH(... |
| output_lama | (from mapplet input ports) | Expression.output_lama = IIF( UPPER(LTRIM(RTRIM(Tipe_Nasabah))) = 'R', IIF( ISNULL(nama_lengkap) = 0 AND LENGTH(LTRIM(RTRIM(nama_lengkap))) >= 3 AND REG_MATCH(UPPER(nama_lengkap), '^[A-Za-z ]+$') AND UPPER(LTRIM(RTRIM(nama_lengkap))) <> UPPER(LTRIM(RTRIM(nama_ibu_kandung))) AND NOT REG_MATCH(UPPER(LTRIM(RTRIM(NAMA_LENGKAP))), '^CIF\s+.*') AND UPPER(LTRIM(RTRIM(NAMA_LENGKAP))) != 'NN' AND NOT REG_M... |

---
_MDM_BSI-MPL-r_indv_nama_lengkap | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
