import os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, '..', 'gen_docs.py'); s = open(p, encoding='utf-8').read()
h = open(os.path.join(here, 'helpers_wfsettings.txt'), encoding='utf-8').read()
anchor = "for wf in m['workflows']:\n    n = wf['name']; L = ['# Workflow `%s`\n' % n]"
assert s.count(anchor) == 1, s.count(anchor)
s = s.replace(anchor, h + anchor)
open(p, 'w', encoding='utf-8').write(s); print('ok')
