# Mapplet `r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab |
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
| Inputs | nomor_identitas_pengurus, jenis_identitas_pengurus, jenis_kelamin_pengurus, tgl_lahir_pengurus, Tipe_Nasabah |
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
| Expression | Output | 'IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(RTRIM(LTRIM(jenis_kelamin_pengurus)))) = 0 AND UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'BADAN USAHA' AND UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'CORP' AND ( UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) = 'MALE' OR UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) = 'FEMALE' ) AND ( -- Jika bukan KTP → cukup valid gender UPPER(LTRIM(RTRIM(jenis_identitas_pengurus))) <> 'KTP' OR -- Jika KTP → validasi NIK + DOB ( UPPER(LTRIM(RTRIM(jenis_identitas_pengurus))) = 'KTP' AND ( ( TO_INTEGER(SUBSTR(IIF(REG_MATCH(nomor_identitas_pe...' |
| Expression | Output_Lama | 'IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus)))) = 0 AND (UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'CORP' OR UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'BADAN USAHA'), 'TRUE', 'FALSE' ), 'OTHERS' )' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(RTRIM(LTRIM(jenis_kelamin_pengurus)))) = 0 AND UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'BADAN USAHA' AND UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'CORP' AND ( UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) = 'MALE' OR UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) = 'FEMALE' ) AND ( -- Jika bukan KTP → cuku... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( UPPER(RTRIM(LTRIM(Tipe_Nasabah))) != 'R', IIF( ISNULL(UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus)))) = 0 AND (UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'CORP' OR UPPER(LTRIM(RTRIM(jenis_kelamin_pengurus))) <> 'BADAN USAHA'), 'TRUE', 'FALSE' ), 'OTHERS' ) |

---
_MDM_BSI-MPL-r_nindv_jeniskelaminpengurus_jeniskelaminpenanggungjawab | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
