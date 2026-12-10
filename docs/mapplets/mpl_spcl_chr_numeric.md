# Mapplet `mpl_spcl_chr_numeric`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_spcl_chr_numeric |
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
| Inputs | KODE_POS, NPWP, NPWP_PENGURUS, KODE_POS_PENGURUS, JUMLAH_TANGGUNGAN |
| Outputs | KODE_POS, NPWP, NPWP_PENGURUS, KODE_POS_PENGURUS, JUMLAH_TANGGUNGAN |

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
| Expression | Expression | 5 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_KODE_POS | 'REG_REPLACE(KODE_POS,'[^0-9]','')' |
| Expression | O_NPWP | 'REG_REPLACE(NPWP,'[^0-9]','')' |
| Expression | O_NPWP_PENGURUS | 'REG_REPLACE(NPWP_PENGURUS,'[^0-9]','')' |
| Expression | O_KODE_POS_PENGURUS | 'REG_REPLACE(KODE_POS_PENGURUS,'[^0-9]','')' |
| Expression | O_JUMLAH_TANGGUNGAN | 'REG_REPLACE(JUMLAH_TANGGUNGAN,'[^0-9]','')' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KODE_POS | (from mapplet input ports) | Expression.O_KODE_POS = REG_REPLACE(KODE_POS,'[^0-9]','') |
| NPWP | (from mapplet input ports) | Expression.O_NPWP = REG_REPLACE(NPWP,'[^0-9]','') |
| NPWP_PENGURUS | (from mapplet input ports) | Expression.O_NPWP_PENGURUS = REG_REPLACE(NPWP_PENGURUS,'[^0-9]','') |
| KODE_POS_PENGURUS | (from mapplet input ports) | Expression.O_KODE_POS_PENGURUS = REG_REPLACE(KODE_POS_PENGURUS,'[^0-9]','') |
| JUMLAH_TANGGUNGAN | (from mapplet input ports) | Expression.O_JUMLAH_TANGGUNGAN = REG_REPLACE(JUMLAH_TANGGUNGAN,'[^0-9]','') |

---
_MDM_BSI-MPL-mpl_spcl_chr_numeric | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
