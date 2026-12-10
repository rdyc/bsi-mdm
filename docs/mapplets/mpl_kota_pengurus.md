# Mapplet `mpl_kota_pengurus`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kota_pengurus |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_APPEL, m_BSI_SMART, m_BYOND, m_CORE_BANKING, m_EXA, m_HC_ASSCEND, m_HC_FCOS, m_JFAST, m_NOS_CLASSIC_CILEM, m_NOS_CLASSIC_GADAI, m_NOS_CLASSIC_MIGOL, m_NOS_CLASSIC_MIGOL_TOPUP ... |
| Inputs | KOTA_PENGURUS |
| Outputs | KOTA_PENGURUS |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nStandardizer --> nExpression
  ninput --> nStandardizer
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: KOTA_PENGURUS -> KOTA_PENGURUS via Reference_Kota_Kabupaten1 |
| Expression | Expression | 2 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | KOTA_PENGURUS | 'KOTA_PENGURUS' |
| Expression | O_KOTA_PENGURUS | 'LTRIM(RTRIM(REG_REPLACE(KOTA_PENGURUS, '[;\\|]','')))' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KOTA_PENGURUS | (from mapplet input ports) | Expression.O_KOTA_PENGURUS = LTRIM(RTRIM(REG_REPLACE(KOTA_PENGURUS, '[;\\|]',''))); Expression.KOTA_PENGURUS = KOTA_PENGURUS; Standardizer.KOTA_PENGURUS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:uNxPIeMvEfG7Bjwn97Umgw |

---
_MDM_BSI-MPL-mpl_kota_pengurus | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
