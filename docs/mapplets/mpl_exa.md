# Mapplet `mpl_exa`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_exa |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_cust_all_bkp |
| Inputs | PROVINSI_PENGURUS, KOTA_PENGURUS, BENTUK_BADAN_USAHA, BIDANG_USAHA_BD |
| Outputs | KOTA_PENGURUS, PROVINSI_PENGURUS, BENTUK_BADAN_USAHA, BIDANG_USAHA_BD |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_MASTER_T24_BUSINESS_TYPE["Lookup_MASTER_T24_BUSINESS_TYPE<br/>Lookup"]
  nLookup_MASTER_T24_EMPLOYERSBUSS["Lookup_MASTER_T24_EMPLOYERSBUSS<br/>Lookup"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_MASTER_T24_BUSINESS_TYPE --> nExpression
  nLookup_MASTER_T24_EMPLOYERSBUSS --> nExpression
  nStandardizer --> nExpression
  ninput --> nLookup_MASTER_T24_BUSINESS_TYPE
  ninput --> nLookup_MASTER_T24_EMPLOYERSBUSS
  ninput --> nStandardizer
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: PROVINSI_PENGURUS -> PROVINSI_PENGURUS via Reference_Prov_Sem; Standardizer2: KOTA_PENGURUS -> KOTA_PENGURUS via Reference_Kota_Sem |
| Expression | Expression | 4 output expressions |
| Lookup_MASTER_T24_BUSINESS_TYPE | Lookup | 'MASTER_T24_BUSINESS_TYPE' @ EXA; cond 'ID = BENTUK_BADAN_USAHA'; multi-match=returnAny; persistent cache=false |
| Lookup_MASTER_T24_EMPLOYERSBUSS | Lookup | 'MASTER_T24_EMPLOYERSBUSS' @ EXA; cond 'ID = BIDANG_USAHA_BD'; multi-match=returnAny; persistent cache=false |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | PROVINSI_PENGURUS | 'PROVINSI_PENGURUS' |
| Expression | O_KOTA_PENGURUS | 'RTRIM(LTRIM(REG_REPLACE(KOTA_PENGURUS, '[;\\|]','')))' |
| Expression | O_BENTUK_BADAN_USAHA | 'UPPER(BENTUK_BADAN_USAHA)' |
| Expression | O_BIDANG_USAHA_BD | 'UPPER(BIDANG_USAHA_BD)' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KOTA_PENGURUS | (from mapplet input ports) | Expression.O_KOTA_PENGURUS = RTRIM(LTRIM(REG_REPLACE(KOTA_PENGURUS, '[;\\|]',''))); Standardizer.KOTA_PENGURUS <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:8kA_u-SWEfGnjRHgG3Dqbg |
| PROVINSI_PENGURUS | (from mapplet input ports) | Expression.PROVINSI_PENGURUS = PROVINSI_PENGURUS; Standardizer.PROVINSI_PENGURUS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:yAU-COSWEfGnjRHgG3Dqbg |

---
_MDM_BSI-MPL-mpl_exa | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
