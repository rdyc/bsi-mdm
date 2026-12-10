# Mapplet `mpl_pendidikan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_pendidikan |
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
| Inputs | PENDIDIKAN |
| Outputs | PENDIDIKAN |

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
| Standardizer | TokenStandardiser | Standardizer1: PENDIDIKAN -> PENDIDIKAN via Reference_Pendidikan |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| PENDIDIKAN | (from mapplet input ports) | Standardizer.PENDIDIKAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:dbPC99zxEfGxNtXVNZ9-wA |

---
_MDM_BSI-MPL-mpl_pendidikan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
