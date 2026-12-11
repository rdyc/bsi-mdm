# Mapplet `mpl_nama_lengkap`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nama_lengkap |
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
| Inputs | NAMA_LENGKAP |
| Outputs | NAMA_LENGKAP |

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
| Expression | Expression | 2 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: OUTPUT_NAMALENGKAP -> output via Reference_Custom_Name,Reference_Gelar_Depan,Reference_Gelar_Belakang,Reference_Badan_Usaha |
| Expression1 | Expression | 2 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | NAMA_LENGKAP | `NAMA_LENGKAP` |
| Expression | OUTPUT_NAMALENGKAP | see **E1** below |
| Expression1 | NAMA_LENGKAP | `NAMA_LENGKAP` |
| Expression1 | OUTPUT_NAMALENGKAP | `REPLACESTR(1,REG_REPLACE(UPPER(NAMA_LENGKAP),'[,!@#$%&*()?/.]',''), '�', '')` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REG_REPLACE(
    REPLACESTR(
        1,
        REG_REPLACE(NAMA_LENGKAP, '[\r\n\t\!@#$_%&*()?/""]', ''),
        ' ',
        ''
    ),
    CHR(39),
    ''
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NAMA_LENGKAP | (from mapplet input ports) | Standardizer.output <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLXqQbVzEfG7z-AauAse1A,Remove Reference Table Matches; Expression.OUTPUT_NAMALENGKAP = REG_REPLACE(REPLACESTR(1,REG_REPLACE(NAMA_LENGKAP,'[\r\n\t\!@#$_%&*()?/""]',''), ' ', ''), CHR(39),''); Expression.NAMA_LENGKAP = NAMA_LENGKAP |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_nama_lengkap | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
