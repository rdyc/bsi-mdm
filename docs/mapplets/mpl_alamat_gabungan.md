# Mapplet `mpl_alamat_gabungan`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_alamat_gabungan |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | **nobody** |
| Inputs | CIF, ALAMAT, PROVINSI, KABUPATEN, KECAMATAN, DESA_KELURAHAN, RT_RW |
| Outputs | CIF, ALAMAT, DESA_KELURAHAN, KECAMATAN, KABUPATEN, PROVINSI, RT_RW |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nExpression2["Expression2<br/>Expression"]
  nExpression3["Expression3<br/>Expression"]
  nExpression4["Expression4<br/>Expression"]
  nLookup_Reference_Kota_Provinsi["Lookup_Reference_Kota_Provinsi<br/>Lookup"]
  nRouter["Router<br/>Router"]
  nRouter1["Router1<br/>Router"]
  nRouter2["Router2<br/>Router"]
  nRouter3["Router3<br/>Router"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  nUnion["Union<br/>Union"]
  nUnion1["Union1<br/>Union"]
  nUnion2["Union2<br/>Union"]
  nUnion3["Union3<br/>Union"]
  ninput["input<br/>MappletInput"]
  nmpl_kabupaten(["mpl_kabupaten<br/>Mapplet"])
  nmpl_kabupaten_not_null(["mpl_kabupaten_not_null<br/>Mapplet"])
  nmpl_kec_not_null(["mpl_kec_not_null<br/>Mapplet"])
  nmpl_kecamatan_isnull(["mpl_kecamatan_isnull<br/>Mapplet"])
  nmpl_kel_not_null(["mpl_kel_not_null<br/>Mapplet"])
  nmpl_kelurahan_isnull(["mpl_kelurahan_isnull<br/>Mapplet"])
  nmpl_prov(["mpl_prov<br/>Mapplet"])
  nmpl_prov_not_null(["mpl_prov_not_null<br/>Mapplet"])
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer
  nExpression --> nmpl_kabupaten_not_null
  nExpression --> nmpl_kec_not_null
  nExpression --> nmpl_kel_not_null
  nExpression --> nmpl_prov_not_null
  nExpression --> noutput
  nExpression1 --> nLookup_Reference_Kota_Provinsi
  nExpression2 --> noutput
  nExpression3 --> nRouter
  nExpression4 --> noutput
  nLookup_Reference_Kota_Provinsi --> nExpression2
  nRouter --> nUnion
  nRouter --> nmpl_prov
  nRouter1 --> nUnion1
  nRouter1 --> nmpl_kabupaten
  nRouter2 --> nUnion2
  nRouter2 --> nmpl_kecamatan_isnull
  nRouter3 --> nUnion3
  nRouter3 --> nmpl_kelurahan_isnull
  nStandardizer --> nExpression4
  nUnion --> nRouter1
  nUnion1 --> nRouter2
  nUnion2 --> nRouter3
  nUnion3 --> nExpression
  ninput --> nExpression3
  ninput --> nRouter
  nmpl_kabupaten --> nUnion1
  nmpl_kabupaten_not_null --> nExpression1
  nmpl_kec_not_null --> nExpression4
  nmpl_kecamatan_isnull --> nUnion2
  nmpl_kel_not_null --> nExpression4
  nmpl_kelurahan_isnull --> nUnion3
  nmpl_prov --> nUnion
  nmpl_prov_not_null --> nExpression1
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| mpl_prov | Mapplet | mapplet `mpl_prov` |
| Router | Router | provinsi_null: `isnull(PROVINSI)=true`; provinsi_not_null: `isnull(PROVINSI)=false`; Default: `` |
| mpl_kabupaten | Mapplet | mapplet `mpl_kabupaten` |
| Union | Union | 2 input groups + output |
| Router1 | Router | kabupaten_null: `isnull(KABUPATEN)=true`; kabupaten_not_null: `isnull(KABUPATEN)=false`; Default: `` |
| Union1 | Union | 2 input groups + output |
| Router2 | Router | kecamatan_null: `isnull(KECAMATAN)=true`; kecamatan_not_null: `isnull(KECAMATAN)=false`; Default: `` |
| mpl_kecamatan_isnull | Mapplet | mapplet `mpl_kecamatan_isnull` |
| Union2 | Union | 2 input groups + output |
| Router3 | Router | kelurahan_null: `isnull(KELURAHAN)=true`; kelurahan_not_null: `isnull(KELURAHAN)=false`; Default: `` |
| mpl_kelurahan_isnull | Mapplet | mapplet `mpl_kelurahan_isnull` |
| Union3 | Union | 2 input groups + output |
| Expression | Expression | 7 output expressions |
| Standardizer | TokenStandardiser | Standardizer: O_ALAMAT -> ALAMAT via Reference_Alamat |
| mpl_prov_not_null | Mapplet | mapplet `mpl_prov_not_null` |
| mpl_kabupaten_not_null | Mapplet | mapplet `mpl_kabupaten_not_null` |
| mpl_kec_not_null | Mapplet | mapplet `mpl_kec_not_null` |
| mpl_kel_not_null | Mapplet | mapplet `mpl_kel_not_null` |
| Lookup_Reference_Kota_Provinsi | Lookup | `Reference_Kota_Provinsi` @ Ref_Connection; cond `city_name = KABUPATEN`; multi-match=returnAny; persistent cache=false |
| Expression1 | Expression | 2 output expressions |
| Expression2 | Expression | 1 output expressions |
| Expression3 | Expression | 2 output expressions |
| Expression4 | Expression | 3 output expressions |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | CIF | `CIF` |
| Expression | O_ALAMAT | see **E1** below |
| Expression | O_DESA_KELURAHAN | `UPPER(DESA_KELURAHAN)` |
| Expression | O_KECAMATAN | `UPPER(KECAMATAN)` |
| Expression | O_KABUPATEN | `UPPER(KABUPATEN)` |
| Expression | O_PROVINSI | `UPPER(PROVINSI)` |
| Expression | O_RT_RW | see **E2** below |
| Expression1 | O_PROVINSI | `O_PROVINSI` |
| Expression1 | KABUPATEN | `KABUPATEN` |
| Expression2 | PROVINSI | see **E3** below |
| Expression3 | NEW_ALAMAT | `REG_REPLACE(ALAMAT, '[\t\r\n!@#$%^&*?<>]', '')` |
| Expression3 | NEW_DESA_KELURAHAN | `REG_REPLACE(DESA_KELURAHAN, '[\t\r\n\!@#$%^&*?<>]', '')` |
| Expression4 | O_ALAMAT | see **E4** below |
| Expression4 | O_KELURAHAN | see **E5** below |
| Expression4 | O_KECAMATAN | `REG_REPLACE(REPLACESTR(1,KECAMATAN, 'KEC.', 'KECAMATAN '), 'KEC,','KECAMATAN ')` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    ISNULL(ALAMAT) OR ISNULL(ALAMAT_1),
    REPLACESTR(1, REG_REPLACE(UPPER(ALAMAT), 'ALAMAT', ''), 'JL.', 'JALAN '),
    REPLACESTR(1, REG_REPLACE(UPPER(ALAMAT), 'ALAMAT_1', ''), 'JL.', 'JALAN ')
)
```

**E2**

```sql
IIF(
    REG_match(UPPER(ALAMAT), '.*RT[^0-9]*([0-9]+).*')=1
    AND REG_match(UPPER(ALAMAT), '.*RW[^0-9]*([0-9]+).*')=1,
    CONCAT(
        CONCAT(REG_EXTRACT(UPPER(ALAMAT), '.*RT[^0-9]*([0-9]+).*'), ' / '),
        REG_EXTRACT(UPPER(ALAMAT), '.*RW[^0-9]*([0-9]+).*')
    ),
    IIF(
        REG_match(UPPER(RT_RW), '.*RT[^0-9]*([0-9]+).*')=1
        AND REG_match(UPPER(RT_RW), '.*RW[^0-9]*([0-9]+).*')=1,
        CONCAT(
            CONCAT(REG_EXTRACT(UPPER(RT_RW), '.*RT[^0-9]*([0-9]+).*'), ' / '),
            REG_EXTRACT(UPPER(RT_RW), '.*RW[^0-9]*([0-9]+).*')
        ),
        IIF(
            REG_match(UPPER(RT_RW), '.*/[^0-9]*([0-9]+).*')=1
            AND REG_match(UPPER(RT_RW), '.*[^0-9]*([0-9]+)[/].*')=1,
            RT_RW,
            REG_REPLACE(UPPER(RT_RW), '[-_.]', '/')
        )
    )
)
```

**E3**

```sql
IIF(
    ISNULL(O_PROVINSI) OR RTRIM(LTRIM(O_PROVINSI)) = '',
    province_name,
    O_PROVINSI
)
```

**E4**

```sql
REPLACESTR(
    1,
    REG_REPLACE(
        REPLACESTR(
            1,
            REPLACESTR(1, ALAMAT, 'JLN.', 'JALAN '),
            'JLN',
            'JALAN '
        ),
        'JLAN',
        'JALAN '
    ),
    'GG.',
    'GANG '
)
```

**E5**

```sql
REG_REPLACE(
    REPLACESTR(1, DESA_KELURAHAN, 'KEL.', 'KELURAHAN '),
    'KEL,',
    'KELURAHAN '
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| CIF | (from mapplet input ports) | ROUTE kabupaten_not_null: isnull(KABUPATEN)=false; ROUTE kecamatan_not_null: isnull(KECAMATAN)=false; ROUTE kelurahan_not_null: isnull(KELURAHAN)=false |
| RT_RW | (from mapplet input ports) | mapplet:mpl_kabupaten; mapplet:mpl_kecamatan_isnull; mapplet:mpl_kelurahan_isnull |
| KABUPATEN | (from mapplet input ports) | ROUTE kecamatan_not_null: isnull(KECAMATAN)=false; ROUTE kelurahan_null: isnull(KELURAHAN)=true; mapplet:mpl_kabupaten_not_null |
| PROVINSI | LKP:Reference_Kota_Provinsi.province_name | mapplet:mpl_kabupaten; ROUTE provinsi_null: isnull(PROVINSI)=true; mapplet:mpl_kabupaten_not_null |
| ALAMAT | (from mapplet input ports) | ROUTE kabupaten_null: isnull(KABUPATEN)=true; ROUTE provinsi_null: isnull(PROVINSI)=true; mapplet:mpl_kelurahan_isnull |
| DESA_KELURAHAN | (from mapplet input ports) | mapplet:mpl_kelurahan_isnull; ROUTE kelurahan_not_null: isnull(KELURAHAN)=false; mapplet:mpl_kel_not_null |
| KECAMATAN | (from mapplet input ports) | ROUTE kabupaten_not_null: isnull(KABUPATEN)=false; ROUTE kelurahan_null: isnull(KELURAHAN)=true; mapplet:mpl_kec_not_null |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |
| F-34 | Low | Mapplets that are never instantiated |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_alamat_gabungan | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
