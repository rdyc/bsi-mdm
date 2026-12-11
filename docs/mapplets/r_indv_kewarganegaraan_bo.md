# Mapplet `r_indv_kewarganegaraan_bo`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_indv_kewarganegaraan_bo |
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
| Inputs | Kewarganegaraan_BO, Jenis_Pekerjaan, Jenis_Identitas_BO, Tipe_Nasabah |
| Outputs | Output |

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
| Expression | Expression | 1 output expressions |
| Lookup_C_BO_COUNTRY | Lookup | `C_BO_COUNTRY` @ CMX_ORS; cond `COUNTRY_CODE = Kewarganegaraan_BO`; multi-match=returnAny; persistent cache=true |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | Output | see **E1** below |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF (
    Tipe_Nasabah = 'R',
    IIF(
        (
            UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA'
            OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA'
            OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN'
        ) = 1
        AND ISNULL(Kewarganegaraan_BO) = 0
        AND ISNULL(Jenis_Pekerjaan) = 0
        AND (
            (
                UPPER(LTRIM(RTRIM(Kewarganegaraan_BO))) <> 'ID'
                AND UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) <>'KTP'
            )
            OR (
                UPPER(LTRIM(RTRIM(Kewarganegaraan_BO))) = 'ID'
                AND UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) ='KTP'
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
| Output | (from mapplet input ports) | Expression.Output = IIF (Tipe_Nasabah = 'R', IIF( ( UPPER(Jenis_Pekerjaan) = 'PELAJAR/MAHASISWA' OR UPPER(Jenis_Pekerjaan) = 'IBU RUMAH TANGGA' OR UPPER(Jenis_Pekerjaan) = 'ORANG TANPA PEKERJAAN' ) = 1 AND ISNULL(Kewarganegaraan_BO) = 0 AND ISNULL(Jenis_Pekerjaan) = 0 AND ( ( UPPER(LTRIM(RTRIM(Kewarganegaraan_BO))) <> 'ID' AND UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) <>'KTP') OR ( UPPER(LTRIM(RTRIM... |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_indv_kewarganegaraan_bo | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
