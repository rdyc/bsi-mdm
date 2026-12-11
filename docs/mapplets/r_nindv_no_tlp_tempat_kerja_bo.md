# Mapplet `r_nindv_no_tlp_tempat_kerja_bo`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_no_tlp_tempat_kerja_bo |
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
| Inputs | NO_TLP_TEMPAT_KERJA_BO, Tipe_Nasabah |
| Outputs | Output |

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
| Expression | Expression | 1 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    Tipe_Nasabah !='R',
    IIF(
        -- Jika value tidak null,
        maka kondisinya True ISNULL(NO_TLP_TEMPAT_KERJA_BO) = 0
        AND --AND REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '^[0-9])+$') REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '([0-9]){6,}$')
        AND -- Jika value TIDAK berisi angka berulang sebanyak 5 kali,
        maka kondisinya True -- Jika salah satu kondisi diatas tidak semuanya True,
        maka hasilnya "FALSE" NOT REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '.*([0-9])\1{4,}.*'),
        'TRUE',
        'FALSE'
    ),
    'OTHERS'
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah !='R', IIF( -- Jika value tidak null, maka kondisinya True ISNULL(NO_TLP_TEMPAT_KERJA_BO) = 0 AND --AND REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '^[0-9])+$') REG_MATCH(NO_TLP_TEMPAT_KERJA_BO, '([0-9]){6,}$') AND -- Jika value TIDAK berisi angka berulang sebanyak 5 kali, maka kondisinya True -- Jika salah satu kondisi diatas tidak semuanya True, maka hasilnya "FALSE" ... |

---
_MDM_BSI-MPL-r_nindv_no_tlp_tempat_kerja_bo | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
