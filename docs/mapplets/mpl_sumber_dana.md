# Mapplet `mpl_sumber_dana`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_sumber_dana |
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
| Inputs | SUMBER_DANA, SUMBER_DANA_BO |
| Outputs | SUMBER_DANA, SUMBER_DANA_BO |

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
| Expression | Expression | 2 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: O_SUMBER_DANA -> O_SUMBER_DANA via Reference_Sumber_Dana; Standardizer2: O_SUMBER_DANA_BO -> O_SUMBER_DANA_BO via Reference_Sumber_Dana |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_SUMBER_DANA | `IIF(ISNULL(SUMBER_DANA) OR LTRIM(SUMBER_DANA) = '', NULL, UPPER(SUMBER_DANA))` |
| Expression | O_SUMBER_DANA_BO | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    ISNULL(SUMBER_DANA_BO) OR LTRIM(SUMBER_DANA_BO) = '',
    NULL,
    UPPER(SUMBER_DANA_BO)
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| SUMBER_DANA | (from mapplet input ports) | Standardizer.O_SUMBER_DANA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEuLVzEfG7z-AauAse1A; Expression.O_SUMBER_DANA = IIF(ISNULL(SUMBER_DANA) OR LTRIM(SUMBER_DANA) = '', NULL, UPPER(SUMBER_DANA)) |
| SUMBER_DANA_BO | (from mapplet input ports) | Standardizer.O_SUMBER_DANA_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGEuLVzEfG7z-AauAse1A; Expression.O_SUMBER_DANA_BO = IIF(ISNULL(SUMBER_DANA_BO) OR LTRIM(SUMBER_DANA_BO) = '', NULL, UPPER(SUMBER_DANA_BO)) |

---
_MDM_BSI-MPL-mpl_sumber_dana | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
