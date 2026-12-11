# Mapplet `mpl_nama_tertukar`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nama_tertukar |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_cust_all_bkp |
| Inputs | NAMA_IDENTITAS, NAMA_PASANGAN |
| Outputs | NAMA_IDENTITAS, NAMA_PASANGAN |

## Data flow

```mermaid
flowchart LR
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  ninput --> noutput
```

## Transformations

| Name | Type | Detail |
|---|---|---|

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NAMA_IDENTITAS | (from mapplet input ports) |  |
| NAMA_PASANGAN | (from mapplet input ports) |  |

---
_MDM_BSI-MPL-mpl_nama_tertukar | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
