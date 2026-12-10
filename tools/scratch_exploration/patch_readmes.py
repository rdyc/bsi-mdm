s = open('../README.md', encoding='utf-8').read()
s = s.replace('(14 pages, 33 findings)', '(15 pages, 36 findings)')
s = s.replace('33 findings: 1 Critical, 6 High, 12 Medium, 13 Low, 1 Info.', '36 findings: 1 Critical, 6 High, 13 Medium, 15 Low, 1 Info.')
old = '- **Environment is unclear.**'
new = ('- **Coverage.** The XML has 248 element types. All of it was parsed by script, but it was not read line by line, and "no finding" does not mean "checked and correct". '
       'docs/10_Method_and_Limitations.md lists what was extracted, what was checked and found uniform, and what was not examined.\n- **Environment is unclear.**')
assert s.count(old) == 1
s = s.replace(old, new)
open('../README.md', 'w', encoding='utf-8').write(s)

s = open('../AGENTS.md', encoding='utf-8').read()
s = s.replace('(231 mappings, 33 findings)', '(231 mappings, 36 findings)')
old = '## Lessons: false positives already ruled out'
new = '''- Profiles keep their rules in `ProfileDefinition/DerivedFieldSet` (name, `ruleMapplet` id, `ruleFieldBindings`, `ruleOutputs`). A binding's name can differ from the mapplet it points to; compare by id, not by name.
- Session settings are on the workflow `anonymousTask/mappingTaskConfig`, not on the mapping. Pushdown (`OptimizerConfig/pushdownType`) is on the mapping's `characteristics/Characteristic/configs`.
- Column annotations (code-value notes such as `F: Female; M: Male`) are in `Table/columns/Column/annotations/Annotation@body`.

## Coverage of the XML

248 element types exist. About 160 are never named in `imx.py` or `extract.py`; most are port/field definitions read through their owning transformation, or uniform session settings. Before claiming an area is fine, check that a rule actually reads it. `tools/scratch_exploration/probe_unread*.py` and `probe_profiles*.py` show how the unread types were checked.

## Lessons: false positives already ruled out'''
assert s.count(old) == 1
s = s.replace(old, new)
open('../AGENTS.md', 'w', encoding='utf-8').write(s)
print('ok')
