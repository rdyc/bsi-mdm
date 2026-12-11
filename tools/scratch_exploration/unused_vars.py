import json, collections, re, os
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tmp', 'model.json'), encoding='utf-8'))
def used_set(w):
    txt = ' '.join([(t['command'] or '') for t in w['tasks']] + [(f['cond'] or '') for f in w['flows']] + [a['expr'] for t in w['tasks'] for a in t['assign']])
    s = set(re.findall(r'\$\{var:(\w+)\}', txt)) | set(re.findall(r'\$var:(\w+)', txt)) | set(re.findall(r'\b(v_\w+)\b', txt))
    s |= {re.sub(r'^\$\{var:|\}$', '', b['value']) for t in w['tasks'] for b in t['bindings'] if b['value'] and b['value'].startswith('${var:')}
    s |= {o['to'] for t in w['tasks'] for o in t['outBindings'] if o['to']}
    s |= {a.get('var') for t in w['tasks'] for a in t['assign'] if a.get('var')}
    return s
n = tot = 0; ex = []
for w in M['workflows']:
    u = used_set(w)
    un = [v['name'] for v in w['vars'] if v['name'] not in u]
    if un: n += 1; tot += len(un); ex.append((w['name'], len(un), len(w['vars']), un[:3]))
print('unused variables:', tot, 'in', n, 'of', len(M['workflows']), 'workflows'); [print(e) for e in sorted(ex, key=lambda x: -x[1])[:6]]
a = [t['assign'][0] for w in M['workflows'] for t in w['tasks'] if t['assign']][:2]; print('assign sample', a)
