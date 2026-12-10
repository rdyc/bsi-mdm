# Mapplet `mpl_gender`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_gender |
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
| Inputs | JENIS_KELAMIN, JENIS_KELAMIN_BO, JENIS_KELAMIN_PENGURUS |
| Outputs | JENIS_KELAMIN, JENIS_KELAMIN_BO, JENIS_KELAMIN_PENGURUS |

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
| Expression | Expression | 3 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: O_JENIS_KELAMIN -> O_JENIS_KELAMIN via Reference_Gender; Standardizer2: O_JENIS_KELAMIN_BO -> O_JENIS_KELAMIN_BO via Reference_Gender; Standardizer3: O_JENIS_KELAMIN_PENGURUS -> O_JENIS_KELAMIN_PENGURUS via Reference_Gender |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_JENIS_KELAMIN | 'UPPER(JENIS_KELAMIN)' |
| Expression | O_JENIS_KELAMIN_BO | 'UPPER(JENIS_KELAMIN_BO)' |
| Expression | O_JENIS_KELAMIN_PENGURUS | 'UPPER(JENIS_KELAMIN_PENGURUS)' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| JENIS_KELAMIN | (from mapplet input ports) | Standardizer.O_JENIS_KELAMIN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN = UPPER(JENIS_KELAMIN) |
| JENIS_KELAMIN_BO | (from mapplet input ports) | Standardizer.O_JENIS_KELAMIN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN_BO = UPPER(JENIS_KELAMIN_BO) |
| JENIS_KELAMIN_PENGURUS | (from mapplet input ports) | Standardizer.O_JENIS_KELAMIN_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:nMGrkLVzEfG7z-AauAse1A; Expression.O_JENIS_KELAMIN_PENGURUS = UPPER(JENIS_KELAMIN_PENGURUS) |

---
_MDM_BSI-MPL-mpl_gender | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
