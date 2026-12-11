# Mapplet `r_indv_provinsi`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_provinsi |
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
  nLookup_C_BO_PROVINCE["Lookup_C_BO_PROVINCE<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_C_BO_PROVINCE --> nExpression
  ninput --> nLookup_C_BO_PROVINCE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |
| Lookup_C_BO_PROVINCE | Lookup | `C_BO_PROVINCE` @ CMX_ORS; cond `DESCRIPTION = Provinsi`; multi-match=returnAny; persistent cache=true |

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
    Tipe_Nasabah = 'R',
    IIF(
        ISNULL(Provinsi) = 0
        AND ISNULL(Kabupaten) = 0
        AND ISNULL(Negara) = 0
        AND (
            -- Jika Negara bukan ID → harus 9999 (
                UPPER(LTRIM(RTRIM(Negara))) <> 'ID'
                AND Provinsi = '9999'
                AND Kabupaten = '9999'
            )
            OR -- Jika Negara ID → tidak boleh 9999 (
                UPPER(LTRIM(RTRIM(Negara))) = 'ID'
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
    Tipe_Nasabah = 'R',
    IIF(
        ISNULL(Provinsi) = 0
        AND ISNULL(Kabupaten) = 0
        AND ISNULL(Negara) = 0
        AND (
            (
                UPPER(LTRIM(RTRIM(Negara))) <> 'ID'
                AND Provinsi = '9999'
                AND Kabupaten = '9999'
            )
            OR (
                UPPER(LTRIM(RTRIM(Negara))) = 'ID'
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
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ISNULL(Negara) = 0 AND ( -- Jika Negara bukan ID → harus 9999 ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR -- Jika Negara ID → tidak boleh 9999 ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND Provinsi <> '9999' AND Kabupaten <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTH... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( Tipe_Nasabah = 'R', IIF( ISNULL(Provinsi) = 0 AND ISNULL(Kabupaten) = 0 AND ISNULL(Negara) = 0 AND ( ( UPPER(LTRIM(RTRIM(Negara))) <> 'ID' AND Provinsi = '9999' AND Kabupaten = '9999' ) OR ( UPPER(LTRIM(RTRIM(Negara))) = 'ID' AND Provinsi <> '9999' AND Kabupaten <> '9999' ) ), 'TRUE', 'FALSE' ), 'OTHERS' ) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_indv_provinsi | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
