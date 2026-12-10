# Mapplet `mpl_negara`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-mpl_negara |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

| Attribute | Value |
|---|---|
| Folder | IDQ_Cleansing |
| Used by | m_cust_all_nvl, m_cust_all_nvl_asscend_lagi, m_cust_all_nvl_fcos_lagi |
| Inputs | NEGARA, NEGARA_1, WARGA_NEGARA, KEWARGANEGARAAN_BO, NEGARA_PENGURUS |
| Outputs | NEGARA, NEGARA_1, WARGA_NEGARA, KEWARGANEGARAAN_BO, NEGARA_PENGURUS |

## Data flow

```mermaid
flowchart LR
  nStandardizer["Standardizer<br/>TokenStandardiser"]
  ninput["input<br/>MappletInput"]
  noutput["output<br/>MappletOutput"]
  nStandardizer --> noutput
  ninput --> nStandardizer
```

## Transformations

| Name | Type | Detail |
|---|---|---|
| Standardizer | TokenStandardiser | Standardizer1: NEGARA -> NEGARA via Reference_Negara_Sementara; Standardizer2: NEGARA_1 -> NEGARA_1 via Reference_Negara_Sementara; Standardizer3: WARGA_NEGARA -> WARGA_NEGARA via Reference_Negara_Sementara; Standardizer4: KEWARGANEGARAAN_BO -> KEWARGANEGARAAN_BO via Reference_Negara_Sementara; Standardizer5: NEGARA_PENGURUS -> NEGARA_PENGURUS via Reference_Negara_Sementara |

## Output lineage

| Output | Source inputs | Logic |
|---|---|---|
| NEGARA | (from mapplet input ports) | Standardizer.NEGARA <- Standardizer1 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q |
| NEGARA_1 | (from mapplet input ports) | Standardizer.NEGARA_1 <- Standardizer2 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q |
| WARGA_NEGARA | (from mapplet input ports) | Standardizer.WARGA_NEGARA <- Standardizer3 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q |
| KEWARGANEGARAAN_BO | (from mapplet input ports) | Standardizer.KEWARGANEGARAAN_BO <- Standardizer4 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q |
| NEGARA_PENGURUS | (from mapplet input ports) | Standardizer.NEGARA_PENGURUS <- Standardizer5 Replace Reference Table Matches with Valid Values,ref:U:-3Cbr-J4EfGg1dkDVAkH7Q |

---
_MDM_BSI-MPL-mpl_negara | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
