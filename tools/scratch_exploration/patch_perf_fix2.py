import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'perf_rules.py'); s = open(p, encoding='utf-8').read()
old = "' (it mostly exists to run a stored procedure in the pre/post SQL)' if len(data[n][0]) + len(data[n][1]) <= 3 else ''"
assert s.count(old) == 1
new = "(' (%d of its %d mappings only run a stored procedure from the pre/post SQL of a dummy target)' % (sp_maps(n), n_maps(n)) if sp_maps(n) else '')"
s = s.replace(old, new)
old2 = "    names = [n for n in ('wf_ref_mdm_dq', 'wf_customer', 'wf_core_banking') if n in W]\n"
assert s.count(old2) == 1
helper = '''    def _maps(wf):
        return [M.get(id2n.get(t['mapping_id'])) for t in W[wf]['tasks'] if t['type'] == 'MappingTask' and M.get(id2n.get(t['mapping_id']))]
    def n_maps(wf): return len(_maps(wf))
    def sp_maps(wf):
        n = 0
        for x in _maps(wf):
            if any(tx['type'] == 'TargetTx' and (tx.get('table') or '').upper().startswith('DUMMY_') and re.search(r'(?i)\bCALL\s', (tx.get('dsoAttrs') or {}).get('preSQL') or '') for tx in x['transformations']): n += 1
        return n
'''
s = s.replace(old2, helper + old2)
open(p, 'w', encoding='utf-8').write(s); print('ok')
