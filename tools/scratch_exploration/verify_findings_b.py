import json, re, collections, os
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
F = {f['id']: f for f in json.load(open(os.path.join(here, '..', 'tmp', 'findings.json'), encoding='utf-8'))['findings']}
MP = {x['name']: x for x in M['mappings']}; W = {w['name']: w for w in M['workflows']}; id2n = M['mapIds']
def show(k, *a): print(k.ljust(7), *a)
ran = {id2n.get(t['mapping_id']) for w in M['workflows'] for t in w['tasks'] if t['type']=='MappingTask'}
# F-19: workflows in no application
inapp = {f['workflow'] for a in M['apps'] for f in a['features']}; wid = {w['id']: w['name'] for w in M['workflows']}
notin = sorted(w['name'] for w in M['workflows'] if w['id'] not in inapp)
show('F-19', 'not in any app:', notin, '| finding:', sorted(F['F-19']['objects']))
child = {m_.group(1) for w in M['workflows'] for t in w['tasks'] for m_ in [re.search(r'-wf\s+(\S+)', t.get('command') or '')] if m_}
show('F-19', 'of those, started by another workflow via infacmd:', [n for n in notin if n in child], '| never started:', [n for n in notin if n not in child])
# F-29/F-30
ldg = [n for n in MP if n.startswith('m_ldg_')]; show('F-29', 'm_ldg_* total', len(ldg), 'not run', len([n for n in ldg if n not in ran]))
unrun = [n for n in MP if n not in ran]; show('F-30', 'mappings no workflow runs', len(unrun), '| in F-29', len([n for n in unrun if n.startswith('m_ldg_')]), '| F-30 objects', len(F['F-30']['objects']))
show('F-30', 'unrun not m_ldg:', len([n for n in unrun if not n.startswith('m_ldg_')]), 'names:', sorted(n for n in unrun if not n.startswith('m_ldg_'))[:40])
dup_names = [n for n, c in collections.Counter(x['name'] for x in M['mappings']).items() if c > 1]; show('F-30', 'duplicate mapping names:', dup_names)
# F-31 mapplets never instantiated
used = {t['mapplet'] for x in M['mappings'] + M['mapplets'] for t in x['transformations'] if t['type']=='MappletTx'}
show('F-31', 'unused mapplets', sorted(p['name'] for p in M['mapplets'] if p['name'] not in used), '| in profiles by id:', )
pb = {r.get('mapplet') or r.get('ruleMapplet') for p in M['profiles'] for r in p['rules']}; show('F-31', 'profile rule keys', list(M['profiles'][0]['rules'][0].keys()))
# F-32 duplicate tables
d = collections.Counter((t['name'], t['conn']) for t in M['tables']); show('F-32', 'names duplicated', sum(1 for v in d.values() if v > 1), 'extra copies', sum(v-1 for v in d.values() if v>1))
# F-36 unused tables
show('F-36', 'tables', len(M['tables']), 'finding title says 221 of 621')
# F-15 PK
upd = []; 
for x in M['mappings']:
    for t in x['transformations']:
        if t['type']=='TargetTx' and (t.get('dsoAttrs') or {}).get('updateStrategy'): upd.append((x['name'], t['name'], t.get('table'), t['dsoAttrs']['updateStrategy']))
show('F-15', collections.Counter(u[3] for u in upd), 'tables with no PK overall:', sum(1 for t in M['tables'] if not t['primaryKey'] and not t['uniqueKeys']), 'of', len(M['tables']), '| text says 488 of 621')
# F-27/F-16/F-17 profiles
for p in M['profiles'][:1]: show('F-27', p['name'], 'rules', len(p['rules']), 'desc', (p['desc'] or '')[:90])
show('F-27', 'profiles with 608 in desc:', sum(1 for p in M['profiles'] if '608' in (p['desc'] or '')), 'bindings set sizes', collections.Counter(len(p['rules']) for p in M['profiles']), 'outputs', collections.Counter(sum(len(r['outputs']) for r in p['rules']) for p in M['profiles']))
show('F-17', 'profiles', len(M['profiles']), 'task names', collections.Counter(t['name'] if isinstance(t, dict) else t for p in M['profiles'] for t in p['tasks']).most_common(4))
# F-24 persistent cache
n = 0
for x in M['mapplets'] + M['mappings']:
    for t in x['transformations']:
        if t['type']=='LookupTx' and (t.get('lookup') or {}).get('persistentCache') in ('true', True): n += 1
show('F-24', 'persistent-cache lookups (mapplets+mappings, with copies):', n, '| finding says 32')
# F-26 empty dic
for r in ('IDQ_Cleansing','Data_Reference'):
    p = os.path.join(here, '..', '..', 'src', r)
    if os.path.isdir(p): show('F-26', r, 'zero-byte:', sorted(f for f in os.listdir(p) if os.path.getsize(os.path.join(p, f)) == 0))
# F-33
cmd = [t for w in M['workflows'] for t in w['tasks'] if t['type']=='CommandTask' and re.search(r'status_wf|wf_log', t.get('command') or '')]
show('F-33', 'command tasks referencing status_wf / wf_log:', len(cmd), 'in', len({w['name'] for w in M['workflows'] for t in w['tasks'] if t in cmd}), 'workflows')
# F-10
nn = 0; tg = set()
for x in M['mappings']:
    for tm in x.get('targetMeta', []):
        if any(c['name']=='ROWID_OBJECT' and not c['nullable'] for c in tm['unmappedDbColumns']): tg.add(tm['table'])
show('F-10', 'distinct targets with unmapped NOT NULL ROWID_OBJECT:', len(tg), '| finding says 94 (rows)')
