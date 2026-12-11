# Mapplet `r_nindv_no_identitas_bo`

> One mapplet: inputs, outputs, transformations and output lineage.

| Field | Value |
|---|---|
| Document | MDM_BSI-MPL-r_nindv_no_identitas_bo |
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
| Inputs | No_identitas_bo, Tipe_Nasabah, Jenis_Identitas_BO |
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
        ISNULL(No_Identitas_bo) = 0
        AND UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'KTP'
        AND REG_MATCH(No_Identitas_bo, '^\d{16}$')
        AND NOT REG_MATCH(No_Identitas_bo, '.*([0-9])\1{8,}.*')
        AND NOT REG_MATCH(No_Identitas_bo, '.*1234567.*|.*2345678.*|.*3456789.*')
        AND IN (
            SUBSTR(No_Identitas_bo, 1, 2),
            '11',
            '12',
            '13',
            '14',
            '15',
            '16',
            '17',
            '18',
            '19',
            '21',
            '31',
            '32',
            '33',
            '34',
            '35',
            '36',
            '51',
            '52',
            '53',
            '61',
            '62',
            '63',
            '64',
            '71',
            '72',
            '73',
            '74',
            '75',
            '76',
            '81',
            '82',
            '91',
            '92',
            '94',
            '65'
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
| Output | (from mapplet input ports) | Expression.Output = IIF(Tipe_Nasabah !='R', IIF( ISNULL(No_Identitas_bo) = 0 AND UPPER(LTRIM(RTRIM(Jenis_Identitas_BO))) = 'KTP' AND REG_MATCH(No_Identitas_bo,'^\d{16}$') AND NOT REG_MATCH(No_Identitas_bo, '.*([0-9])\1{8,}.*')AND NOT REG_MATCH(No_Identitas_bo, '.*1234567.*\|.*2345678.*\|.*3456789.*')AND IN (SUBSTR(No_Identitas_bo, 1, 2) , '11','12','13','14','15','16','17','18','19', '21', '31','3... |

---
_MDM_BSI-MPL-r_nindv_no_identitas_bo | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
