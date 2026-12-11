# Mapplet `r_indv_desa_kelurahan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_desa_kelurahan |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | MDM_DQ_Reusable_Rules |
| Used by | **nobody** |
| Inputs | Desa_Kelurahan, Tipe_Nasabah |
| Outputs | Output, Output_Lama |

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
| Expression | Output | see **E1** below |
| Expression | Output_Lama | see **E2** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_nasabah = 'R',
    IIF(
        ISNULL(Desa_Kelurahan) = 1
        OR LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) < 2
        OR UPPER(LTRIM(RTRIM(Desa_Kelurahan))) = 'KELURAHAN'
        OR REG_MATCH(UPPER(Desa_Kelurahan), '^[A-Za-z ]+$') = 0,
        'FALSE',
        'TRUE'
    ),
    'OTHERS'
)
```

**E2**

```sql
IIF(
    Tipe_nasabah = 'R',
    IIF(
        ISNULL(Desa_Kelurahan) = 0
        AND LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) > 2,
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Desa_Kelurahan) = 1 OR LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) < 2 OR UPPER(LTRIM(RTRIM(Desa_Kelurahan))) = 'KELURAHAN' OR REG_MATCH(UPPER(Desa_Kelurahan),'^[A-Za-z ]+$') = 0 , 'FALSE', 'TRUE' ), 'OTHERS' ) |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( Tipe_nasabah = 'R', IIF( ISNULL(Desa_Kelurahan) = 0 AND LENGTH(LTRIM(RTRIM(Desa_Kelurahan))) > 2, 'TRUE', 'FALSE' ), 'OTHERS' ) |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-34 | Low | Mapplets that are never instantiated |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_indv_desa_kelurahan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
