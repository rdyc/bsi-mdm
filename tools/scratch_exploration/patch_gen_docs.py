p = 'gen_docs.py'
s = open(p, encoding='utf-8').read()

# 1. profile rule-binding section in doc 06
old = r"""        '\n`Output` is the rule result used by the profile."""
new = r"""        '\n## Rule bindings inside the profiles\n',
        'Each profile binds the rule mapplets below to a column of its profiled table (`ProfileDefinition/DerivedFieldSet`). Read from the export; the full per-profile list is in the workbook sheet `Profile_Rules`.\n',
        table(['Profile', 'Rule bindings', 'Rule outputs', 'Binding name differs from mapplet', 'Profile functions (type/policy/enabled: count)', 'Sampling'],
              [[p['name'], len(p['rules']), sum(len(r['outputs']) for r in p['rules']),
                ', '.join('%s -> %s' % (r['name'], id2mp_.get(r['ruleMapplet'])) for r in p['rules'] if id2mp_.get(r['ruleMapplet']) != r['name']) or '-',
                '; '.join('%s: %d' % kv for kv in sorted(p.get('functions', {}).items())), ', '.join(p.get('sampling', []))] for p in m['profiles']]),
        '\n`Output` is the rule result used by the profile."""
assert s.count(old) == 1
s = s.replace(old, new, 1)

old = "doc6 = ['# 06 Profiles and data-quality rules"
new = "id2mp_ = {x['id']: x['name'] for x in m['mapplets']}\ndoc6 = ['# 06 Profiles and data-quality rules"
assert s.count(old) == 1
s = s.replace(old, new, 1)

# 2. workbook sheets
old = "XLSX = OUT + '/09_MDM_BSI_Specification.xlsx'"
new = r"""sheet('Profile_Rules', ['Profile', 'Binding name', 'Rule mapplet', 'Name matches mapplet', 'Input column ids', 'Rule outputs'],
      [[p['name'], r['name'], id2mp_.get(r['ruleMapplet']), 'Y' if id2mp_.get(r['ruleMapplet']) == r['name'] else 'N', ', '.join(x or '' for x in r['inputs']), ', '.join(r['outputs'])] for p in m['profiles'] for r in p['rules']])
sheet('Code_Value_Notes', ['Table', 'Column', 'Note in the export (annotation)'], [[t['name'], n['column'], n['note']] for t in m['tables'] for n in t.get('colNotes', [])])
XLSX = OUT + '/09_MDM_BSI_Specification.xlsx'"""
assert s.count(old) == 1
s = s.replace(old, new, 1)

# 3. sheet index rows
old = "['Reference_Tables', '"
assert s.count(old) >= 1
open(p, 'w', encoding='utf-8').write(s)
print('patched')
