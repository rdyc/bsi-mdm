# Mapplet `mpl_alamat_new`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_alamat_new |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_APPEL, m_BSI_SMART, m_BYOND, m_CORE_BANKING, m_EXA, m_HC_ASSCEND, m_HC_FCOS, m_JFAST, m_NOS_CLASSIC_CILEM, m_NOS_CLASSIC_GADAI, m_NOS_CLASSIC_MIGOL, m_NOS_CLASSIC_MIGOL_TOPUP ... |
| Inputs | ALAMAT, DESA_KELURAHAN, KECAMATAN, KABUPATEN, PROVINSI, RT_RW, KODE_POS |
| Outputs | ALAMAT, DESA_KELURAHAN, KECAMATAN, KABUPATEN, PROVINSI, RT_RW, KODE_POS |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression3["Expression3<br/>Expression"]
  nLookup_Reference_Alamat_Indonesia["Lookup_Reference_Alamat_Indonesia<br/>Lookup"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  nStandardizer1["Standardizer1<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nStandardizer1
  nExpression --> noutput
  nExpression3 --> nExpression
  nExpression3 --> nLookup_Reference_Alamat_Indonesia
  nExpression3 --> nStandardizer
  nLookup_Reference_Alamat_Indonesia --> nExpression
  nStandardizer --> nExpression
  nStandardizer1 --> noutput
  ninput --> nExpression3
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression3 | Expression | 7 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: NEW_ALAMAT -> NEW_ALAMAT via Reference_Alamat; Standardizer2: NEW_DESA_KELURAHAN -> NEW_DESA_KELURAHAN via built-in op; Standardizer3: O_KECAMATAN -> O_KECAMATAN via built-in op; Standardizer4: O_KABUPATEN -> O_KABUPATEN via Reference_Kota_Kabupaten1; Standardizer5: O_PROVINSI -> O_PROVINSI via Reference_Provinsi |
| Expression | Expression | 7 output expressions |
| Standardizer1 | TokenStandardiser | Standardizer1: NEW_ALAMAT -> NEW_ALAMAT via built-in op |
| Lookup_Reference_Alamat_Indonesia | Lookup | `Reference_Alamat_Indonesia` @ Ref_Connection; cond `Field1 = O_KODE_POS`; multi-match=returnAny; persistent cache=false |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression3 | NEW_ALAMAT | `RTRIM(LTRIM(UPPER(REG_REPLACE(ALAMAT, '[\r\n\t!@#$%^*?<>"]', ''))))` |
| Expression3 | NEW_DESA_KELURAHAN | `RTRIM(LTRIM(UPPER(REG_REPLACE(DESA_KELURAHAN, '[\t\r\n\!@#$%^&*?"<>]', ''))))` |
| Expression3 | O_KECAMATAN | `RTRIM(LTRIM(UPPER(REG_REPLACE(KECAMATAN, '[\t\r\n\!@#$%^&*?"<>]', ''))))` |
| Expression3 | O_KABUPATEN | `RTRIM(LTRIM(UPPER(REG_REPLACE(KABUPATEN, '[\t\r\n\!@#$%^&*?"<>]', ''))))` |
| Expression3 | O_PROVINSI | `RTRIM(LTRIM(UPPER(REG_REPLACE(PROVINSI, '[\t\r\n\!@#$%^&*?"<>]', ''))))` |
| Expression3 | O_RT_RW | see **E1** below |
| Expression3 | O_KODE_POS | `RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', ''))))` |
| Expression | NEW_ALAMAT | `NEW_ALAMAT` |
| Expression | O_KODE_POS | `O_KODE_POS` |
| Expression | KABUPATEN_NL | see **E2** below |
| Expression | PROVINSI_NL | see **E3** below |
| Expression | DESA_KELURAHAN | see **E4** below |
| Expression | KECAMATAN_NL | `IIF(ISNULL(O_KECAMATAN), KECAMATAN_L, REPLACESTR(1,O_KECAMATAN, 'KOT.','KOTA'))` |
| Expression | RT_RW | `REPLACESTR(1,O_RT_RW,'OO','00')` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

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

**E2**

```sql
IIF(
    ISNULL(O_KABUPATEN),
    KABUPATEN_L,
    RTRIM(LTRIM(REG_REPLACE(O_KABUPATEN, '[;|]', '')))
)
```

**E3**

```sql
IIF(
    ISNULL(O_PROVINSI),
    PROVINSI_L,
    RTRIM(LTRIM(REG_REPLACE(O_PROVINSI, '[;|]', '')))
)
```

**E4**

```sql
IIF(
    REG_MATCH(NEW_DESA_KELURAHAN, '.* DS[.]$'),
    'DESA ' || REG_REPLACE(NEW_DESA_KELURAHAN, ' DS[.]$', ''),
    NEW_DESA_KELURAHAN
)
```


## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| KODE_POS | (from mapplet input ports) | Expression.O_KODE_POS = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))) |
| KABUPATEN | LKP:Reference_Alamat_Indonesia.Field3 | Expression3.O_KABUPATEN = RTRIM(LTRIM(UPPER(REG_REPLACE(KABUPATEN, '[\t\r\n\!@#$%^&*?"<>]', '')))); LOOKUP Lookup_Reference_Alamat_Indonesia [Reference_Alamat_Indonesia] on Field1 = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))) |
| PROVINSI | LKP:Reference_Alamat_Indonesia.Field2 | Expression3.O_PROVINSI = RTRIM(LTRIM(UPPER(REG_REPLACE(PROVINSI, '[\t\r\n\!@#$%^&*?"<>]', '')))); LOOKUP Lookup_Reference_Alamat_Indonesia [Reference_Alamat_Indonesia] on Field1 = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))) |
| DESA_KELURAHAN | (from mapplet input ports) | Expression.DESA_KELURAHAN = IIF(REG_MATCH(NEW_DESA_KELURAHAN, '.* DS[.]$'), 'DESA ' \|\| REG_REPLACE(NEW_DESA_KELURAHAN, ' DS[.]$', ''), NEW_DESA_KELURAHAN); Standardizer.NEW_DESA_KELURAHAN <- Standardizer2 Replace Custom Strings; Expression3.NEW_DESA_KELURAHAN = RTRIM(LTRIM(UPPER(REG_REPLACE(DESA_KELURAHAN, '[\t\r\n\!@#$%^&*?"<>]', '')))) |
| KECAMATAN | LKP:Reference_Alamat_Indonesia.Field4 | Expression3.O_KECAMATAN = RTRIM(LTRIM(UPPER(REG_REPLACE(KECAMATAN, '[\t\r\n\!@#$%^&*?"<>]', '')))); LOOKUP Lookup_Reference_Alamat_Indonesia [Reference_Alamat_Indonesia] on Field1 = O_KODE_POS; Expression3.O_KODE_POS = RTRIM(LTRIM(UPPER(REG_REPLACE(KODE_POS, '[\t\r\n\!@#$%^&*?"<>]', '')))) |
| ALAMAT | (from mapplet input ports) | Expression.NEW_ALAMAT = NEW_ALAMAT; Standardizer.NEW_ALAMAT <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nLGjzbVzEfG7z-AauAse1A; Expression3.NEW_ALAMAT = RTRIM(LTRIM(UPPER(REG_REPLACE(ALAMAT, '[\r\n\t!@#$%^*?<>"]', '')))) |
| RT_RW | (from mapplet input ports) | Expression.RT_RW = REPLACESTR(1,O_RT_RW,'OO','00'); Expression3.O_RT_RW = IIF(REG_match(UPPER(ALAMAT),'.*RT[^0-9]*([0-9]+).*')=1 AND REG_match(UPPER(ALAMAT),'.*RW[^0-9]*([0-9]+).*')=1, CONCAT(CONCAT(REG_EXTRACT(UPPER(ALAMAT),'.*RT[^0-9]*([0-9]+).*'),' / '), REG_EXTRACT(UPPER(ALAMAT),'.*RW[^0-9]*([0-9]+).*')), IIF(REG_match(UPPER(RT_RW),'.*RT[^0-9]*([0-9]+).*')=1 AND REG_match(UPPER(RT_RW),'.*RW[^0... |

## Findings that touch this object

| ID | Severity | Title |
|---|---|---|
| F-09 | Medium | Control character inside expressions (stray character in a cleansing regular expression) |

See [08_Findings_and_Recommendations.md](../08_Findings_and_Recommendations.md).

---
_MDM_BSI-MPL-mpl_alamat_new | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
