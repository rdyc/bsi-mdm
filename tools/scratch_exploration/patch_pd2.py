s = open('imx.py', encoding='utf-8').read()
old = "        self.out_links = []   # (from inst id, to inst id)\n        self._build(el)\n"
new = ("        self.out_links = []   # (from inst id, to inst id)\n"
       "        self.pushdown = [U(o.get('pushdownType')) for o in el.iter('OptimizerConfig') if o.get('pushdownType')]\n"
       "        self._build(el)\n")
assert s.count(old) == 1
open('imx.py', 'w', encoding='utf-8').write(s.replace(old, new))
s = open('extract.py', encoding='utf-8').read()
old = "    out = {'id': g.id, 'name': g.name, 'transformations': [],"
new = "    out = {'id': g.id, 'name': g.name, 'pushdown': (g.pushdown[0] if g.pushdown else None), 'transformations': [],"
assert s.count(old) == 1
open('extract.py', 'w', encoding='utf-8').write(s.replace(old, new))
print('ok')
