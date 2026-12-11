import json, sys, re, collections
m = json.load(open(sys.argv[1], encoding='utf-8')); id2n = m['mapIds']
W = {w['name']: w for w in m['workflows']}
def children(n):
    return [re.search(r'-wf\s+(\S+)', t['command']).group(1) for t in W[n]['tasks'] if t.get('command') and 'startWorkflow' in t['command'] and re.search(r'-wf\s+(\S+)', t['command'])]
def stage_peak(n):
    w = W[n]; T = {t['name']: t for t in w['tasks']}; out = collections.defaultdict(list)
    for f in w['flows']: out[f['from']].append(f['to'])
    best = 0
    for g, tos in out.items():
        if T[g]['type'] == 'ParallelAndGatewayTask':
            best = max(best, sum(1 for x in tos if T[x]['type'] in ('MappingTask', 'CommandTask')))
    return best
print('wf_main children and the peak number of tasks each starts at once:')
seen = set()
for c in children('wf_main'):
    if c in seen or c not in W: continue
    seen.add(c); w = W[c]; nm = sum(1 for t in w['tasks'] if t['type'] == 'MappingTask')
    print('  %-30s mappings %3d   peak parallel %2d' % (c, nm, stage_peak(c)))
