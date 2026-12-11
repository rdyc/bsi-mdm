import os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, '..', 'gen_docs.py'); s = open(p, encoding='utf-8').read()
helper = open(os.path.join(here, 'helpers_pagename.txt'), encoding='utf-8').read()
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new)
sub("def esc(s, n=None):", helper + "def esc(s, n=None):")
sub("    w('mappings/%s.md' % n, '\n'.join(L) + '\n')", "    w('mappings/%s.md' % page(x), '\n'.join(L) + '\n')")
sub("'[%s](mappings/%s.md)' % (x['name'], x['name'])", "'[%s](mappings/%s.md)' % (x['name'], page(x))")
sub("All 231 mappings -> `mappings/*.md`", "All %d mappings -> `mappings/*.md`")
sub("All 137 mapplets -> `mapplets/*.md`", "All %d mapplets -> `mapplets/*.md`")
sub("36 workflows -> `workflows/*.md`", "%d workflows -> `workflows/*.md`")
open(p, 'w', encoding='utf-8').write(s); print('ok')
