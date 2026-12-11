# Mapplet `r_indv_kabupaten`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_kabupaten |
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
  nLookup_C_BO_DISTRICT["Lookup_C_BO_DISTRICT<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_C_BO_DISTRICT --> nExpression
  ninput --> nLookup_C_BO_DISTRICT
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |
| Lookup_C_BO_DISTRICT | Lookup | `C_BO_DISTRICT` @ CMX_ORS; cond `DESCRIPTION = Kabupaten`; multi-match=returnAny; persistent cache=true |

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
        ISNULL(Kabupaten) = 0
        AND ISNULL(Provinsi) = 0
        AND ISNULL(Negara) = 0
        AND (
            -- Luar Indonesia (
                UPPER(Negara) <> 'ID'
                AND Kabupaten = '9999'
                AND Provinsi = '9999'
            )
            OR -- Indonesia (
                UPPER(Negara) = 'ID'
                AND Kabupaten <> '9999'
                AND Provinsi <> '9999'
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
        ISNULL(Kabupaten) = 0
        AND ISNULL(Provinsi) = 0
        AND ISNULL(Negara) = 0
        AND (
            -- Luar Indonesia (
                UPPER(Negara) <> 'ID'
                AND Kabupaten = '9999'
                AND Provinsi = '9999'
            )
            OR -- Indonesia (
                UPPER(Negara) = 'ID'
                AND Kabupaten <> '9999'
                AND Provinsi <> '9999'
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
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( -- Luar Indonesia ( UPPER(Negara) <> 'ID' AND Kabupaten = '9999' AND Provinsi = '9999' ) OR -- Indonesia ( UPPER(Negara) = 'ID' AND Kabupaten <> '9999' AND Provinsi <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ) |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Kabupaten) = 0 AND ISNULL(Provinsi) = 0 AND ISNULL(Negara) = 0 AND ( -- Luar Indonesia ( UPPER(Negara) <> 'ID' AND Kabupaten = '9999' AND Provinsi = '9999' ) OR -- Indonesia ( UPPER(Negara) = 'ID' AND Kabupaten <> '9999' AND Provinsi <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_indv_kabupaten | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
