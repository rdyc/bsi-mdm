# Mapplet `r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Reusable_Rules |
| Used by | mpl_rules |
| Inputs | Hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah, Tipe_Nasabah |
| Outputs | Output |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_C_BO_CONTACT_RELATION["Lookup_C_BO_CONTACT_RELATION<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_C_BO_CONTACT_RELATION --> nExpression
  ninput --> nLookup_C_BO_CONTACT_RELATION
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 1 output expressions |
| Lookup_C_BO_CONTACT_RELATION | Lookup | `C_BO_CONTACT_RELATION` @ CMX_ORS; cond `DESCRIPTION = Hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah`; multi-match=returnAny; persistent cache=true |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_Nasabah != 'R',
    IIF(
        ISNULL(Hubungan_Dengan_Nasabah_Hubungan_Dengan_Siswa_Nasabah) = 0,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Hubungan_Dengan_Nasabah_Hubungan_Dengan_Siswa_Nasabah) = 0, 'TRUE', 'FALSE' ), 'OTHERS' ) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_nindv_hubungan_dengan_nasabah_hubungan_dengan_siswa_nasabah | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
