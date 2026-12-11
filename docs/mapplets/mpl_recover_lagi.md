# Mapplet `mpl_recover_lagi`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_recover_lagi |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-11 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_cust_all_bkp, m_cust_all_nvl, m_recover_lagi |
| Inputs | ALAMAT, JENIS_KELAMIN_PENGURUS, STATUS_PERKAWINAN, STATUS_PERNIKAHAN_BO, KELOMPOK_NASABAH, KABUPATEN, KOTA_PENGURUS, JENIS_IDENTITAS_PENGURUS, DESA_KELURAHAN, KECAMATAN, BIDANG_USAHA_BD |
| Outputs | ALAMAT, JENIS_KELAMIN_PENGURUS, STATUS_PERNIKAHAN_BO, STATUS_PERKAWINAN, KELOMPOK_NASABAH, KABUPATEN, KOTA_PENGURUS, JENIS_IDENTITAS_PENGURUS, DESA_KELURAHAN, KECAMATAN, BIDANG_USAHA_BD |

## Data flow

```mermaid
flowchart LR
  nExpression["Expression<br/>Expression"]
  nExpression1["Expression1<br/>Expression"]
  nLookup_RFBIDANGUSAHA["Lookup_RFBIDANGUSAHA<br/>Lookup"]
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nExpression --> nExpression1
  nExpression --> nLookup_RFBIDANGUSAHA
  nExpression --> nStandardizer
  nExpression --> noutput
  nExpression1 --> noutput
  nLookup_RFBIDANGUSAHA --> nExpression1
  nStandardizer --> nExpression1
  nStandardizer --> noutput
  ninput --> nExpression
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Expression | Expression | 11 output expressions |
| Standardizer | TokenStandardiser | Standardizer1: STATUS_PERKAWINAN -> STATUS_PERKAWINAN via Reference_Marital_Status; Standardizer2: STATUS_PERNIKAHAN_BO -> STATUS_PERNIKAHAN_BO via Reference_Marital_Status; Standardizer3: KABUPATEN -> KABUPATEN via Reference_Kota_Kabupaten1; Standardizer4: KOTA_PENGURUS -> KOTA_PENGURUS via Reference_Kota_Kabupaten1 |
| Expression1 | Expression | 7 output expressions |
| Lookup_RFBIDANGUSAHA | Lookup | `RFBIDANGUSAHA` @ HASANAH_CARD_FCOS; cond `BU_CODE = BIDANG_USAHA_BD`; multi-match=returnAny; persistent cache=false |

## Expressions

| Transformation | Port | Expression |
|---|---|---|
| Expression | O_ALAMAT | see **E1** below |
| Expression | O_JENIS_KELAMIN | see **E2** below |
| Expression | STATUS_PERKAWINAN | `STATUS_PERKAWINAN` |
| Expression | STATUS_PERNIKAHAN_BO | `STATUS_PERNIKAHAN_BO` |
| Expression | O_KELOMPOK_NASABAH | `REPLACESTR(1,KELOMPOK_NASABAH, ' INDV (INDIVIDUAL)','INDV')` |
| Expression | KABUPATEN | `KABUPATEN` |
| Expression | KOTA_PENGURUS | `KOTA_PENGURUS` |
| Expression | O_JENIS_IDENTITAS_PENGURUS | see **E3** below |
| Expression | O_DESA_KELURAHAN | see **E4** below |
| Expression | O_KECAMATAN | `REG_REPLACE(REPLACESTR(1,KECAMATAN, 'KEC.', 'KECAMATAN '), 'KEC,','KECAMATAN ')` |
| Expression | BIDANG_USAHA_BD | `BIDANG_USAHA_BD` |
| Expression1 | KABUPATEN | `KABUPATEN` |
| Expression1 | KOTA_PENGURUS | `KOTA_PENGURUS` |
| Expression1 | O_KABUPATEN | `LTRIM(RTRIM(REG_REPLACE(KABUPATEN, '[;\|]','')))` |
| Expression1 | O_KOTA_PENGURUS | `LTRIM(RTRIM(REG_REPLACE(KOTA_PENGURUS, '[;\|]','')))` |
| Expression1 | KABUPATEN1 | `KABUPATEN1` |
| Expression1 | KOTA_PENGURUS1 | `KOTA_PENGURUS1` |
| Expression1 | O_BIDANG_USAHA_BD | `UPPER(BIDANG_USAHA_BD)` |

### Long expressions

Expressions over 80 characters are shown here with line breaks added. Only whitespace outside quoted text was changed.

**E1**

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

**E2**

```sql
DECODE(
    JENIS_KELAMIN_PENGURUS,
    '1',
    'MALE',
    '0',
    'NON PERSONAL',
    JENIS_KELAMIN_PENGURUS
)
```

**E3**

```sql
DECODE(
    JENIS_IDENTITAS_PENGURUS,
    '1',
    'KTP',
    '01',
    'KTP',
    '2',
    'PASSPORT',
    '3',
    'NPWP',
    JENIS_IDENTITAS_PENGURUS
)
```

**E4**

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
| KELOMPOK_NASABAH | (from mapplet input ports) | Expression.O_KELOMPOK_NASABAH = REPLACESTR(1,KELOMPOK_NASABAH, ' INDV (INDIVIDUAL)','INDV') |
| ALAMAT | (from mapplet input ports) | Expression.O_ALAMAT = REPLACESTR(1,REG_REPLACE(REPLACESTR(1,REPLACESTR(1,ALAMAT,'JLN.','JALAN '),'JLN','JALAN '),'JLAN','JALAN '),'GG.','GANG ') |
| JENIS_KELAMIN_PENGURUS | (from mapplet input ports) | Expression.O_JENIS_KELAMIN = DECODE(JENIS_KELAMIN_PENGURUS, '1','MALE','0','NON PERSONAL',JENIS_KELAMIN_PENGURUS) |
| STATUS_PERKAWINAN | (from mapplet input ports) | Standardizer.STATUS_PERKAWINAN <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.STATUS_PERKAWINAN = STATUS_PERKAWINAN |
| STATUS_PERNIKAHAN_BO | (from mapplet input ports) | Standardizer.STATUS_PERNIKAHAN_BO <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:nMGEhLVzEfG7z-AauAse1A; Expression.STATUS_PERNIKAHAN_BO = STATUS_PERNIKAHAN_BO |
| KABUPATEN | (from mapplet input ports) | Expression1.KABUPATEN1 = KABUPATEN1; Expression.KABUPATEN = KABUPATEN |
| KOTA_PENGURUS | (from mapplet input ports) | Expression1.KOTA_PENGURUS1 = KOTA_PENGURUS1; Expression.KOTA_PENGURUS = KOTA_PENGURUS |
| JENIS_IDENTITAS_PENGURUS | (from mapplet input ports) | Expression.O_JENIS_IDENTITAS_PENGURUS = DECODE(JENIS_IDENTITAS_PENGURUS, '1','KTP','01','KTP','2','PASSPORT','3','NPWP',JENIS_IDENTITAS_PENGURUS) |
| DESA_KELURAHAN | (from mapplet input ports) | Expression.O_DESA_KELURAHAN = REG_REPLACE(REPLACESTR(1,DESA_KELURAHAN, 'KEL.', 'KELURAHAN '), 'KEL,','KELURAHAN ') |
| KECAMATAN | (from mapplet input ports) | Expression.O_KECAMATAN = REG_REPLACE(REPLACESTR(1,KECAMATAN, 'KEC.', 'KECAMATAN '), 'KEC,','KECAMATAN ') |
| BIDANG_USAHA_BD | (from mapplet input ports) | Expression1.O_BIDANG_USAHA_BD = UPPER(BIDANG_USAHA_BD); Expression.BIDANG_USAHA_BD = BIDANG_USAHA_BD |

---
_MDM_BSI-MPL-mpl_recover_lagi | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
