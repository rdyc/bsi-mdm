# Mapplet `mpl_alamat_last`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_alamat_last |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_cust_all_nvl, m_cust_all_nvl_asscend_lagi, m_cust_all_nvl_fcos_lagi |
| Inputs | ALAMAT, KECAMATAN, KABUPATEN, PROVINSI, KODE_POS |
| Outputs | O_KODEPOS, O_PROVINSI, O_KABUPATEN, O_KECAMATAN, ALAMAT |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nExpression2["Expression2<br/>Expression"]
  nLookup_Reference_Alamat_Gabungan["Lookup_Reference_Alamat_Gabungan<br/>Lookup"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nExpression1
  nExpression --> nLookup_Reference_Alamat_Gabungan
  nExpression1 --> nStandardizer
  nExpression1 --> noutput
  nExpression2 --> noutput
  nLookup_Reference_Alamat_Gabungan --> nExpression1
  nStandardizer --> nExpression2
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 5 output expressions |
| Lookup_Reference_Alamat_Gabungan | Lookup | 'Reference_Alamat_Indonesia' @ Ref_Connection; cond 'Field1 = KODE_POS1'; multi-match=returnAny; persistent cache=false |
| Expression1 | Expression | 4 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: O_PROVINSI -> O_PROVINSI via Reference_Provinsi |
| Expression2 | Expression | 2 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | KODE_POS | 'KODE_POS' |
| Expression | ALAMAT | 'ALAMAT' |
| Expression | KECAMATAN | 'KECAMATAN' |
| Expression | KABUPATEN | 'KABUPATEN' |
| Expression | PROVINSI | 'PROVINSI' |
| Expression1 | O_KODEPOS | 'IIF(ISNULL(KODEPOS), KODE_POS1, KODEPOS)' |
| Expression1 | O_PROVINSI | 'IIF(ISNULL(PROVINSI), PROVINSI1, PROVINSI)' |
| Expression1 | O_KABUPATEN | 'IIF(ISNULL(KABUPATEN), KABUPATEN1, KABUPATEN)' |
| Expression1 | O_KECAMATAN | 'IIF(ISNULL(KECAMATAN), KECAMATAN1, KECAMATAN)' |
| Expression2 | O_PROVINSI | 'O_PROVINSI' |
| Expression2 | PROVINSI | 'REG_REPLACE(O_PROVINSI, '[;\\|]','')' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| O_KODEPOS | LKP:Reference_Alamat_Indonesia.Field1 | Expression1.O_KODEPOS = IIF(ISNULL(KODEPOS), KODE_POS1, KODEPOS); Expression.KODE_POS = KODE_POS; LOOKUP Lookup_Reference_Alamat_Gabungan [Reference_Alamat_Indonesia] on Field1 = KODE_POS1 |
| O_KABUPATEN | LKP:Reference_Alamat_Indonesia.Field3 | LOOKUP Lookup_Reference_Alamat_Gabungan [Reference_Alamat_Indonesia] on Field1 = KODE_POS1; Expression.KODE_POS = KODE_POS; Expression.KABUPATEN = KABUPATEN |
| O_KECAMATAN | LKP:Reference_Alamat_Indonesia.Field4 | LOOKUP Lookup_Reference_Alamat_Gabungan [Reference_Alamat_Indonesia] on Field1 = KODE_POS1; Expression.KODE_POS = KODE_POS; Expression.KECAMATAN = KECAMATAN |
| ALAMAT | (from mapplet input ports) | Expression.ALAMAT = ALAMAT |
| O_PROVINSI | LKP:Reference_Alamat_Indonesia.Field2 | LOOKUP Lookup_Reference_Alamat_Gabungan [Reference_Alamat_Indonesia] on Field1 = KODE_POS1; Expression.KODE_POS = KODE_POS; Expression.PROVINSI = PROVINSI |

---
_MDM_BSI-MPL-mpl_alamat_last | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
