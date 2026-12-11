# Mapplet `mpl_no_telp_hp`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_no_telp_hp |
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
| Inputs | NO_TLP_HP, NO_TELP_SELULER_BO, NO_TELP_KANTOR, NO_TLP_TEMPAT_KERJA_BO, NO_HP_PENGURUS, NO_TELP_1 |
| Outputs | NO_TLP_HP, NO_TELP_SELULER_BO, NO_TELP_KANTOR, NO_TLP_TEMPAT_KERJA_BO, NO_HP_PENGURUS, NO_TELP_1 |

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
| Expression | Expression | 6 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |
| Expression | Output1 | see **E2** below |
| Expression | Output3 | see **E3** below |
| Expression | Output2 | see **E4** below |
| Expression | Output4 | see **E5** below |
| Expression | Output5 | see **E6** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    ISNULL(NO_TLP_HP) OR LENGTH(NO_TLP_HP) = 0,
    NULL,
    IIF(
        SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), 1, 2) = '62',
        REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''),
        IIF(
            SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), 1, 1) = '0',
            '62'
            || REG_REPLACE(
                SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), 2),
                '^0+',
                ''
            ),
            '62' || REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', '')
        )
    )
)
```

**E2**

```sql
IIF(
    ISNULL(NO_TELP_SELULER_BO) OR LENGTH(NO_TELP_SELULER_BO) = 0,
    NULL,
    IIF(
        SUBSTR(
            REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''),
            1,
            2
        ) = '62',
        REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''),
        IIF(
            SUBSTR(
                REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''),
                1,
                1
            ) = '0',
            '62'
            || REG_REPLACE(
                SUBSTR(
                    REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''),
                    2
                ),
                '^0+',
                ''
            ),
            '62' || REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', '')
        )
    )
)
```

**E3**

```sql
IIF(
    ISNULL(NO_TELP_KANTOR) OR LENGTH(NO_TELP_KANTOR) = 0,
    NULL,
    IIF(
        SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), 1, 2) = '62',
        REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''),
        IIF(
            SUBSTR(
                REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''),
                1,
                1
            ) = '0',
            '62'
            || REG_REPLACE(
                SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), 2),
                '^0+',
                ''
            ),
            '62' || REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', '')
        )
    )
)
```

**E4**

```sql
IIF(
    ISNULL(NO_TLP_TEMPAT_KERJA_BO) OR LENGTH(NO_TLP_TEMPAT_KERJA_BO) = 0,
    NULL,
    IIF(
        SUBSTR(
            REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''),
            1,
            2
        ) = '62',
        REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''),
        IIF(
            SUBSTR(
                REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''),
                1,
                1
            ) = '0',
            '62'
            || REG_REPLACE(
                SUBSTR(
                    REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''),
                    2
                ),
                '^0+',
                ''
            ),
            '62' || REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', '')
        )
    )
)
```

**E5**

```sql
IIF(
    ISNULL(NO_HP_PENGURUS) OR LENGTH(NO_HP_PENGURUS) = 0,
    NULL,
    IIF(
        SUBSTR(REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), 1, 2) = '62',
        REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''),
        IIF(
            SUBSTR(
                REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''),
                1,
                1
            ) = '0',
            '62'
            || REG_REPLACE(
                SUBSTR(REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), 2),
                '^0+',
                ''
            ),
            '62' || REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', '')
        )
    )
)
```

**E6**

```sql
IIF(
    ISNULL(NO_TELP_1) OR LENGTH(NO_TELP_1) = 0,
    NULL,
    IIF(
        SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), 1, 2) = '62',
        REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''),
        IIF(
            SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), 1, 1) = '0',
            '62'
            || REG_REPLACE(
                SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), 2),
                '^0+',
                ''
            ),
            '62' || REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', '')
        )
    )
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NO_TLP_HP | (from mapplet input ports) | Expression.Output = IIF( ISNULL(NO_TLP_HP) OR LENGTH(NO_TLP_HP) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), 1, 1) = '0', '62' \|\| REG_REPLACE( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_HP), '[^0-9]', ''), 2), '^0+', '' ), '62' \|\| REG_REPLACE(TO_CHAR(NO_TLP_HP... |
| NO_TELP_SELULER_BO | (from mapplet input ports) | Expression.Output1 = IIF( ISNULL(NO_TELP_SELULER_BO) OR LENGTH(NO_TELP_SELULER_BO) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''), 1, 1) = '0', '62' \|\| REG_REPLACE( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_SELULER_BO), '[^0-9]', ''), 2... |
| NO_TLP_TEMPAT_KERJA_BO | (from mapplet input ports) | Expression.Output2 = IIF( ISNULL(NO_TLP_TEMPAT_KERJA_BO) OR LENGTH(NO_TLP_TEMPAT_KERJA_BO) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KERJA_BO), '[^0-9]', ''), 1, 1) = '0', '62' \|\| REG_REPLACE( SUBSTR(REG_REPLACE(TO_CHAR(NO_TLP_TEMPAT_KER... |
| NO_TELP_KANTOR | (from mapplet input ports) | Expression.Output3 = IIF( ISNULL(NO_TELP_KANTOR) OR LENGTH(NO_TELP_KANTOR) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), 1, 1) = '0', '62' \|\| REG_REPLACE( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_KANTOR), '[^0-9]', ''), 2), '^0+', '' ), '62' \|\... |
| NO_HP_PENGURUS | (from mapplet input ports) | Expression.Output4 = IIF( ISNULL(NO_HP_PENGURUS) OR LENGTH(NO_HP_PENGURUS) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), 1, 1) = '0', '62' \|\| REG_REPLACE( SUBSTR(REG_REPLACE(TO_CHAR(NO_HP_PENGURUS), '[^0-9]', ''), 2), '^0+', '' ), '62' \|\... |
| NO_TELP_1 | (from mapplet input ports) | Expression.Output5 = IIF( ISNULL(NO_TELP_1) OR LENGTH(NO_TELP_1) = 0, NULL, IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), 1, 2) = '62', REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), IIF( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), 1, 1) = '0', '62' \|\| REG_REPLACE( SUBSTR(REG_REPLACE(TO_CHAR(NO_TELP_1), '[^0-9]', ''), 2), '^0+', '' ), '62' \|\| REG_REPLACE(TO_CHAR(NO_TELP_... |

---
_MDM_BSI-MPL-mpl_no_telp_hp | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
