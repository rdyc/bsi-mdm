import json, os, re, collections
R = open('README.md', encoding='utf-8').read()
M = json.load(open('tools/tmp/model.json', encoding='utf-8')); F = json.load(open('tools/tmp/findings.json', encoding='utf-8'))['findings']
def has(s): return s in R
checks = {
 'mappings 285': has('285 mappings'), 'mapplets 154': has('154 mapplets'), 'workflows 49': has('49 workflows'), 'apps 5': has('5 applications'), 'profiles 18': has('18 profiles'),
 'tables 621': has('621 table definitions'), 'reftables 41': has('41 reference tables'), 'connections 15': has('15 connections'), 'cols 15,648': has('15,648'),
 'findings 41': has('41 findings'), 'severity': has('1 Critical, 4 High, 17 Medium, 18 Low, 1 Info'), 'confirmed 24/13': has('25 are *Confirmed') and has('16 are *Needs'),
 'elements 230': has('230 element types'), 'xml size': has('73 MB') and has('468,826 lines'), 'idq 34': has('34 dictionary files'),
}
print({k: v for k, v in checks.items() if not v} or 'all README numbers match')
print('model:', len(M['mappings']), len(M['mapplets']), len(M['workflows']), len(M['apps']), len(M['profiles']), len(M['tables']), len(M['refTables']), len(M['connections']), sum(len(x['targetCols']) for x in M['mappings']), len(F))
paths = re.findall(r'`((?:src|docs|tools)/[^`\s<>*]+)`', R)
miss = [p for p in set(paths) if not os.path.exists(p.rstrip('/')) and '<' not in p and '*' not in p]
print('paths in README that do not exist:', miss)
