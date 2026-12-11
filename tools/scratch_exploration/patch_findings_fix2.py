import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'findings.py')
s = open(p, encoding='utf-8').read()
a = s.index("# env mismatch")
b = s.index("# ---------------------------------------------------------------- MAPPING: SQL positional")
new = '''# env mismatch: read the environment words from the data, never from the file name
def _env(v):
    u = (v or '').upper()
    for k in ('PROD', 'UAT', 'DEV', 'SIT', 'QA', 'TEST'):
        if re.search(r'(^|[^A-Z])%s($|[^A-Z])' % k, u): return k
    return None
_envs = collections.defaultdict(lambda: collections.defaultdict(set))
for w in m['workflows']:
    for v in w['vars']:
        if v['name'] in ('v_service_name', 'v_domain_name', 'v_mrs_name') and _env(v['initial']):
            _envs[_env(v['initial'])][v['name']].add(w['name'])
_ann = m['meta'].get('projectAnn') or []
_ann_env = {_env(a_) for a_ in _ann if _env(a_)}
conn_name_mismatch = [c for c in m['connections'] if c['id'].split(':')[-1].lower() != (c['name'] or '').lower()]
_wf_env = {}
for e_, d_ in _envs.items():
    for ws_ in d_.values():
        for w_ in ws_: _wf_env.setdefault(w_, set()).add(e_)
_kinds = set(_wf_env.values().__iter__().__next__()) if False else {e_ for s_ in _wf_env.values() for e_ in s_}
if len(_kinds | _ann_env) > 1 or conn_name_mismatch:
    ev = []
    for e_ in sorted(_envs):
        ws_ = sorted({w_ for l_ in _envs[e_].values() for w_ in l_})
        ev.append('%s: %d workflow(s) (%s%s)' % (e_, len(ws_), ', '.join(ws_[:4]), ' ...' if len(ws_) > 4 else ''))
    if _ann: ev.append('project annotation: %s' % ', '.join(_ann))
    for c in conn_name_mismatch: ev.append('connection id "%s" has display name "%s"' % (c['id'], c['name']))
    minor = sorted(e_ for e_ in _envs if e_ != max(_envs, key=lambda k: len({w_ for l_ in _envs[k].values() for w_ in l_})))
    add('Medium', 'Configuration', 'Environment markers are inconsistent (workflows point at more than one environment)',
        sorted({w_ for l_ in _envs.get(minor[0], {}).values() for w_ in l_}) if minor else ['wf_main'],
        'The workflow variables v_service_name / v_domain_name / v_mrs_name name %s. The project annotation says %s. %s'
        'A workflow that points at a different environment than the rest runs against the wrong domain or repository when it is started there.'
        % (' and '.join(sorted(_envs)) or 'no environment', ', '.join(_ann) or 'nothing',
           ('Connection ids and display names also differ: %s. ' % '; '.join('%s / %s' % (c['id'].split(':')[-1], c['name']) for c in conn_name_mismatch)) if conn_name_mismatch else ''),
        '; '.join(ev), 'Move service, domain and repository names into one environment parameter file, and check which workflows are meant for which environment before the next promotion.')

'''
s = s[:a] + new + s[b:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
