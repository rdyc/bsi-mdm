# Mapplet `mpl_nama_no_title`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nama_no_title |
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
| Inputs | NAMA_IBU_KANDUNG |
| Outputs | NAMA_IBU_KANDUNG_NO_TITLE |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer
  nExpression1 --> noutput
  nStandardizer --> nExpression1
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: OUT_NAMA_IBU_NO_TITLE -> OUT_NAMA_IBU_NO_TITLE via Reference_Custom_Name,Reference_Gelar_Depan,Reference_Gelar_Belakang |
| Expression1 | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | NAMA_IBU_KANDUNG_NO_TITLE | see **E1** below |
| Expression1 | NAMA_IBU_KANDUNG_NO_TITLE | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    ISNULL(NAMA_IBU_KANDUNG) OR LTRIM(NAMA_IBU_KANDUNG) = '',
    NULL,
    REG_REPLACE(NAMA_IBU_KANDUNG, '[\r\n\t\!@#$%&*()?/]', ' ')
)
```

**E2**

```sql
IIF(
    ISNULL(NAMA_IBU_KANDUNG) OR LTRIM(NAMA_IBU_KANDUNG) = '',
    NULL,
    REG_REPLACE(UPPER(NAMA_IBU_KANDUNG), '[!@,#$%&*()?/]', '')
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NAMA_IBU_KANDUNG_NO_TITLE | (from mapplet input ports) | Expression1.NAMA_IBU_KANDUNG_NO_TITLE = IIF(ISNULL(NAMA_IBU_KANDUNG) OR LTRIM(NAMA_IBU_KANDUNG) = '', NULL, REG_REPLACE(UPPER(NAMA_IBU_KANDUNG),'[!@,#$%&*()?/]','')); Standardizer.OUT_NAMA_IBU_NO_TITLE <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLXqQbVzEfG7z-AauAse1A,Remove Reference Table Matches; Expression.NAMA_IBU_KANDUNG_NO_TITLE = IIF(ISNULL(NAMA_IBU_KANDUNG) OR... |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_nama_no_title | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
