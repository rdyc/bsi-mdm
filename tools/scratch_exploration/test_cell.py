import re, ast, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_docs.py'), encoding='utf-8').read()
i = src.index('def cell(c):'); j = src.index('INLINE_MAX')
ns = {'re': re}; exec(src[i:j], ns)
print(ns['cell']('`a || b`'), '#', ns['cell']('x \| y'), '#', ns['cell']('a\nb'))
