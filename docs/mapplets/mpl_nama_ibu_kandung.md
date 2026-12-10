# Mapplet `mpl_nama_ibu_kandung`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nama_ibu_kandung |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_APPEL, m_BSI_SMART, m_BYOND, m_CORE_BANKING, m_DEPOSITO, m_EXA, m_HC_ASSCEND, m_HC_FCOS, m_JFAST, m_LOAN, m_NOS_CLASSIC_CILEM, m_NOS_CLASSIC_GADAI ... |
| Inputs | NAMA_IBU_KANDUNG |
| Outputs | NAMA_IBU_KANDUNG |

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
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | OUT_NAMA_IBU_KANDUNG | 'RTRIM(LTRIM(REG_REPLACE(UPPER(NAMA_IBU_KANDUNG),'[\r\n\t\!@#$%&*()?/]',' ')))' |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NAMA_IBU_KANDUNG | (from mapplet input ports) | Expression.OUT_NAMA_IBU_KANDUNG = RTRIM(LTRIM(REG_REPLACE(UPPER(NAMA_IBU_KANDUNG),'[\r\n\t\!@#$%&*()?/]',' '))) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-08 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_nama_ibu_kandung | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
