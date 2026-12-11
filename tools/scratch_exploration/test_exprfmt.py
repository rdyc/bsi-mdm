import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import exprfmt
m = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tmp', 'model.json'), encoding='utf-8'))
ex = []
def walk(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('expr', 'expression') and isinstance(v, str): ex.append(v)
            else: walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(m)
bad = 0; multi = 0
for e in ex:
    f = exprfmt.format_expr(e)
    if not exprfmt.same_tokens(e, f): bad += 1
    if '\n' in f: multi += 1
print(len(ex), 'expressions; token mismatch', bad, '; multi-line', multi)
longest = sorted(set(ex), key=len)[-1]
print(exprfmt.format_expr(longest))
