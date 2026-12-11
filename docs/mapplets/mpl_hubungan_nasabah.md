# Mapplet `mpl_hubungan_nasabah`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_hubungan_nasabah |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_CORE_BANKING, m_cust_all_nvl, m_cust_all_nvl_asscend_lagi, m_cust_all_nvl_fcos_lagi |
| Inputs | HUBUNGAN_NASABAH_DENGAN_BANK |
| Outputs | HUBUNGAN_NASABAH_DENGAN_BANK |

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
| Standardizer | TokenStandardiser | Standardizer1: HUBUNGAN_NASABAH_DENGAN_BANK -> HUBUNGAN_NASABAH_DENGAN_BANK via Reference_Hubungan_Nasabah |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| HUBUNGAN_NASABAH_DENGAN_BANK | (from mapplet input ports) | Standardizer.HUBUNGAN_NASABAH_DENGAN_BANK <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:gko-wecREfGUKnQSDE78yQ |

---
_MDM_BSI-MPL-mpl_hubungan_nasabah | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
