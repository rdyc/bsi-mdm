# Mapplet `mpl_jenis_identitas`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_jenis_identitas |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_APPEL, m_BSI_SMART, m_BYOND, m_CORE_BANKING, m_EXA, m_HC_ASSCEND, m_HC_FCOS, m_JFAST, m_NOS_CLASSIC_CILEM, m_NOS_CLASSIC_GADAI, m_NOS_CLASSIC_MIGOL, m_NOS_CLASSIC_MIGOL_TOPUP ... |
| Inputs | JENIS_IDENTITAS, JENIS_IDENTITAS_BO, JENIS_IDENTITAS_PENGURUS |
| Outputs | JENIS_IDENTITAS, JENIS_IDENTITAS_BO, JENIS_IDENTITAS_PENGURUS |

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
| Standardizer | TokenStandardiser | Standardizer1: JENIS_IDENTITAS -> JENIS_IDENTITAS via Reference_Jenis_Identitas; Standardizer2: JENIS_IDENTITAS_BO -> JENIS_IDENTITAS_BO via Reference_Jenis_Identitas; Standardizer3: JENIS_IDENTITAS_PENGURUS -> JENIS_IDENTITAS_PENGURUS via Reference_Jenis_Identitas |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| JENIS_IDENTITAS | (from mapplet input ports) | Standardizer.JENIS_IDENTITAS <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA |
| JENIS_IDENTITAS_BO | (from mapplet input ports) | Standardizer.JENIS_IDENTITAS_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA |
| JENIS_IDENTITAS_PENGURUS | (from mapplet input ports) | Standardizer.JENIS_IDENTITAS_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:XaqBUOI3EfGw5fUKc8RPoA |

---
_MDM_BSI-MPL-mpl_jenis_identitas | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
