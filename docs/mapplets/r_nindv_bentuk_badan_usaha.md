# Mapplet `r_nindv_bentuk_badan_usaha`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_bentuk_badan_usaha |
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
| Inputs | Bentuk_Badan_Usaha, Nama_Perusahaan_1, Tipe_Nasabah |
| Outputs | Output, Output_Lama |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nLookup_C_BO_BUSINESS_TYPE["Lookup_C_BO_BUSINESS_TYPE<br/>Lookup"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nLookup_C_BO_BUSINESS_TYPE --> nExpression
  ninput --> nLookup_C_BO_BUSINESS_TYPE
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 2 output expressions |
| Lookup_C_BO_BUSINESS_TYPE | Lookup | `C_BO_BUSINESS_TYPE` @ CMX_ORS; cond `BUSS_TYPE_DESC = Bentuk_Badan_Usaha`; multi-match=returnAny; persistent cache=true |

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
    Tipe_Nasabah != 'R',
    IIF(
        ISNULL(Bentuk_Badan_Usaha) = 0
        AND (
            (
                Bentuk_Badan_Usaha = '202'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')
            )
            OR (
                Bentuk_Badan_Usaha = '218'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PT.*')
            )
            OR (
                Bentuk_Badan_Usaha = '208'
                AND REG_MATCH(
                    UPPER(Nama_Perusahaan_1),
                    '.*(KOPERASI|KOPKAR|BMT|KSP|KJKS|KOP|KOPRASI|KOPEGTEL|KPN).*'
                )
            )
            OR (
                Bentuk_Badan_Usaha = '214'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PERSERO.*')
            )
            OR (
                Bentuk_Badan_Usaha = '223'
                AND REG_MATCH(
                    UPPER(Nama_Perusahaan_1),
                    '.*(YAYASAN|UNIVERSITAS|SEKOLAH|RUMAH SAKIT|RS|PONTREN|PONPES|SDIT|SMK|MUHAMMADIYAH).*'
                )
            )
            OR (
                Bentuk_Badan_Usaha = '221'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*USAHA DAGANG.*')
            )
            OR (
                Bentuk_Badan_Usaha = '213'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*BUMD.*')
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
    Tipe_Nasabah != 'R',
    IIF(
        ISNULL(Bentuk_Badan_Usaha) = 0
        AND (
            (
                Bentuk_Badan_Usaha = '202'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')
            )
            OR (
                Bentuk_Badan_Usaha = '218'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PT.*')
            )
            OR (
                Bentuk_Badan_Usaha = '208'
                AND REG_MATCH(
                    UPPER(Nama_Perusahaan_1),
                    '.*(KOPERASI|KOPKAR|BMT|KSP|KJKS|KOP|KOPRASI|KOPEGTEL|KPN).*'
                )
            )
            OR (
                Bentuk_Badan_Usaha = '214'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PERSERO.*')
            )
            OR (
                Bentuk_Badan_Usaha = '223'
                AND REG_MATCH(
                    UPPER(Nama_Perusahaan_1),
                    '.*(YAYASAN|UNIVERSITAS|SEKOLAH|RUMAH SAKIT|RS|PONTREN|PONPES|SDIT|SMK|MUHAMMADIYAH).*'
                )
            )
            OR (
                Bentuk_Badan_Usaha = '221'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*USAHA DAGANG.*')
            )
            OR (
                Bentuk_Badan_Usaha = '213'
                AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*BUMD.*')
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
| Output | (from mapplet input ports) | Expression.Output = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Bentuk_Badan_Usaha) = 0 AND ( (Bentuk_Badan_Usaha = '202' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')) OR (Bentuk_Badan_Usaha = '218' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PT.*')) OR (Bentuk_Badan_Usaha = '208' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*(KOPERASI\|KOPKAR\|BMT\|KSP\|KJKS\|KOP\|KOPRASI\|KOPEGTEL\|KPN).*')) OR (Bent... |
| Output_Lama | (from mapplet input ports) | Expression.Output_Lama = IIF( Tipe_Nasabah != 'R', IIF( ISNULL(Bentuk_Badan_Usaha) = 0 AND ( (Bentuk_Badan_Usaha = '202' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*CV.*')) OR (Bentuk_Badan_Usaha = '218' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*PT.*')) OR (Bentuk_Badan_Usaha = '208' AND REG_MATCH(UPPER(Nama_Perusahaan_1), '.*(KOPERASI\|KOPKAR\|BMT\|KSP\|KJKS\|KOP\|KOPRASI\|KOPEGTEL\|KPN).*')) OR ... |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-26 | Low | Persistent lookup cache on CMX_ORS reference tables |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-r_nindv_bentuk_badan_usaha | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
