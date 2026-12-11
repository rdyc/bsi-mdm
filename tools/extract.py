"""Build full model.json: inventory + column-level lineage for every mapping/mapplet."""
import sys, json, re, collections, os
import xml.etree.ElementTree as ET
import imx

SRC = sys.argv[1]
OUT = sys.argv[2]

m, mg = imx.build(SRC, progress=lambda *a: None)
tables = {t['id']: t for t in m['tables']}
ref_by_dso = {r['dsoId']: r for r in m['refTables']}
ref_feat = {}
for r in m['refTables']:
    ref_feat.update(r['featinfo'])
name_of_map = m['_mapping_ids']
flat_by_dso = {}
for f in m['flat']:
    for i_ in f.get('all_ids', []):
        flat_by_dso[i_] = f['name']
imx.Tracer._all = mg
tracer = imx.Tracer(mg, {**tables, **{k: {'name': v['name']} for k, v in ref_by_dso.items()}}, None)
ref_name_by_id = {r['id']: r['name'] for r in m['refTables']}


def decorate(g):
    for fid, fi in ref_feat.items():
        g.fields.setdefault(fid, {'id': fid, 'tx': None, 'name': fi['name'], 'kind': 'feature', 'type': fi['type'],
                                  'precision': fi['precision'], 'scale': fi['scale'], 'expression': None,
                                  'input': False, 'output': True})


for g in mg.values():
    decorate(g)


def inst_of_tx(g, tid):
    return [iid for iid, i in g.inst.items() if i['tx'] == tid]


def short(s, n=400):
    if s is None:
        return None
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n] + '...'


def tx_summary(g, tx):
    ty = tx['type']
    a = tx['attrs']
    d = {'name': tx['name'], 'type': ty, 'id': tx['id']}
    flds = [f for f in g.fields.values() if f['tx'] == tx['id']]
    if ty in ('SourceTx', 'TargetTx'):
        dso = tx.get('dso') or {'name': flat_by_dso.get(tx.get('dso_ref'), 'flat:' + str(tx.get('dso_ref'))),
                                'conn': 'FLAT_FILE', 'connId': None, 'attrs': {}, 'tableDef': None, 'cols': []}
        d['table'] = dso['name']
        d['conn'] = dso['conn']
        d['connId'] = dso['connId']
        d['dsoAttrs'] = {k: re.sub(r'[ 	]+', ' ', v) if v else v for k, v in dso['attrs'].items()}
        d['tableDef'] = dso['tableDef']
        d['nfields'] = len(dso['cols'])
        d['ports'] = [g.fields.get(c, {}).get('name') for c in dso['cols']]
        tdef_ = tables.get(dso.get('tableDef'))
        feats_ = [g.fields.get(c, {}) for c in dso['cols']]
        d['tableFound'] = bool(tdef_)
        drift = []
        if tdef_:
            tc = {c['name']: c for c in tdef_['columns']}
            fn = {f.get('name'): f for f in feats_}
            for n_, f_ in fn.items():
                c_ = tc.get(n_)
                if c_ is None:
                    drift.append(['not_in_table', n_, None, None]); continue
                try:
                    fp, cp = int(f_.get('precision') or 0), int(c_['precision'] or 0)
                except Exception:
                    fp = cp = 0
                if fp and cp and fp != cp and not (f_.get('type') == 'date/time'):
                    drift.append(['precision', n_, '%s' % f_.get('precision'), '%s' % c_['precision']])
            for n_ in tc:
                if n_ not in fn:
                    drift.append(['not_in_mapping', n_, None, None])
        d['drift'] = drift
    elif ty == 'ExpressionTx':
        d['exprs'] = [{'port': f['name'], 'expr': short(f['expression'], 20000), 'type': f['type'], 'precision': f['precision']}
                      for f in flds if f.get('expression')]
        d['nports'] = len(flds)
    elif ty == 'FilterTx':
        d['filter'] = a.get('filterCondition')
    elif ty == 'JoinerTx':
        d['join'] = a.get('joinCondition')
        d['joinNote'] = 'detail/master by interface; joinType not exported (default Normal)'
    elif ty == 'RouterTx':
        d['routes'] = tx.get('routes')
    elif ty == 'LookupTx':
        lk = tx.get('lookup') or {}
        d['lookup'] = lk
        if tx.get('dso'):
            d['lookupTable'] = tx['dso']['name']; d['lookupConn'] = tx['dso']['conn']
            d['lookupAttrs'] = tx['dso']['attrs']
        else:
            r = ref_by_dso.get(tx.get('dso_ref'))
            d['lookupTable'] = r['name'] if r else tx.get('dso_ref')
            d['lookupConn'] = r['conn'] if r else None
            d['lookupIsRefTable'] = True
    elif ty == 'UpdateStrategyTx':
        d['updateStrategy'] = a.get('updateStrategy'); d['rejectForwarding'] = a.get('rejectForwarding')
    elif ty == 'AggregatorTx':
        d['aggs'] = [{'port': f['name'], 'expr': short(f['expression'], 20000)} for f in flds if f.get('expression')]
        d['groupByCount'] = len(tx.get('groupByRaw', []))
    elif ty == 'UnionTx':
        d['groups'] = len({f.get('group') for f in flds})
    elif ty == 'MappletTx':
        mp = mg.get(tx.get('mapplet'))
        d['mapplet'] = mp.name if mp else tx.get('mapplet')
    elif ty == 'TokenStandardiserTx':
        d['strategies'] = []
        for s in tx.get('strategies', []):
            refs = [ref_name_by_id.get(o[1], o[1]) for o in s['ops'] if o[0] == 'refTable']
            ops = [o[1] for o in s['ops'] if o[0] == 'op']
            ifn = [g.fields.get(i, {}).get('name') for i in s['in']]
            ofn = [g.fields.get(i, {}).get('name') for i in s['out']]
            d['strategies'].append({'name': s['name'], 'in': ifn, 'out': ofn, 'refTables': refs, 'ops': ops})
    elif ty in ('ParserTx', 'LabelerTx'):
        d['strategies'] = [{'name': s['name'], 'in': [g.fields.get(i, {}).get('name') for i in s['in']],
                            'out': [g.fields.get(i, {}).get('name') for i in s['out']],
                            'refTables': [ref_name_by_id.get(o[1], o[1]) for o in s['ops'] if o[0] == 'refTable']} for s in tx.get('strategies', [])]
        d['parserType'] = a.get('parserType') or a.get('labelerType')
    elif ty == 'MappletInputTx' or ty == 'MappletOutputTx':
        d['ports'] = [{'name': f['name'], 'type': f['type'], 'precision': f['precision']} for f in flds]
    return d


def describe_graph(g, is_mapplet=False):
    inst_by_tx = collections.defaultdict(list)
    for iid, i in g.inst.items():
        inst_by_tx[i['tx']].append(iid)
    out = {'id': g.id, 'name': g.name, 'pushdown': (g.pushdown[0] if g.pushdown else None), 'transformations': [], 'links': [], 'sources': [], 'targets': [], 'targetCols': [],
           'mapplets': [], 'orphans': []}
    linked = set()
    for a, b in g.out_links:
        linked.add(a); linked.add(b)
        out['links'].append([g.inst[a]['name'], g.inst[b]['name']])
    out['deadInputs'] = []
    port_by_field = collections.defaultdict(list)
    for pid, p in g.ports.items():
        port_by_field[p['field']].append(p)
    for fid, f in g.fields.items():
        tx_ = g.tx.get(f.get('tx'))
        if not tx_ or tx_['type'] not in ('ExpressionTx', 'FilterTx', 'UpdateStrategyTx', 'AggregatorTx', 'LookupTx', 'UnionTx'):
            continue
        if f.get('input') and not f.get('expression'):
            ps = port_by_field.get(fid, [])
            if ps and all(not p['from'] for p in ps):
                out['deadInputs'].append({'tx': tx_['name'], 'type': tx_['type'], 'port': f['name'], 'group': f.get('group'),
                                          'hasDownstream': any(p['to'] for p in ps)})
    for tid, tx in g.tx.items():
        sm = tx_summary(g, tx)
        out['transformations'].append(sm)
        if tx['type'] == 'MappletTx':
            out['mapplets'].append(sm['mapplet'])
        for iid in inst_by_tx.get(tid, []):
            if iid not in linked:
                out['orphans'].append({'instance': g.inst[iid]['name'], 'type': tx['type']})
    return out


def trace_targets(g, desc):
    """per target column lineage"""
    for tid, tx in g.tx.items():
        if tx['type'] != 'TargetTx':
            continue
        dso = tx.get('dso') or {'name': flat_by_dso.get(tx.get('dso_ref'), 'flat:' + str(tx.get('dso_ref'))), 'conn': 'FLAT_FILE', 'tableDef': None}
        tdef = tables.get(dso['tableDef'])
        tcols = {c['name']: c for c in tdef['columns']} if tdef else {}
        mapped = set()
        for iid in [i for i, ins in g.inst.items() if ins['tx'] == tid]:
            for pid, p in g.ports.items():
                if p['inst'] != iid or not p['nested']:
                    continue
                f = g.fields.get(p['field'], {})
                nm = f.get('name')
                mapped.add(nm)
                r = tracer.trace(g, pid)
                col = tcols.get(nm)
                srcs = sorted(r['src'])
                det = {k: list(v) for k, v in r['det'].items()}
                desc['targetCols'].append({
                    'target': dso['name'], 'targetConn': dso['conn'], 'col': nm, 'ftype': f.get('type'),
                    'fprec': f.get('precision'), 'fscale': f.get('scale'),
                    'dbType': col['type'] if col else None, 'dbPrec': col['precision'] if col else None,
                    'dbScale': col['scale'] if col else None, 'dbNullable': col['nullable'] if col else None,
                    'linked': bool(p['from']), 'sources': srcs, 'srcDet': det,
                    'logic': [short(x, 500) for x in r['logic']], 'const': r['const']})
        desc.setdefault('targetMeta', []).append({
            'target': dso['name'], 'table': dso['name'], 'tableDef': dso['tableDef'], 'dbColumns': len(tcols),
            'mappedColumns': len(mapped),
            'unmappedDbColumns': [{'name': c['name'], 'nullable': c['nullable'], 'type': c['type'], 'precision': c['precision']}
                                   for n, c in tcols.items() if n not in mapped],
            'pk': tdef['primaryKey'] if tdef else None,
            'pkCols': [], 'tableFound': bool(tdef)})
        if tdef and tdef['primaryKey']:
            pkc = []
            for uk in tdef['uniqueKeys']:
                if uk['id'] == tdef['primaryKey']:
                    pkc = [c for c in uk['cols'] if c in {x['id'] for x in tdef['columns']}]
            idn = {c['id']: c['name'] for c in tdef['columns']}
            desc['targetMeta'][-1]['pkCols'] = sorted({idn[c] for c in pkc if c in idn})


model = {'meta': {'source': os.path.basename(SRC), 'project': m['project'], 'projectAnn': m['projectAnn']},
         'connections': m['connections'], 'tables': m['tables'], 'refTables': [{k: v for k, v in r.items() if k not in ('features', 'featinfo')} for r in m['refTables']],
         'workflows': m['workflows'], 'apps': m['apps'], 'profiles': m['profiles'], 'rest': m['rest'], 'flat': m['flat'],
         'folderPath': m['folderPath'], 'mapIds': name_of_map, 'mapplets': [], 'mappings': []}

# mapplets
for mid, g in mg.items():
    d = describe_graph(g, True)
    d['folder'] = m['folderPath'].get(mid)
    # mapplet I/O
    d['inputs'] = [x for t in d['transformations'] if t['type'] == 'MappletInputTx' for x in t['ports']]
    d['outputs'] = [x for t in d['transformations'] if t['type'] == 'MappletOutputTx' for x in t['ports']]
    # output lineage inside mapplet (to input ports)
    outs = []
    for tid, tx in g.tx.items():
        if tx['type'] != 'MappletOutputTx':
            continue
        for iid in [i for i, ins in g.inst.items() if ins['tx'] == tid]:
            for pid, p in g.ports.items():
                if p['inst'] != iid:
                    continue
                f = g.fields.get(p['field'], {})
                if not f.get('name'):
                    continue
                r = tracer.trace(g, pid, ())
                outs.append({'out': f['name'], 'linked': bool(p['from']), 'logic': [short(x, 500) for x in r['logic']],
                             'sources': sorted(r['src'])})
    d['outLineage'] = outs
    model['mapplets'].append(d)

# regular mappings, pass 2
n = 0
etypes = set()          # every distinct element name in the file (children end before their parent is cleared)
for ev, el in ET.iterparse(SRC, events=('end',)):
    t = imx.L(el.tag)
    etypes.add(t)
    if t == 'Mapping':
        if imx.gid(el) not in mg:
            g = imx.Graph(el)
            decorate(g)
            tracer._all[g.id] = g
            d = describe_graph(g)
            d['folder'] = m['folderPath'].get(g.id)
            d['params'] = []
            for pc in el.findall('parameters'):
                for p in pc:
                    dv = p.find('defaultValue')
                    d['params'].append({'name': imx.U(p.get('name')), 'precision': p.get('precision'),
                                        'default': imx.U(dv.get('valueLiteral')) if dv is not None else None})
            rc = [c for c in el.findall('characteristics/Characteristic') if (c.get(imx.XSI) or '').endswith('RuntimeCharacteristic')]
            d['runtime'] = {}
            if rc:
                d['runtime'] = {imx.L(k): v for k, v in rc[0].attrib.items() if imx.L(k) in ('maximumDataErrors', 'selectedExecutionEnvironmentName')}
                d['runtime']['rejectFiles'] = [h.get('rejectFile') for h in rc[0].iter('TxHandlerConfig') if h.get('rejectFile')]
            trace_targets(g, d)
            model['mappings'].append(d)
            tracer._all.pop(g.id, None)
            tracer.memo = {k: v for k, v in tracer.memo.items() if k[0] in mg}
            n += 1
        el.clear()
    elif t in ('Table', 'Workflow'):
        el.clear()

model['meta']['elementTypes'] = len(etypes)
json.dump(model, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=list)
print('mappings', n, 'mapplets', len(model['mapplets']), 'bytes', os.path.getsize(OUT))
