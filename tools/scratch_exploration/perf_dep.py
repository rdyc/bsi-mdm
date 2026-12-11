import json, sys, re
m = json.load(open(sys.argv[1], encoding='utf-8')); M = {x['name']: x for x in m['mappings']}
def io(n):
    x = M[n]; s = set(); t = set()
    for tx in x['transformations']:
        d = tx.get('dsoAttrs') or {}
        if tx['type'] == 'SourceTx': s.add((tx.get('table') or tx['name']))
        if tx['type'] == 'TargetTx': t.add((tx.get('table') or tx['name']))
    return s, t
chain = ['m_int_loan', 'm_repl_hist_loan', 'm_int_deposito', 'm_repl_hist_deposito', 'm_int_tabungan', 'm_repl_hist_tabungan']
for n in chain:
    if n in M:
        s, t = io(n); print('%-24s reads %-46s writes %s' % (n, sorted(s)[:3], sorted(t)[:3]))
print()
# are the three branches (loan / deposito / tabungan) independent of each other?
def tables(names):
    r = set(); w = set()
    for n in names:
        if n in M: s, t = io(n); r |= s; w |= t
    return r, w
L = tables(['m_int_loan', 'm_repl_hist_loan']); D = tables(['m_int_deposito', 'm_repl_hist_deposito']); Tb = tables(['m_int_tabungan', 'm_repl_hist_tabungan'])
print('shared tables loan/deposito  :', (L[1] & D[0]) | (D[1] & L[0]) | (L[1] & D[1]) | (L[0] & D[1]))
print('shared tables loan/tabungan  :', (L[1] & Tb[0]) | (Tb[1] & L[0]) | (L[1] & Tb[1]))
print('shared tables deposito/tabungan:', (D[1] & Tb[0]) | (Tb[1] & D[0]) | (D[1] & Tb[1]))
