# Mapplet `mpl_nama`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nama |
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
| Inputs | NAMA_PASANGAN, NAMA_IDENTITAS, TEMPAT_LAHIR, NAMA_PENGURUS |
| Outputs | NAMA_PASANGAN, NAMA_IDENTITAS, NAMA_PENGURUS |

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
| Expression | Expression | 3 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | OUTPUT_NAMA_PASANGAN | see **E1** below |
| Expression | OUTPUT_NAMA_IDENTITAS | see **E2** below |
| Expression | OUTPUT_NAMA_PENGURUS | `LTRIM(REG_REPLACE(UPPER(NAMA_PENGURUS),'[\r\n\t\!@#$%&*()?/]',' '))` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REPLACESTR(
    1,
    REG_REPLACE(UPPER(Nama_Pasangan), '[\r\n\t\!@#$%&*()?/]', ''),
    '�',
    ''
)
```

**E2**

```sql
REPLACESTR(
    1,
    REG_REPLACE(UPPER(NAMA_IDENTITAS), '[\r\n\t\!@#$%&*()?/]', ''),
    '�',
    ''
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NAMA_IDENTITAS | (from mapplet input ports) | Expression.OUTPUT_NAMA_IDENTITAS = REPLACESTR(1,REG_REPLACE(UPPER(NAMA_IDENTITAS),'[\r\n\t\!@#$%&*()?/]',''), '�', '') |
| NAMA_PASANGAN | (from mapplet input ports) | Expression.OUTPUT_NAMA_PASANGAN = REPLACESTR(1,REG_REPLACE(UPPER(Nama_Pasangan),'[\r\n\t\!@#$%&*()?/]',''), '�', '') |
| NAMA_PENGURUS | (from mapplet input ports) | Expression.OUTPUT_NAMA_PENGURUS = LTRIM(REG_REPLACE(UPPER(NAMA_PENGURUS),'[\r\n\t\!@#$%&*()?/]',' ')) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_nama | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
