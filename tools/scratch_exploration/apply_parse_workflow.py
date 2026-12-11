import os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, '..', 'imx.py'); s = open(p, encoding='utf-8').read()
new = open(os.path.join(here, 'new_parse_workflow.txt'), encoding='utf-8').read()
a = s.index('def parse_workflow(el):'); b = s.index('def parse_profile(el):')
s = s[:a] + new + s[b:]
open(p, 'w', encoding='utf-8').write(s); print('replaced', b - a, 'chars with', len(new))
