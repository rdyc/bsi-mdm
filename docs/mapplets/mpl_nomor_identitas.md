# Mapplet `mpl_nomor_identitas`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_nomor_identitas |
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
| Inputs | NOMOR_IDENTITAS, NO_IDENTITAS_BO, NOMOR_IDENTITAS_PASANGAN, NOMOR_IDENTITAS_PENGURUS, JENIS_IDENTITAS, JENIS_IDENTITAS_BO, JENIS_IDENTITAS_PENGURUS |
| Outputs | NOMOR_IDENTITAS, NO_IDENTITAS_BO, NOMOR_IDENTITAS_PASANGAN, NOMOR_IDENTITAS_PENGURUS |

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
| Expression | Expression | 4 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_NOMOR_IDENTITAS | see **E1** below |
| Expression | O_NO_IDENTITAS_BO | see **E2** below |
| Expression | O_NOMOR_IDENTITAS_PASANGAN | see **E3** below |
| Expression | O_NOMOR_IDENTITAS_PENGURUS | see **E4** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    ISNULL(JENIS_IDENTITAS) OR IN(JENIS_IDENTITAS, 'NPWP', 'NIK', 'KTP'),
    REG_REPLACE(NOMOR_IDENTITAS, '[^0-9]', ''),
    NOMOR_IDENTITAS
)
```

**E2**

```sql
IIF(
    ISNULL(JENIS_IDENTITAS_BO) OR IN(JENIS_IDENTITAS_BO, 'KTP', 'NPWP', 'NIK'),
    REG_REPLACE(NO_IDENTITAS_BO, '[^0-9]', ''),
    NO_IDENTITAS_BO
)
```

**E3**

```sql
IIF(
    ISNULL(JENIS_IDENTITAS) OR IN(JENIS_IDENTITAS, 'KTP', 'NPWP', 'NIK'),
    REG_REPLACE(NOMOR_IDENTITAS_PASANGAN, '[^0-9]', ''),
    REG_REPLACE(NOMOR_IDENTITAS_PASANGAN, '[^0-9]', '')
)
```

**E4**

```sql
IIF(
    ISNULL(JENIS_IDENTITAS_PENGURUS)
    OR IN(JENIS_IDENTITAS_PENGURUS, 'KTP', 'NPWP', 'NIK'),
    REG_REPLACE(NOMOR_IDENTITAS_PENGURUS, '[^0-9]', ''),
    NOMOR_IDENTITAS_PENGURUS
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NOMOR_IDENTITAS | (from mapplet input ports) | Expression.O_NOMOR_IDENTITAS = IIF( ISNULL(JENIS_IDENTITAS) OR IN(JENIS_IDENTITAS,'NPWP','NIK','KTP' ),REG_REPLACE(NOMOR_IDENTITAS,'[^0-9]',''),NOMOR_IDENTITAS) |
| NOMOR_IDENTITAS_PASANGAN | (from mapplet input ports) | Expression.O_NOMOR_IDENTITAS_PASANGAN = IIF( ISNULL(JENIS_IDENTITAS) OR IN(JENIS_IDENTITAS,'KTP','NPWP','NIK'),REG_REPLACE(NOMOR_IDENTITAS_PASANGAN,'[^0-9]',''), REG_REPLACE(NOMOR_IDENTITAS_PASANGAN, '[^0-9]','')) |
| NOMOR_IDENTITAS_PENGURUS | (from mapplet input ports) | Expression.O_NOMOR_IDENTITAS_PENGURUS = IIF( ISNULL(JENIS_IDENTITAS_PENGURUS) OR IN(JENIS_IDENTITAS_PENGURUS,'KTP','NPWP','NIK'),REG_REPLACE(NOMOR_IDENTITAS_PENGURUS,'[^0-9]',''), NOMOR_IDENTITAS_PENGURUS) |
| NO_IDENTITAS_BO | (from mapplet input ports) | Expression.O_NO_IDENTITAS_BO = IIF( ISNULL(JENIS_IDENTITAS_BO) OR IN(JENIS_IDENTITAS_BO,'KTP','NPWP','NIK'),REG_REPLACE(NO_IDENTITAS_BO,'[^0-9]',''),NO_IDENTITAS_BO) |

---
_MDM_BSI-MPL-mpl_nomor_identitas | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
