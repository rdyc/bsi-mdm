# md method page
p = 'gen_docs.py'
s = open(p, encoding='utf-8').read()
old = r"""  '## Regenerating\n\nScripts are in `../tools`"""
new = r"""  '## What was and was not read from the XML\n\n'
  'The export has 248 distinct element types. The file was parsed completely by script, but it was **not read line by line**, and the parser only extracts the object types listed in step 2.\n\n'
  '* **Extracted and analysed:** mappings and mapplets (transformations, ports, links, expressions, SQL), workflows (tasks, variables, flows, command lines), applications, profiles (including the 1,734 rule bindings), table and reference-table definitions (including column annotations), connections, the REST endpoint and the flat file.\n'
  '* **Checked in a second pass and found to need no action:** the 378 session settings on workflow mapping tasks (all 378 are identical: date format, tracing level, log save type, sort order, optimisation level); pushdown and streaming settings on mappings (same value on all 230 that have them); profile tuning values and sampling (the same in all 17 profiles, no sampling); the update-strategy expressions (40, all `IIF(ISNULL(key), DD_INSERT, DD_UPDATE)`); and the 94 workflow tasks whose session log name differs from the task name (they are clones of one reused mapping, `m_get_wf_status`, with a numeric suffix).\n'
  '* **Port and field definitions** (about 40,000 elements such as `ExpressionField` or `JoinerField`) are not read as separate objects. Ports are read through their owning transformation.\n'
  '* **Not examined:** the REST schema (`XSDContent`), the flat-file record layout beyond the column list, and the internal type-library definitions. None of them carries mapping logic.\n'
  '* This means "no finding" for an area is **not** proof that the area was checked and found correct. It means no rule flagged it. The rules are listed in `tools/findings.py`.\n\n'
  '## Regenerating\n\nScripts are in `../tools`"""
assert s.count(old) == 1
s = s.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(s)

# pdf limits
p = 'report_pdf.py'
s = open(p, encoding='utf-8').read()
old = r"""         '<li>The reproducible scripts are in <code>bsi-mdm/tools</code>.</li></ul>')"""
new = r"""         '<li>Coverage: the export has 248 element types. The whole file was parsed by script but not read line by line. Mappings, mapplets, workflows, profiles (with their rule bindings), tables, reference tables and connections were analysed. '
         'Session settings, pushdown and streaming settings, profile tuning and update-strategy expressions were checked and are uniform, so they produce no finding. The REST schema and type-library definitions were not examined. A missing finding for an area does not prove the area is correct.</li>'
         '<li>The reproducible scripts are in <code>bsi-mdm/tools</code>.</li></ul>')"""
assert s.count(old) == 1
s = s.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(s)
print('ok')
