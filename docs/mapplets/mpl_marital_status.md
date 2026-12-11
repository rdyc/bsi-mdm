# Mapplet `mpl_marital_status`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_marital_status |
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
| Inputs | STATUS_PERKAWINAN, STATUS_PERNIKAHAN_BO, JENIS_KELAMIN, JENIS_KELAMIN_BO |
| Outputs | STATUS_PERKAWINAN, STATUS_PERNIKAHAN_BO |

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
| Standardizer | TokenStandardiser | Standardizer1: OUT_STATUS_PERKAWINAN -> OUT_STATUS_PERKAWINAN via Reference_Marital_Status; Standardizer2: OUT_STATUS_PERNIKAHAN_BO -> OUT_STATUS_PERNIKAHAN_BO via Reference_Marital_Status |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | OUT_STATUS_PERKAWINAN | see **E1** below |
| Expression | OUT_STATUS_PERNIKAHAN_BO | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    UPPER(STATUS_PERKAWINAN) = 'DUDA/JANDA',
    IIF(
        JENIS_KELAMIN = 'FEMALE',
        'WIDOWED',
        IIF(JENIS_KELAMIN = 'MALE', 'WIDOWED2', UPPER(STATUS_PERKAWINAN))
    ),
    UPPER(STATUS_PERKAWINAN)
)
```

**E2**

```sql
IIF(
    UPPER(STATUS_PERNIKAHAN_BO) = 'DUDA/JANDA',
    IIF(
        JENIS_KELAMIN_BO = 'FEMALE',
        'WIDOWED',
        IIF(
            JENIS_KELAMIN_BO = 'MALE',
            'WIDOWED2',
            UPPER(STATUS_PERNIKAHAN_BO)
        )
    ),
    UPPER(STATUS_PERNIKAHAN_BO)
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| STATUS_PERKAWINAN | (from mapplet input ports) | Standardizer.OUT_STATUS_PERKAWINAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.OUT_STATUS_PERKAWINAN = IIF( UPPER(STATUS_PERKAWINAN) = 'DUDA/JANDA', IIF(JENIS_KELAMIN = 'FEMALE', 'WIDOWED', IIF(JENIS_KELAMIN = 'MALE', 'WIDOWED2', UPPER(STATUS_PERKAWINAN))), UPPER(STATUS_PERKAWINAN)) |
| STATUS_PERNIKAHAN_BO | (from mapplet input ports) | Standardizer.OUT_STATUS_PERNIKAHAN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.OUT_STATUS_PERNIKAHAN_BO = IIF( UPPER(STATUS_PERNIKAHAN_BO) = 'DUDA/JANDA', IIF(JENIS_KELAMIN_BO = 'FEMALE', 'WIDOWED', IIF(JENIS_KELAMIN_BO = 'MALE', 'WIDOWED2', UPPER(STATUS_PERNIKAHAN_BO))), UPPER(STATUS_PERNIKAHAN_BO)) |

---
_MDM_BSI-MPL-mpl_marital_status | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
