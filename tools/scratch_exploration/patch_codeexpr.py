"""One-off: render expressions as code in gen_docs.py. Reads the helper block from helpers_codeexpr.txt (verbatim text)."""
import os
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, '..', 'gen_docs.py')
s = open(p, encoding='utf-8').read()
helpers = open(os.path.join(here, 'helpers_codeexpr.txt'), encoding='utf-8').read()


def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)


sub("for r in rows: out.append('| ' + ' | '.join(esc(c) for c in r) + ' |')",
    "for r in rows: out.append('| ' + ' | '.join(cell(c) for c in r) + ' |')")
sub("def table(headers, rows):", helpers + "def table(headers, rows):")
sub("import carbon\n", "import carbon\nimport exprfmt\n")
sub("""        L.append(table(['Transformation', 'Port', 'Type', 'Expression'], [[a, e['port'], '%s(%s)' % (e['type'], e['precision']), '`%s`' % esc(e['expr'], 300)] for a, e in ex[:200]]))
""", """        blocks = []
        L.append(table(['Transformation', 'Port', 'Type', 'Expression'], [[a, e['port'], '%s(%s)' % (e['type'], e['precision']), code_ref(e['expr'], blocks, 'E')] for a, e in ex[:200]]))
        code_blocks(L, blocks)
""")
sub("""L.append('\\n## Expressions\\n'); L.append(table(['Transformation', 'Port', 'Expression'], [[a, e['port'], '`%s`' % esc(e['expr'], 600)] for a, e in ex]))
""", """L.append('\\n## Expressions\\n'); blocks = []
        L.append(table(['Transformation', 'Port', 'Expression'], [[a, e['port'], code_ref(e['expr'], blocks, 'E')] for a, e in ex]))
        code_blocks(L, blocks)
""")
sub("""    rows = []
    for t in wf['tasks']:
        d = ''""", """    rows = []; blocks = []
    for t in wf['tasks']:
        d = ''""")
sub("d = '; '.join('`%s`' % esc(a['expr'], 300) for a in t['assign'])",
    "d = '; '.join(code_ref(a['expr'], blocks, 'E') for a in t['assign'])")
sub("""    L.append(table(['Task', 'Type', 'Detail'], rows))
""", """    L.append(table(['Task', 'Type', 'Detail'], rows))
    code_blocks(L, blocks)
""")
open(p, 'w', encoding='utf-8').write(s)
print('patched')
