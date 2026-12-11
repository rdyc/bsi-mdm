# Mapplet `mpl_kewarganegaraan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_kewarganegaraan |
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
| Inputs | WARGA_NEGARA, KEWARGANEGARAAN_BO, KEWARGANEGARAAN_PENGURUS |
| Outputs | WARGA_NEGARA, KEWARGANEGARAAN_BO, KEWARGANEGARAAN_PENGURUS |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer
  nExpression --> noutput
  nStandardizer --> noutput
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 3 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: OUT_WARGA_NEGARA -> OUT_WARGA_NEGARA via Reference_Kode_Negara; Standardizer2: OUT_KEWARGANEGARAAN_BO -> OUT_KEWARGANEGARAAN_BO via Reference_Kode_Negara |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | OUT_WARGA_NEGARA | `IIF(UPPER(WARGA_NEGARA) = 'ID', 'ID', UPPER(WARGA_NEGARA))` |
| Expression | OUT_KEWARGANEGARAAN_BO | `IIF(UPPER(KEWARGANEGARAAN_BO) = 'ID', 'ID', UPPER(KEWARGANEGARAAN_BO))` |
| Expression | OUT_KEWARGANEGARAAN_PENGURUS | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    ISNULL(KEWARGANEGARAAN_PENGURUS)
    OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS)))='',
    NULL,
    IIF(
        UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='ID'
        OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='RESIDENCE'
        OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='Y'
        OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='WNI'
        OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS)))='INDONESIA',
        'WNI',
        'WNA'
    )
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KEWARGANEGARAAN_PENGURUS | (from mapplet input ports) | Expression.OUT_KEWARGANEGARAAN_PENGURUS = IIF(ISNULL(KEWARGANEGARAAN_PENGURUS) OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS)))='',NULL, IIF( UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='ID' OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='RESIDENCE' OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='Y' OR UPPER(LTRIM(RTRIM(KEWARGANEGARAAN_PENGURUS))) ='WNI' OR UPPER(LTRIM(RTRIM(KEWARGANEGARA... |
| WARGA_NEGARA | (from mapplet input ports) | Standardizer.OUT_WARGA_NEGARA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; Expression.OUT_WARGA_NEGARA = IIF(UPPER(WARGA_NEGARA) = 'ID', 'ID', UPPER(WARGA_NEGARA)) |
| KEWARGANEGARAAN_BO | (from mapplet input ports) | Standardizer.OUT_KEWARGANEGARAAN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGqc7VzEfG7z-AauAse1A; Expression.OUT_KEWARGANEGARAAN_BO = IIF(UPPER(KEWARGANEGARAAN_BO) = 'ID', 'ID', UPPER(KEWARGANEGARAAN_BO)) |

---
_MDM_BSI-MPL-mpl_kewarganegaraan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
