import json, sys, re, collections
m = json.load(open(sys.argv[1], encoding='utf-8'))
W = {w['name']: w for w in m['workflows']}; w = W['wf_main']; T = {t['name']: t for t in w['tasks']}
out = collections.defaultdict(list)
for f in w['flows']: out[f['from']].append(f['to'])
# For each startWorkflow task, collect every other startWorkflow task that is reachable from it (successors).
sw = {n: re.search(r'-wf\s+(\S+)', t['command']).group(1) for n, t in T.items() if t.get('command') and 'startWorkflow' in t['command']}
def reach(n):
    seen = set(); st = [n]
    while st:
        x = st.pop()
        for y in out[x]:
            if y not in seen: seen.add(y); st.append(y)
    return seen
R = {n: reach(n) & set(sw) for n in sw}
# two stages may overlap only if neither can reach the other
names = [n for n in sw if not sw[n].startswith('wf_source_')]
pairs = [(sw[a], sw[b]) for i, a in enumerate(names) for b in names[i+1:] if b not in R[a] and a not in R[b]]
print('non-source child workflows:', len(names))
print('pairs that are allowed to overlap in wf_main:', pairs if pairs else 'none: every stage waits for the one before')
srcs = [n for n in sw if sw[n].startswith('wf_source_')]
print('source workflows allowed to overlap with each other:', sum(1 for i, a in enumerate(srcs) for b in srcs[i+1:] if b not in R[a] and a not in R[b]), 'pairs of', len(srcs) * (len(srcs) - 1) // 2)
