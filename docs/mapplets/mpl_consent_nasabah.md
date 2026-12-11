# Mapplet `mpl_consent_nasabah`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_consent_nasabah |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_cust_all_nvl, m_cust_all_nvl_ASSCEND, m_cust_all_nvl_FCOS, m_cust_all_nvl_asscend_lagi, m_cust_all_nvl_fcos_lagi |
| Inputs | CONSENT_NASABAH, SRC_SYSTEM |
| Outputs | CONSENT_NASABAH |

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
| Expression | Expression | 2 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | CONSENT_NASABAH | `CONSENT_NASABAH` |
| Expression | O_CONSENT_NASABAH | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    SRC_SYSTEM = 'EXA',
    NULL,
    IIF(
        IN(
            CONSENT_NASABAH,
            'MEMBERIKAN DAN/ATAU MENYEBARL',
            'MENERIMA INFORMASI PROGRAM/PR'
        ),
        REG_REPLACE(
            REG_REPLACE(
                CONSENT_NASABAH,
                'MEMBERIKAN DAN/ATAU MENYEBARL',
                'MEMBERIKAN DAN/ATAU MENYEBARLUASKAN DATA PRIBADI'
            ),
            'MENERIMA INFORMASI PROGRAM/PR',
            'MENERIMA INFORMASI PROGRAM/PRODUK BANK'
        ),
        CONSENT_NASABAH
    )
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| CONSENT_NASABAH | (from mapplet input ports) | Expression.O_CONSENT_NASABAH = IIF(SRC_SYSTEM = 'EXA', NULL,IIF(IN(CONSENT_NASABAH,'MEMBERIKAN DAN/ATAU MENYEBARL','MENERIMA INFORMASI PROGRAM/PR'),REG_REPLACE(REG_REPLACE(CONSENT_NASABAH, 'MEMBERIKAN DAN/ATAU MENYEBARL', 'MEMBERIKAN DAN/ATAU MENYEBARLUASKAN DATA PRIBADI'), 'MENERIMA INFORMASI PROGRAM/PR', 'MENERIMA INFORMASI PROGRAM/PRODUK BANK'),CONSENT_NASABAH)); Expression.CONSENT_NASABAH = CO... |

---
_MDM_BSI-MPL-mpl_consent_nasabah | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
