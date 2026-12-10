s = open('gen_docs.py', encoding='utf-8').read()
old = "pushdown and streaming settings on mappings (same value on all 230 that have them); "
new = "streaming settings on mappings (the same on all 230 that have them; the pushdown setting is not uniform and is reported as a finding); "
assert s.count(old) == 1; s = s.replace(old, new); open('gen_docs.py', 'w', encoding='utf-8').write(s)

s = open('report_pdf.py', encoding='utf-8').read()
old = "Session settings, pushdown and streaming settings, profile tuning and update-strategy expressions were checked and are uniform, so they produce no finding."
new = "Session settings, streaming settings, profile tuning and update-strategy expressions were checked and are uniform, so they produce no finding (the pushdown setting is not uniform and is reported)."
assert s.count(old) == 1; s = s.replace(old, new); open('report_pdf.py', 'w', encoding='utf-8').write(s)

s = open('findings.py', encoding='utf-8').read()
anchor = "# ---------------------------------------------------------------- TABLE DEFINITIONS\n"
new = '''# optimizer pushdown setting on mappings (read from Mapping/characteristics/Characteristic/configs/OptimizerConfig)
pd = [x['name'] for x in m['mappings'] if x.get('pushdown')]
if pd:
    add('Low', 'Configuration', 'Pushdown optimisation is set on %d of %d mappings and not on the rest' % (len(pd), len(m['mappings'])), pd,
        'The mapping-level optimiser setting pushdownType = source is stored on these mappings only. It includes m_cust_all, the 20-way union that builds CUSTOMER_ALL. '
        'Whether it takes effect depends on the optimisation level of the workflow task that runs the mapping, which is -1 on all 378 mapping tasks in the export, and on the product version. The export does not show which.',
        ', '.join(pd), 'Confirm whether pushdown is intended for these mappings. If not, clear it; if it is, document why only these four use it.', 'Needs verification')

'''
assert s.count(anchor) == 1; s = s.replace(anchor, new + anchor, 1); open('findings.py', 'w', encoding='utf-8').write(s)

s = open('imx.py', encoding='utf-8').read()
i = s.index('def build')
print(s[i:i+1500])
