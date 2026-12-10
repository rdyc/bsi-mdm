# 10 Method and limitations

> How these documents were produced and what they cannot tell you.

| Field | Value |
|---|---|
| Document | MDM_BSI-DOC-10 |
| Version | 1.0 |
| Status | Generated |
| Generated | 2026-12-10 |
| Source | MDM_BSI.xml |
| Audience | MDM / ETL / data-quality developers and team leads |
| Classification | Internal use |

## How the documentation was produced

1. The IMX file was parsed as a stream (Python `xml.etree.iterparse`); no Informatica software was needed.
2. Object inventory (connections, tables, reference tables, mappings, mapplets, workflows, applications, profiles) was read from the XML.
3. **Column lineage**: for every target column the port graph (ports linked by `fromPort`/`toPorts`) was walked back to the source columns, through mapplets, joiners, unions, routers, lookups and strategy-based transformations. Expression references are resolved by name within the transformation.
4. A rules engine checked the model; **each rule was first validated by hand against the raw XML** and several initial hypotheses were dropped as false positives (e.g. joiner port renames `OUT_x -> x`, source-SQL differences that are normal for SQL overrides).

## Limits you should know

* **Static analysis only.** No database, no domain, no run history. Data-dependent findings are marked *Needs verification*.
* **Lookups to reference tables**: lineage reports the lookup column as source (`LKP:<table>.<col>`); the lookup condition is shown in the logic text.
* **Expression lineage is name-based** - a column named in an expression counts as an input. Complex multi-step logic is listed as text, not as a verified functional equivalent.
* **Joiner join type** (Normal / Outer) is not exported in this format; assume Normal and verify in Developer.
* **Secrets are masked**; connection credentials, host names and domain settings are not in the export.
* Lineage inside the large profiling mappings (`m_prf_*`, 100 rule mapplets each) shows the *rule inputs* as sources - this is correct for a rule, not a copy.
* `.dic` ambiguity checks look at identical variants under different standard values only; they do not judge linguistic quality.

## What was and was not read from the XML

The export has 248 distinct element types. The file was parsed completely by script, but it was **not read line by line**, and the parser only extracts the object types listed in step 2.

* **Extracted and analysed:** mappings and mapplets (transformations, ports, links, expressions, SQL), workflows (tasks, variables, flows, command lines), applications, profiles (including the 1,734 rule bindings), table and reference-table definitions (including column annotations), connections, the REST endpoint and the flat file.
* **Checked in a second pass and found to need no action:** the 378 session settings on workflow mapping tasks (all 378 are identical: date format, tracing level, log save type, sort order, optimisation level); streaming settings on mappings (the same on all 230 that have them; the pushdown setting is not uniform and is reported as a finding); profile tuning values and sampling (the same in all 17 profiles, no sampling); the update-strategy expressions (40, all `IIF(ISNULL(key), DD_INSERT, DD_UPDATE)`); and the 94 workflow tasks whose session log name differs from the task name (they are clones of one reused mapping, `m_get_wf_status`, with a numeric suffix).
* **Port and field definitions** (about 40,000 elements such as `ExpressionField` or `JoinerField`) are not read as separate objects. Ports are read through their owning transformation.
* **Not examined:** the REST schema (`XSDContent`), the flat-file record layout beyond the column list, and the internal type-library definitions. None of them carries mapping logic.
* This means "no finding" for an area is **not** proof that the area was checked and found correct. It means no rule flagged it. The rules are listed in `tools/findings.py`.

## Regenerating

Scripts are in `../tools` (`imx.py`, `extract.py`, `findings.py`, `gen_docs.py`). Re-run them on a new export to refresh every document and the workbook.

---
_MDM_BSI-DOC-10 | v1.0 | Internal use | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. Edit the scripts in `tools/`, not this file._
