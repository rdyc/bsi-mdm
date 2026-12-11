# Mapplet `mpl_prov`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_prov |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | mpl_alamat_gabungan |
| Inputs | ALAMAT, PROVINSI, O_ALAMAT, KABUPATEN |
| Outputs | OUT_PROVINSI, ALAMAT, O_ALAMAT |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nLabeler["Labeler<br/>Labeler"]
  nLookup_Reference_Kota_Provinsi["Lookup_Reference_Kota_Provinsi<br/>Lookup"]
  nParser1["Parser1<br/>Parser"]
  nStandardizer3["Standardizer3<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> noutput
  nExpression1 --> nExpression
  nExpression1 --> nLookup_Reference_Kota_Provinsi
  nExpression1 --> noutput
  nLabeler --> nParser1
  nLookup_Reference_Kota_Provinsi --> nStandardizer3
  nParser1 --> nExpression
  nStandardizer3 --> nLabeler
  ninput --> nExpression1
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression1 | Expression | 2 output expressions |
| Standardizer3 | TokenStandardiser | PROVINSI: OUT_PROVINSI -> OUT_PROVINSI via Reference_Provinsi |
| Parser1 | Parser | Parser (pattern) |
| Labeler | Labeler | Labeler (token) |
| Expression | Expression | 2 output expressions |
| Lookup_Reference_Kota_Provinsi | Lookup | `Reference_Kota_Provinsi` @ Ref_Connection; cond `city_name = KABUPATEN`; multi-match=returnAny; persistent cache=false |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression1 | OUT_PROVINSI | see **E1** below |
| Expression1 | KABUPATEN | `KABUPATEN` |
| Expression | OUT_PROVINSI | `REG_REPLACE(UPPER(PROVINSI),'[\|;!@#$%&*()?/]','')` |
| Expression | ALAMAT | `LTRIM(REPLACESTR(1,Overflow, ';', ''))` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

```sql
IIF(
    ISNULL(PROVINSI) OR LTRIM(PROVINSI) = '',
    REG_REPLACE(UPPER(ALAMAT), 'PROV.', 'PROVINSI'),
    UPPER(PROVINSI)
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| OUT_PROVINSI | (from mapplet input ports) | Expression.OUT_PROVINSI = REG_REPLACE(UPPER(PROVINSI),'[\|;!@#$%&*()?/]','') |
| ALAMAT | (from mapplet input ports) | Expression.ALAMAT = LTRIM(REPLACESTR(1,Overflow, ';', '')) |
| O_ALAMAT | (from mapplet input ports) |  |

---
_MDM_BSI-MPL-mpl_prov | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
