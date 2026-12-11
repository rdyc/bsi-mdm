import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'report_pdf.py')
s = open(p, encoding='utf-8').read()
a = s.index("    ('Environment', 'Unclear.")
b = s.index("    ('Who exported it / from which host'")
new = """    ('Environment', ENV_TEXT),
"""
s = s[:a] + new + s[b:]
# build ENV_TEXT after env_vars
anchor = "saved = sorted({x for p in m['profiles']"
helper = '''_envw = {}
for _w in m['workflows']:
    for _v in _w['vars']:
        if _v['name'] in ('v_service_name', 'v_domain_name', 'v_mrs_name') and _v['initial']:
            _envw.setdefault(_v['initial'], set()).add(_w['name'])
_ann = m['meta'].get('projectAnn') or []
ENV_TEXT = ('Workflow variables name %s. The project annotation says %s. See finding %s.'
            % ('; '.join('<code>%s</code> in %d workflow(s)' % (E(k), len(v)) for k, v in sorted(_envw.items(), key=lambda kv: -len(kv[1]))[:6]) or 'no environment',
               E(', '.join(_ann)) or 'nothing', fid('Environment markers') or 'n/a in this export'))
'''
assert s.count(anchor) == 1
s = s.replace(anchor, helper + anchor)
open(p, 'w', encoding='utf-8').write(s); print('ok')
