# Mapplet `mpl_kewarganegaraan_standalone`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kewarganegaraan_standalone |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_DEPOSITO, m_LOAN, m_SUPERCIF, m_TAB_ACCOUNT |
| Inputs | WARGA_NEGARA |
| Outputs | WARGA_NEGARA |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer
  nStandardizer --> noutput
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: OUT_WARGA_NEGARA -> OUT_WARGA_NEGARA via Reference_Kode_Negara |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | OUT_WARGA_NEGARA | 'IIF(UPPER(WARGA_NEGARA) = 'ID', 'ID', UPPER(WARGA_NEGARA))' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| WARGA_NEGARA | (from mapplet input ports) | Standardizer.OUT_WARGA_NEGARA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; Expression.OUT_WARGA_NEGARA = IIF(UPPER(WARGA_NEGARA) = 'ID', 'ID', UPPER(WARGA_NEGARA)) |

---
_MDM_BSI-MPL-mpl_kewarganegaraan_standalone | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
