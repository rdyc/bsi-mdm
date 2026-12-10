# Mapplet `mpl_kode_negara`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kode_negara |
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
| Inputs | NEGARA_PENGURUS, NEGARA_1, NEGARA |
| Outputs | NEGARA_PENGURUS, NEGARA_1, NEGARA |

## Data flow

```mermaid
flowchart LR
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nStandardizer --> noutput
  ninput --> nStandardizer
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: NEGARA_PENGURUS -> NEGARA_PENGURUS via Reference_Kode_Negara; Standardizer2: NEGARA_1 -> NEGARA_1 via Reference_Kode_Negara; Standardizer3: NEGARA -> NEGARA via Reference_Kode_Negara |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NEGARA_PENGURUS | (from mapplet input ports) | Standardizer.NEGARA_PENGURUS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A |
| NEGARA_1 | (from mapplet input ports) | Standardizer.NEGARA_1 <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A |
| NEGARA | (from mapplet input ports) | Standardizer.NEGARA <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A |

---
_MDM_BSI-MPL-mpl_kode_negara | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
