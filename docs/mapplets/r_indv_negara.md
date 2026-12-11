# Mapplet `r_indv_negara`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_negara |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Reusable_Rules |
| Used by | m_prf_view_customer_360_bak, mpl_rules |
| Inputs | Kabupaten, Provinsi, Negara, Tipe_Nasabah |
| Outputs | Output, Output_Lama |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_C_BO_COUNTRY["Lookup_C_BO_COUNTRY<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_C_BO_COUNTRY --> nExpression
  ninput --> nLookup_C_BO_COUNTRY
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |
| Lookup_C_BO_COUNTRY | Lookup | `C_BO_COUNTRY` @ CMX_ORS; cond `COUNTRY_NAME = Negara`; multi-match=returnAny; persistent cache=true |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |
| Expression | Output_Lama | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_nasabah = 'R',
    IIF(
        ISNULL(Negara) = 0
        AND ISNULL(Provinsi) = 0
        AND ISNULL(Kabupaten) = 0
        AND (
            -- Luar Indonesia (
                UPPER(Negara)<> 'ID'
                AND Provinsi = '9999'
                AND Kabupaten = '9999'
            )
            OR -- Indonesia (
                UPPER(Negara) = 'ID'
                AND Provinsi <> '9999'
                AND Kabupaten <> '9999'
            )
        ),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    Tipe_nasabah = 'R',
    IIF(
        ISNULL(Negara) = 0
        AND ISNULL(Provinsi) = 0
        AND ISNULL(Kabupaten) = 0
        AND (
            -- Luar Indonesia (
                UPPER(Negara) <> 'ID'
                AND Provinsi = '9999'
                AND Kabupaten = '9999'
            )
            OR -- Indonesia (
                UPPER(Negara) = 'ID'
                AND Provinsi <> '9999'
                AND Kabupaten <> '9999'
            )
        ),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Negara) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ( -- Luar Indonesia ( UPPER(Negara )<> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR -- Indonesia ( UPPER(Negara ) = 'ID' AND Provinsi <> '9999' AND Kabupaten <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ) |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Negara) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ( -- Luar Indonesia ( UPPER(Negara ) <> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR -- Indonesia ( UPPER(Negara ) = 'ID' AND Provinsi <> '9999' AND Kabupaten <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_indv_negara | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
