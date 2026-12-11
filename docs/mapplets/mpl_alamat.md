# Mapplet `mpl_alamat`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_alamat |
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
| Inputs | ALAMAT_PERUSAHAAN, ALAMAT_SESUAI_DOMISILI_BO, ALAMAT_TEMPAT_KERJA_BO, ALAMAT_PENGURUS |
| Outputs | ALAMAT_PERUSAHAAN, ALAMAT_SESUAI_DOMISILI_BO, ALAMAT_TEMPAT_KERJA_BO, ALAMAT_PENGURUS |

## Data flow

```mermaid
flowchart LR
  nExpression1["Expression1<br/>Expression"]
  nExpression3["Expression3<br/>Expression"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression1 --> noutput
  nExpression3 --> nStandardizer
  nStandardizer --> nExpression1
  ninput --> nExpression3
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: O_ALAMAT_PERUSAHAAN -> ALAMAT_PERUSAHAAN via Reference_Alamat; Standardizer4: O_ALAMAT_SESUAI_DOMISILI_BO -> ALAMAT_SESUAI_DOMISILI_BO via Reference_Alamat; Standardizer2: O_ALAMAT_TEMPAT_KERJA_BO -> ALAMAT_TEMPAT_KERJA_BO via Reference_Alamat; Standardizer3: O_ALAMAT_PENGURUS -> ALAMAT_PENGURUS via Reference_Alamat |
| Expression1 | Expression | 4 output expressions |
| Expression3 | Expression | 4 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression1 | O_ALAMAT_PERUSAHAAN | `REG_REPLACE(UPPER(ALAMAT_PERUSAHAAN), 'ALAMAT', '')` |
| Expression1 | O_ALAMAT_SESUAI_DOMISILI_BO | `REG_REPLACE(UPPER(ALAMAT_SESUAI_DOMISILI_BO), 'ALAMAT', '')` |
| Expression1 | O_ALAMAT_TEMPAT_KERJA_BO | `REG_REPLACE(UPPER(ALAMAT_TEMPAT_KERJA_BO), 'ALAMAT', '')` |
| Expression1 | O_ALAMAT_PENGURUS | `REG_REPLACE(UPPER(ALAMAT_PENGURUS), 'ALAMAT', '')` |
| Expression3 | O_ALAMAT_PERUSAHAAN | see **E1** below |
| Expression3 | O_ALAMAT_SESUAI_DOMISILI_BO | see **E2** below |
| Expression3 | O_ALAMAT_TEMPAT_KERJA_BO | see **E3** below |
| Expression3 | O_ALAMAT_PENGURUS | see **E4** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REG_REPLACE(
    REPLACESTR(
        1,
        REPLACESTR(
            1,
            REPLACESTR(
                1,
                REPLACESTR(
                    1,
                    REG_REPLACE(UPPER(ALAMAT_PERUSAHAAN), 'ALAMAT', ''),
                    'JL.',
                    'JALAN '
                ),
                'JLN.',
                'JALAN '
            ),
            'GG.',
            'GANG '
        ),
        'GANG.',
        'GANG '
    ),
    '[\r\n\\t!@#$%&*()_?/-]',
    ' '
)
```

**E2**

```sql
REG_REPLACE(
    REPLACESTR(
        1,
        REPLACESTR(
            1,
            REPLACESTR(
                1,
                REPLACESTR(
                    1,
                    REG_REPLACE(
                        UPPER(ALAMAT_SESUAI_DOMISILI_BO),
                        'ALAMAT',
                        ''
                    ),
                    'JL.',
                    'JALAN '
                ),
                'JLN.',
                'JALAN '
            ),
            'GG.',
            'GANG '
        ),
        'GANG.',
        'GANG '
    ),
    '[\r\n\\t!@#$%&*()_?/-]',
    ''
)
```

**E3**

```sql
REPLACESTR(
    1,
    REPLACESTR(
        1,
        REPLACESTR(
            1,
            REPLACESTR(
                1,
                REG_REPLACE(UPPER(ALAMAT_TEMPAT_KERJA_BO), 'ALAMAT', ''),
                'JL.',
                'JALAN '
            ),
            'JLN.',
            'JALAN '
        ),
        'GG.',
        'GANG '
    ),
    'GANG.',
    'GANG '
)
```

**E4**

```sql
REPLACESTR(
    1,
    REPLACESTR(
        1,
        REPLACESTR(
            1,
            REPLACESTR(
                1,
                REG_REPLACE(UPPER(ALAMAT_PENGURUS), 'ALAMAT', ''),
                'JL.',
                'JALAN '
            ),
            'JLN.',
            'JALAN '
        ),
        'GG.',
        'GANG '
    ),
    'GANG.',
    'GANG '
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| ALAMAT_PERUSAHAAN | (from mapplet input ports) | Expression1.O_ALAMAT_PERUSAHAAN = REG_REPLACE(UPPER(ALAMAT_PERUSAHAAN), 'ALAMAT', ''); Standardizer.ALAMAT_PERUSAHAAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_PERUSAHAAN = REG_REPLACE(REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(ALAMAT_PERUSAHAAN), 'ALAMAT', ''),'JL.','JALAN '),'JLN.','JALAN '),'G... |
| ALAMAT_SESUAI_DOMISILI_BO | (from mapplet input ports) | Expression1.O_ALAMAT_SESUAI_DOMISILI_BO = REG_REPLACE(UPPER(ALAMAT_SESUAI_DOMISILI_BO), 'ALAMAT', ''); Standardizer.ALAMAT_SESUAI_DOMISILI_BO <- Standardizer4 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_SESUAI_DOMISILI_BO = REG_REPLACE(REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(ALAMAT_SESUAI_DOMISILI_BO), 'ALAMAT',... |
| ALAMAT_TEMPAT_KERJA_BO | (from mapplet input ports) | Expression1.O_ALAMAT_TEMPAT_KERJA_BO = REG_REPLACE(UPPER(ALAMAT_TEMPAT_KERJA_BO), 'ALAMAT', ''); Standardizer.ALAMAT_TEMPAT_KERJA_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_TEMPAT_KERJA_BO = REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(ALAMAT_TEMPAT_KERJA_BO), 'ALAMAT', ''),'JL.','JALAN '),'JLN.'... |
| ALAMAT_PENGURUS | (from mapplet input ports) | Expression1.O_ALAMAT_PENGURUS = REG_REPLACE(UPPER(ALAMAT_PENGURUS), 'ALAMAT', ''); Standardizer.ALAMAT_PENGURUS <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.O_ALAMAT_PENGURUS = REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REPLACESTR(1,REG_REPLACE(UPPER(ALAMAT_PENGURUS), 'ALAMAT', ''),'JL.','JALAN '),'JLN.','JALAN '),'GG.','GANG '),'GANG.','... |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_alamat | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
