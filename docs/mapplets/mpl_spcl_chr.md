# Mapplet `mpl_spcl_chr`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_spcl_chr |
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
| Inputs | JUMLAH_SUMBER_DANA, TEMPAT_LAHIR, TEMPAT_LAHIR_BO, PEKERJAAN_BO, NAMA_WALI, PROVINSI_PENGURUS, KECAMATAN_PENGURUS, KELURAHAN_PENGURUS |
| Outputs | JUMLAH_SUMBER_DANA, TEMPAT_LAHIR, TEMPAT_LAHIR_BO, PEKERJAAN_BO, NAMA_WALI, PROVINSI_PENGURUS, KECAMATAN_PENGURUS, KELURAHAN_PENGURUS |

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
| Expression | Expression | 8 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_JUMLAH_SUMBER_DANA | see **E1** below |
| Expression | O_TEMPAT_LAHIR | see **E2** below |
| Expression | O_TEMPAT_LAHIR_BO | see **E3** below |
| Expression | O_PEKERJAAN_BO | `REG_REPLACE(REG_REPLACE(UPPER(PEKERJAAN_BO),'[!@#$%&*()?""]',''), CHR(39), '')` |
| Expression | O_NAMA_WALI | `REG_REPLACE(REG_REPLACE((NAMA_WALI),'[!@#$_%&*()?""]',''), CHR(39), '')` |
| Expression | O_PROVINSI_PENGURUS | see **E4** below |
| Expression | O_KECAMATAN_PENGURUS | see **E5** below |
| Expression | O_KELURAHAN_PENGURUS | see **E6** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
REG_REPLACE(
    REG_REPLACE(UPPER(JUMLAH_SUMBER_DANA), '[!@#$%&*()?/""]', ''),
    CHR(39),
    ''
)
```

**E2**

```sql
RTRIM(
    LTRIM(
        REG_REPLACE(
            REPLACESTR(
                1,
                REG_REPLACE(
                    UPPER(TEMPAT_LAHIR),
                    '[\r\n\\t!@#.$%,&*()_?/""-]',
                    ''
                ),
                'CIF TIDAK DIGUNAKAN',
                ''
            ),
            CHR(39),
            ''
        )
    )
)
```

**E3**

```sql
REG_REPLACE(
    REPLACESTR(
        1,
        REG_REPLACE(UPPER(TEMPAT_LAHIR_BO), '[!@#_$%&-*.,()?/""]', ''),
        'CIF TIDAK DIGUNAKAN',
        ''
    ),
    CHR(39),
    ''
)
```

**E4**

```sql
LTRIM(
    REPLACESTR(
        1,
        REG_REPLACE(UPPER(PROVINSI_PENGURUS), '[,.!@#$%&*/]', ''),
        'PROVINSI',
        '',
        'PROPINSI',
        '',
        'PROV',
        ''
    )
)
```

**E5**

```sql
LTRIM(
    REPLACESTR(
        1,
        REG_REPLACE(UPPER(KECAMATAN_PENGURUS), '[,.!@#$%&*/]', ''),
        'KECAMATAN',
        '',
        'KEC',
        ''
    )
)
```

**E6**

```sql
LTRIM(
    REPLACESTR(
        1,
        REG_REPLACE(UPPER(KELURAHAN_PENGURUS), '[,.!@#$%&*/]', ''),
        'KELURAHAN',
        '',
        'KEL',
        ''
    )
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| JUMLAH_SUMBER_DANA | (from mapplet input ports) | Expression.O_JUMLAH_SUMBER_DANA = REG_REPLACE(REG_REPLACE(UPPER(JUMLAH_SUMBER_DANA),'[!@#$%&*()?/""]',''), CHR(39), '') |
| TEMPAT_LAHIR_BO | (from mapplet input ports) | Expression.O_TEMPAT_LAHIR_BO = REG_REPLACE(REPLACESTR(1,REG_REPLACE(UPPER(TEMPAT_LAHIR_BO),'[!@#_$%&-*.,()?/""]',''), 'CIF TIDAK DIGUNAKAN', ''), CHR(39), '') |
| PEKERJAAN_BO | (from mapplet input ports) | Expression.O_PEKERJAAN_BO = REG_REPLACE(REG_REPLACE(UPPER(PEKERJAAN_BO),'[!@#$%&*()?""]',''), CHR(39), '') |
| NAMA_WALI | (from mapplet input ports) | Expression.O_NAMA_WALI = REG_REPLACE(REG_REPLACE((NAMA_WALI),'[!@#$_%&*()?""]',''), CHR(39), '') |
| PROVINSI_PENGURUS | (from mapplet input ports) | Expression.O_PROVINSI_PENGURUS = LTRIM(REPLACESTR(1,REG_REPLACE(UPPER(PROVINSI_PENGURUS),'[,.!@#$%&*/]',''), 'PROVINSI', '', 'PROPINSI', '', 'PROV', '')) |
| KECAMATAN_PENGURUS | (from mapplet input ports) | Expression.O_KECAMATAN_PENGURUS = LTRIM(REPLACESTR(1,REG_REPLACE(UPPER(KECAMATAN_PENGURUS),'[,.!@#$%&*/]',''), 'KECAMATAN', '', 'KEC', '')) |
| KELURAHAN_PENGURUS | (from mapplet input ports) | Expression.O_KELURAHAN_PENGURUS = LTRIM(REPLACESTR(1,REG_REPLACE(UPPER(KELURAHAN_PENGURUS),'[,.!@#$%&*/]',''), 'KELURAHAN', '', 'KEL', '')) |
| TEMPAT_LAHIR | (from mapplet input ports) | Expression.O_TEMPAT_LAHIR = RTRIM(LTRIM(REG_REPLACE(REPLACESTR(1,REG_REPLACE(UPPER(TEMPAT_LAHIR),'[\r\n\\t!@#.$%,&*()_?/""-]',''), 'CIF TIDAK DIGUNAKAN', ''), CHR(39),''))) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_spcl_chr | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
