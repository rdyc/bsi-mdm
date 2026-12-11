"""Informatica Developer IMX export parser (MDM_BSI project).

Pass 1: everything except regular mappings (tables, connections, workflows, ...) + mapplet graphs.
Pass 2: regular mappings, with lineage resolved through mapplets.
Output: a plain-dict model (json-serialisable).
"""
import re
import sys
import json
import urllib.parse
import xml.etree.ElementTree as ET

XSI = '{http://www.w3.org/2001/XMLSchema-instance}type'
SECRET_RE = re.compile(r'(?i)(pwd|passw|secret|token)')


def L(tag):
    return tag.split('}')[-1]


def gid(e):
    for k, v in e.attrib.items():
        if k.endswith('}id'):
            return v
    return None


def idref(e):
    for k, v in e.attrib.items():
        if k.endswith('}idref'):
            return v
    return None


def U(s):
    return urllib.parse.unquote_plus(s) if s is not None else None


def tname(t):
    """'Platform.typesystem%2Fstring' -> 'string' ; id refs -> 'complex'"""
    if not t:
        return None
    t = U(t)
    if t.startswith('U:'):
        return 'complex'
    if 'typesystem/' in t:
        return t.split('typesystem/', 1)[1]
    return t


def mask(s):
    return s


class Graph:
    """Port graph of one mapping / mapplet."""

    def __init__(self, el):
        self.name = el.get('name')
        self.id = gid(el)
        self.tx = {}          # tx id -> dict
        self.fields = {}      # field/feature id -> dict
        self.inst = {}        # instance id -> dict(name, tx)
        self.ports = {}       # port id -> dict
        self.out_links = []   # (from inst id, to inst id)
        self.pushdown = [U(o.get('pushdownType')) for o in el.iter('OptimizerConfig') if o.get('pushdownType')]
        self._build(el)

    # ------------------------------------------------------------------
    def _build(self, el):
        for tx in el.iter('AbstractTransformation'):
            self._tx(tx)
        for ins in el.iter('Instance'):
            iid = gid(ins)
            self.inst[iid] = {'name': ins.get('name'), 'tx': ins.get('transformation')}
            for ol in ins.findall('fromOutlineLinks/OutlineLink'):
                self.out_links.append((ol.get('fromInstance'), ol.get('toInstance')))
            for p in ins.findall('ports/TransformationFieldPort'):
                pid = gid(p)
                self.ports[pid] = {
                    'id': pid, 'inst': iid, 'field': p.get('transformationField'),
                    'from': (p.get('fromPort') or '').split(), 'to': (p.get('toPorts') or '').split(),
                    'nested': False}
                for n in p.findall('children/NestedPort'):
                    nid = gid(n)
                    self.ports[nid] = {
                        'id': nid, 'inst': iid, 'field': n.get('structuralFeature'),
                        'from': (n.get('fromPort') or '').split(), 'to': (n.get('toPorts') or '').split(),
                        'nested': True, 'parent': pid}

    def _tx(self, tx):
        tid = gid(tx)
        ty = tx.get(XSI)
        d = {'id': tid, 'type': ty.split(':')[-1] if ty else None, 'name': U(tx.get('name')),
             'xsi': ty, 'attrs': {L(k): U(v) for k, v in tx.attrib.items() if not k.endswith('}id') and k != XSI}}
        self.tx[tid] = d
        # fields
        for e in tx.iter():
            if e is tx:
                continue
            eid = gid(e)
            if not eid:
                continue
            tg = L(e.tag)
            if tg.endswith('Field') and e.get('name') is not None and tg not in ('FieldParameter',):
                dv = e.find('defaultValue')
                self.fields[eid] = {
                    'id': eid, 'tx': tid, 'name': U(e.get('name')), 'kind': tg,
                    'type': tname(e.get('type')), 'precision': e.get('precision'), 'scale': e.get('scale'),
                    'expression': U(e.get('expression')), 'input': e.get('input') == 'true',
                    'output': e.get('output') == 'true', 'var': e.get('variable') == 'true' or 'Var' in tg,
                    'mappletField': e.get('mappletField'),
                    'group': None,
                    'default': U(dv.get('valueLiteral')) if dv is not None else None,
                }
            elif tg == 'StructuralFeature':
                self.fields[eid] = {
                    'id': eid, 'tx': tid, 'name': U(e.get('name')), 'kind': 'feature',
                    'type': tname(e.get('type')), 'precision': e.get('precision'), 'scale': e.get('scale'),
                    'nullable': e.get('nullable') == 'true', 'expression': None, 'input': False, 'output': True}
        # group (interface) names
        for e in tx.iter():
            tg = L(e.tag)
            if tg.endswith('Interface') and e.get('name') is not None and tg not in ('MappletInterfaceCardinality',):
                for f in e.iter():
                    fid = gid(f)
                    if fid in self.fields and self.fields[fid].get('kind', '').endswith('Field'):
                        self.fields[fid]['group'] = U(e.get('name'))
                        self.fields[fid].setdefault('group_cond', U(e.get('dataCondition')))
        # strategy-style derivations (standardiser / parser / labeler ...)
        der = {}
        strat = []
        for e in tx.iter():
            ins_ = e.find('inputs')
            outs_ = e.find('outputs')
            if ins_ is not None and outs_ is not None and L(e.tag) not in ('Capability',):
                ii = [x.get('field') for x in ins_ if x.get('field')]
                oo = [x.get('field') for x in outs_ if x.get('field')]
                ops = []
                for op in e.iter():
                    rt = op.get('refTable')
                    if rt:
                        ops.append(('refTable', rt))
                    if L(op.tag) == 'TokStdOp' or (op.get(XSI) or '').endswith('Op'):
                        ops.append(('op', U(op.get('name'))))
                    if op.get('wordsDictionary') or op.get('dictionary'):
                        ops.append(('dict', op.get('wordsDictionary') or op.get('dictionary')))
                for o in oo:
                    der[o] = {'inputs': ii, 'strategy': U(e.get('name')), 'ops': ops, 'function': U(e.get('function'))}
                strat.append({'name': U(e.get('name')), 'in': ii, 'out': oo, 'ops': ops})
        d['refs'] = sorted({v for e in tx.iter() for k, v in e.attrib.items() if v.startswith('U:') and not k.endswith('}id')} - {tid})
        d['derive'] = der
        d['strategies'] = strat
        # source / target / lookup dso
        dso = tx.find('anonymousDso')
        if dso is not None:
            cfg = dso.find('defaultConfigs/DSORuntimeConfig')
            d['dso'] = {
                'type': (dso.get(XSI) or '').split(':')[-1], 'name': U(dso.get('name')),
                'tableDef': dso.get('tableDefinitions') or dso.get('tableDefinition'),
                'conn': cfg.get('connectionName') if cfg is not None else None,
                'connId': cfg.get('connectInfo') if cfg is not None else None,
                'attrs': {L(k): U(v) for k, v in dso.attrib.items()
                          if L(k) in ('loadType', 'truncateTargetTable', 'preSQL', 'postSQL', 'sqlQuery', 'queryMode',
                                      'filterCondition', 'updateStrategy', 'reCreateTargetTable', 'selectDistinct')},
                'cols': []}
            for cx in dso.iter('ComplexType'):
                for f in cx.findall('features/StructuralFeature'):
                    d['dso']['cols'].append(gid(f))
            # relational field -> column mapping
            d['dso']['relfields'] = {rf.get('feature'): rf.get('column') for rf in dso.iter('RelationalField')}
        elif tx.get('dso'):
            d['dso_ref'] = tx.get('dso')
        # lookup details
        if d['type'] == 'LookupTx':
            d['lookup'] = {k: U(tx.get(k)) for k in ('lookupCondition', 'multipleMatchHandling', 'returnPort',
                                                       'persistentCache', 'updateDynamicCacheCondition',
                                                       'lookupSqlOverride', 'cacheEnabled')}
        if d['type'] == 'MappletTx':
            d['mapplet'] = tx.get('mapplet')
        if d['type'] == 'RouterTx':
            d['routes'] = [(U(i.get('name')), U(i.get('dataCondition'))) for i in tx.iter('RouterDataInterface')
                           if i.get('output') == 'true']
        if d['type'] == 'AggregatorTx':
            gb = []
            for g in tx.findall('groupByFields/fields'):
                gb.append(g.get('idref') or g.get('field') or '')
            d['groupBy'] = [x for x in gb if x]
            for g in tx.iter():
                if L(g.tag) == 'fields' and g.get(next((k for k in g.attrib if k.endswith('}idref')), 'x')):
                    pass
            d['groupByRaw'] = [v for g in tx.findall('groupByFields//*') for k, v in g.attrib.items()
                               if k.endswith('}idref') or k in ('field', 'fieldRef')]


# ----------------------------------------------------------------------
class Tracer:
    ID_RE = re.compile(r'[A-Za-z_][A-Za-z0-9_$#]*')

    def __init__(self, mapplets, tables_by_id, readdso):
        self.mapplets = mapplets      # id -> Graph
        self.tables_by_id = tables_by_id
        self.memo = {}

    def src_label(self, g, port):
        ins = g.inst[port['inst']]
        tx = g.tx[ins['tx']]
        f = g.fields.get(port['field'], {})
        dso = tx.get('dso') or {}
        return '%s.%s' % (dso.get('name', tx['name']), f.get('name', '?'))

    def trace(self, g, pid, stack=(), depth=0):
        self._all[g.id] = g
        key = (g.id, pid, stack)
        if key in self.memo:
            return self.memo[key]
        self.memo[key] = {'src': set(), 'logic': [], 'const': False, 'det': {}}  # cycle guard
        res = self._trace(g, pid, stack, depth)
        self.memo[key] = res
        return res

    @staticmethod
    def _merge(a, b):
        a['src'] |= b['src']
        a['det'].update(b.get('det', {}))
        for x in b['logic']:
            if x not in a['logic']:
                a['logic'].append(x)
        a['const'] = a['const'] or b['const']

    def _trace(self, g, pid, stack, depth):
        out = {'src': set(), 'logic': [], 'const': False, 'det': {}}
        if depth > 400:
            return out
        p = g.ports.get(pid)
        if not p:
            return out
        ins = g.inst[p['inst']]
        tx = g.tx.get(ins['tx'])
        if not tx:
            return out
        f = g.fields.get(p['field'], {})
        ty = tx['type']
        fname = f.get('name')

        # ---- source leaf
        if ty == 'SourceTx':
            dso = tx.get('dso') or {}
            lab = '%s.%s' % (dso.get('name', tx['name']), fname)
            out['src'].add(lab)
            out['det'][lab] = (f.get('type'), f.get('precision'), f.get('scale'))
            return out

        # ---- mapplet boundaries
        if ty == 'MappletTx':
            mg = self.mapplets.get(tx.get('mapplet'))
            if f.get('output') and mg is not None:
                inner_fid = f.get('mappletField')
                # find inner port on this field
                for ipid, ip in mg.ports.items():
                    if ip['field'] == inner_fid and not ip['nested']:
                        sub = self.trace(mg, ipid, stack + ((g.id, p['inst']),), depth + 1)
                        self._merge(out, sub)
                        out['logic'].append('mapplet:' + mg.name)
                        return out
                return out
            # input side -> follow outward link
        if ty == 'MappletInputTx' and stack:
            og_id, oinst = stack[-1]
            og = self._graph_by_id(og_id)
            if og is not None:
                inner_fid = p['field']
                for opid, op in og.ports.items():
                    if op['inst'] == oinst:
                        of = og.fields.get(op['field'], {})
                        if of.get('mappletField') == inner_fid and of.get('input'):
                            sub = self.trace(og, opid, stack[:-1], depth + 1)
                            self._merge(out, sub)
                            return out
            return out

        # ---- lookup return
        if ty == 'LookupTx' and p['nested']:
            lk = tx.get('lookup') or {}
            if tx.get('dso'):
                tname_ = tx['dso']['name']
            else:
                tdef = self.tables_by_id.get(tx.get('dso_ref'), None)
                tname_ = tdef['name'] if tdef else tx.get('dso_ref')
            out['src'].add('LKP:%s.%s' % (tname_, fname))
            out['det']['LKP:%s.%s' % (tname_, fname)] = (f.get('type'), f.get('precision'), f.get('scale'))
            cond = lk.get('lookupCondition')
            out['logic'].append('LOOKUP %s [%s] on %s' % (ins['name'], tname_, cond))
            self._deps_by_name(g, p, tx, cond or '', out, stack, depth)
            return out

        # ---- generic: expression on this field
        expr = f.get('expression')
        if expr:
            out['logic'].append('%s.%s = %s' % (ins['name'], fname, expr))
            self._deps_by_name(g, p, tx, expr, out, stack, depth, skip=fname)
            if not out['src'] and not any(True for _ in p['from']):
                out['const'] = True
        # strategy-style derivations
        der = tx.get('derive', {}).get(p['field'])
        if der:
            lab = '%s.%s <- %s' % (ins['name'], fname, der['strategy'])
            if der['ops']:
                lab += ' ' + ','.join('%s' % (o[1] if o[0] == 'op' else 'ref:' + o[1]) for o in der['ops'][:3])
            out['logic'].append(lab)
            for fi in der['inputs']:
                for opid, op in g.ports.items():
                    if op['inst'] == p['inst'] and op['field'] == fi:
                        self._merge(out, self.trace(g, opid, stack, depth + 1))
        # route/filter condition annotation
        if ty == 'RouterTx' and f.get('group') and f.get('group_cond'):
            out['logic'].append('ROUTE %s: %s' % (f['group'], f['group_cond']))
        if ty == 'FilterTx':
            c = tx['attrs'].get('filterCondition')
            if c and ('FILTER ' + c) not in out['logic']:
                out['logic'].append('FILTER ' + c)
        # follow links upstream
        for fp in p['from']:
            sub = self.trace(g, fp, stack, depth + 1)
            self._merge(out, sub)
        # implicit pass-through (Joiner / Union / Router output group <- input group(s), matched by field name)
        if not p['from'] and not expr and ty in ('JoinerTx', 'UnionTx', 'RouterTx') and fname:
            if ty == 'JoinerTx':
                out['logic'].append('JOIN %s: %s' % (ins['name'], tx['attrs'].get('joinCondition')))
            for opid, op in g.ports.items():
                if op['inst'] != p['inst'] or opid == pid or op['nested']:
                    continue
                of = g.fields.get(op['field'], {})
                if of.get('name') == fname and of.get('input') and op['from']:
                    self._merge(out, self.trace(g, opid, stack, depth + 1))
        return out

    def _deps_by_name(self, g, p, tx, expr, out, stack, depth, skip=None):
        names = {m.lower() for m in self.ID_RE.findall(expr)}
        for opid, op in g.ports.items():
            if op['inst'] != p['inst'] or opid == p['id'] or op['nested'] != False:
                continue
            of = g.fields.get(op['field'], {})
            nm = (of.get('name') or '').lower()
            if nm and nm in names and nm != (skip or '').lower():
                if op['from'] or of.get('expression'):
                    self._merge(out, self.trace(g, opid, stack, depth + 1))

    def _graph_by_id(self, gid_):
        return self._all.get(gid_)

    _all = {}


# ----------------------------------------------------------------------
def parse_table(el):
    cols = []
    for c in el.findall('columns/Column'):
        cols.append({'id': gid(c), 'name': U(c.get('name')), 'type': tname(c.get('type')),
                     'precision': c.get('precision'), 'scale': c.get('scale'),
                     'nullable': c.get('nullable') == 'true'})
    uks = []
    for u in el.findall('uniqueKeys'):
        uks.append({'id': gid(u), 'name': U(u.get('name')),
                    'cols': [x for e in u.iter() for k, v in e.attrib.items() if k == 'columns' for x in v.split()]})
    return {'id': gid(el), 'name': U(el.get('name')), 'physical': U(el.get('physicalName')),
            'conn': el.get('connectionName'), 'connType': (el.get('connectionType') or '').split('.')[-1],
            'primaryKey': el.get('primaryKey'), 'columns': cols, 'uniqueKeys': uks,
            'annotations': [(U(n.get('name'))) for n in el.iter('NameValuePair')],
            'colNotes': [{'column': U(c.get('name')), 'note': U(a.get('body'))}
                         for c in el.findall('columns/Column') for a in c.findall('annotations/Annotation') if a.get('body')]}


def parse_refTable(el):
    dso = el.find('readRelationalDSO')
    cols = []
    if dso is not None:
        for f in dso.iter('StructuralFeature'):
            cols.append(U(f.get('name')))
    cfg = el.find('.//DSORuntimeConfig')
    feats = {gid(f): U(f.get('name')) for f in el.iter('StructuralFeature')}
    featinfo = {gid(f): {'name': U(f.get('name')), 'type': tname(f.get('type')), 'precision': f.get('precision'), 'scale': f.get('scale'), 'nullable': f.get('nullable') == 'true'} for f in el.iter('StructuralFeature')}
    return {'id': gid(el), 'name': U(el.get('name')), 'editable': el.get('editable'),
            'conn': cfg.get('connectionName') if cfg is not None else None,
            'dsoId': gid(dso) if dso is not None else None, 'features': feats, 'featinfo': featinfo,
            'columns': cols, 'table': U(dso.get('name')) if dso is not None else None}


def parse_workflow(el):
    """One Workflow element -> dict. Reads every child path found in the export (see scratch_exploration/probe_wf_paths.py):
    characteristics (recovery, log level), parameters, variables (string, date), task instances with their command / mapping /
    expression / session / command settings, annotations, input and output bindings (resolved to names) and sequence flows.
    A binding that carries a secret variable keeps only the variable name, never a value."""
    wf = {'id': gid(el), 'name': U(el.get('name')), 'first': el.get('firstInstance'), 'vars': [], 'tasks': [], 'flows': [],
          'chars': [], 'params': []}
    for ch in el.findall('characteristics/Characteristic'):
        wf['chars'].append({L(k): v for k, v in ch.attrib.items() if L(k) not in ('id', 'type')})
    for p in el.findall('parameters/UserDefinedParameter'):
        dv = p.find('defaultValue')
        wf['params'].append({'id': gid(p), 'name': U(p.get('name')), 'precision': p.get('precision'), 'type': tname(p.get('typeinfo')),
                             'default': U(dv.get('valueLiteral')) if dv is not None else None})
    pid2name = {p['id']: p['name'] for p in wf['params']}
    vid2name = {}
    for v in el.findall('workflowVariables/Variable'):
        iv = v.find('initialValue')
        val = None
        if iv is not None:
            val = U(iv.get('stringValue') or iv.get('integerValue') or iv.get('dateValue') or iv.get('value') or
                    next((x for k, x in iv.attrib.items() if k.endswith('Value')), None))
        nm = U(v.get('name'))
        vid2name[gid(v)] = nm
        sec = bool(SECRET_RE.search(nm or '')) and bool(val)
        wf['vars'].append({'name': nm, 'type': tname(v.get('type')), 'initial': '***MASKED***' if sec else val,
                           'secret': sec, 'secretLen': len(val) if sec else 0})
    iid2name = {}
    for ti in el.findall('taskInstances/TaskInstance'):
        iid2name[gid(ti)] = U(ti.get('name'))

    boxes = {}
    for c in el.iter('mappingTaskConfig'):                       # ids of session settings, filled before the bindings are read
        for b in c: boxes[gid(b)] = L(b.tag)

    def vname(i):
        return vid2name.get(i) or pid2name.get(i) or boxes.get(i) or (U(i).split('.')[-1] if i else None)

    for ti in el.findall('taskInstances/TaskInstance'):
        at = ti.find('anonymousTask')
        ty = (at.get(XSI) if at is not None else None) or ''
        t = {'id': gid(ti), 'name': U(ti.get('name')), 'type': ty.split(':')[-1], 'mapping_id': None, 'command': None,
             'assign': [], 'bindings': [], 'outBindings': [], 'endMode': None, 'notes': {}, 'cmdCfg': None}
        if at is not None:
            t['mapping_id'] = at.get('mapping')
            t['command'] = U(at.get('command'))
            t['endMode'] = at.get('endMode')
            for ex in at.findall('expressions/AssignmentExpression'):
                t['assign'].append({'expr': U(ex.get('expressionString')), 'var': ex.get('variable') or ex.get('target'),
                                    'id': gid(ex)})
            cfg = at.find('mappingTaskConfig')
            if cfg is not None:
                for c in cfg: boxes[gid(c)] = L(c.tag)          # a binding can target a session setting by its id
                t['cfg'] = {L(c.tag): U(c.get('value')) for c in cfg if c.get('value') is not None}
                for c in cfg:                      # settings stored as a flag or an empty box, not as a value
                    if c.get('value') is None:
                        t['cfg'].setdefault('_empty', []).append(L(c.tag) + ('(receiving)' if c.get('isReceiving') == 'true' else ''))
            cc = at.find('commandTaskConfig')
            if cc is not None:
                t['cmdCfg'] = {L(c.tag): (U(c.get('value')) if c.get('value') is not None else None) for c in cc}
            for nv in at.findall('annotations/Annotation/nameValuePairs/NameValuePair'):
                vv = nv.find('value')
                t['notes'][U(nv.get('name'))] = U(vv.get('valueLiteral')) if vv is not None and vv.get('valueLiteral') is not None else None
        for ib in ti.findall('inputBindings/InputBinding'):
            i = ib.find('input'); v = ib.find('value')
            if i is None or v is None: continue
            tgt = U(i.get('name')) or vname(i.get('parameter')) or vname(i.get('boxedReceiverObject')) or ''
            vt = (v.get(XSI) or '').split(':')[-1]
            if v.get('variable'):
                val = '${var:%s}' % vname(v.get('variable'))
            elif v.get('parameter'):
                val = '${par:%s}' % vname(v.get('parameter'))
            else:
                lv = v.find('value')
                val = (U(lv.get('stringValue')) if lv is not None and lv.get('stringValue') is not None else '') if vt.endswith('LiteralValue') else None
            t['bindings'].append({'target': tgt, 'kind': vt.replace('Rollup', '').replace('Value', ''), 'value': val})
        for ob in ti.findall('outputBindings/OutputBinding'):
            o = ob.find('output'); g = ob.find('target')
            if o is None or g is None: continue
            t['outBindings'].append({'output': U(o.get('name')), 'source': (U(o.get('taskOutput')).split('.')[-1] if o.get('taskOutput') else
                                     ('expression' if o.get('expression') else 'mapping output')),
                                     'to': vname(g.get('variable'))})
        for sf in ti.findall('outgoingSequenceFlows/SequenceFlow'):
            wf['flows'].append({'from': t['name'], 'to': iid2name.get(sf.get('toInstance')), 'name': U(sf.get('name')),
                                'cond': U(sf.get('condition')), 'default': sf.get('isDefault') == 'true'})
        wf['tasks'].append(t)
    return wf


def parse_profile(el):
    ann = el.find('annotations/Annotation')
    pr = {'id': gid(el), 'name': U(el.get('name')), 'desc': U(ann.get('body')) if ann is not None else None,
          'property': el.get('profileProperty'), 'saved': el.get('timeLastSaved'), 'records': [], 'rules': [], 'tasks': []}
    for r in el.iter('ProfileableRecord'):
        pr['records'].append({'name': U(r.get('name')), 'fields': len(r.findall('profileableFields/ProfileableField'))})
    for t in el.findall('profileTasks/ProfileTask'):
        pr['tasks'].append({L(k): U(v) for k, v in t.attrib.items() if L(k) in
                            ('name', 'enableVerbose', 'purgePreviousResults', 'stageVerbose', 'selectedExecutionEnvironmentName')})
    # rule bindings: DerivedFieldSet name -> rule mapplet id, bound source columns, outputs
    for d in el.iter('DerivedFieldSet'):
        pr['rules'].append({'name': U(d.get('name')), 'ruleMapplet': d.get('ruleMapplet'),
                            'inputs': [rb.get('sourceColumn') for rb in d.findall('ruleFieldBindings/RuleFieldBinding')],
                            'outputs': [U(ro.get('name')) for ro in d.findall('ruleOutputs/RuleOutput')]})
    pr['functions'] = {}
    for fdef in el.iter('FunctionDefinition'):
        k = '%s/%s/%s' % (fdef.get('functionType'), fdef.get('verbosePolicy') or '-', fdef.get('enabled') or 'true')
        pr['functions'][k] = pr['functions'].get(k, 0) + 1
    pr['filters'] = [U(f.get('condition')) for f in el.iter('FilterCriteria')]
    pr['sampling'] = [U(x.get('samplingType')) for x in el.iter('samplingPolicy')]
    pr['_n_children'] = {}
    for c in el:
        pr['_n_children'][L(c.tag)] = pr['_n_children'].get(L(c.tag), 0) + 1
    return pr


def parse_conn(el):
    return {'id': gid(el), 'name': U(el.get('name')), 'kind': L(el.tag), 'type': el.get('connectionType'),
            'attrs': {L(k): U(v) for k, v in el.attrib.items() if L(k) not in ('id', 'name', 'connectionType')},
            'extra': [(L(c.tag), {L(k): U(v) for k, v in c.attrib.items() if not k.endswith('}id') and L(k) != 'type'}) for c in el]}


def parse_folder_contents(el):
    return [(idref(c), (c.get(XSI) or '').split(':')[-1]) for c in el.findall('contents/IObject')]


# ----------------------------------------------------------------------
def walk_project(proj_el, folders_el):
    """Return id -> folder path."""
    byid = {}
    path = {}

    def rec(contents_owner, prefix):
        for c in contents_owner.findall('contents/IObject'):
            ref = idref(c)
            ty = (c.get(XSI) or '').split(':')[-1]
            if ref is None:   # inline
                if ty == 'Folder':
                    nm = U(c.get('name'))
                    rec(c, prefix + [nm])
                continue
            if ty == 'Folder':
                fe = folders_el.get(ref)
                if fe is not None:
                    rec(fe, prefix + [U(fe.get('name'))])
            else:
                path[ref] = '/'.join(prefix)
        return

    rec(proj_el, [])
    return path


def build(path, progress=print):
    model = {'connections': [], 'tables': [], 'refTables': [], 'workflows': [], 'apps': [], 'profiles': [],
             'rest': [], 'flat': [], 'mappings': [], 'mapplets': [], 'folders': {}, 'project': None}
    mapplet_graphs = {}
    folder_elems = {}
    project_el = None
    mapping_ids = {}
    n = 0
    # ---------------- pass 1
    for ev, el in ET.iterparse(path, events=('end',)):
        t = L(el.tag)
        if t == 'Mapping':
            g = Graph(el)
            if any(tx['type'] == 'MappletInputTx' for tx in g.tx.values()):
                mapplet_graphs[g.id] = g
                model['mapplets'].append(g.id)
            mapping_ids[g.id] = g.name
            el.clear()
        elif t == 'Table':
            model['tables'].append(parse_table(el)); el.clear()
        elif t == 'Workflow':
            model['workflows'].append(parse_workflow(el)); el.clear()
        elif t == 'ReferenceTable':
            model['refTables'].append(parse_refTable(el)); el.clear()
        elif t in ('OracleNativeConnectInfo', 'InfaJDBCConnectInfo', 'SQLServerNativeConnectInfo'):
            model['connections'].append(parse_conn(el)); el.clear()
        elif t == 'ApplicationSpec':
            model['apps'].append({'id': gid(el), 'name': U(el.get('name')),
                                  'features': [{'name': U(f.get('name')), 'type': (f.get(XSI) or '').split(':')[-1],
                                                'workflow': f.get('workflow')} for f in el.findall('features/Feature')]})
            el.clear()
        elif t == 'ProfileDefinition':
            model['profiles'].append(parse_profile(el)); el.clear()
        elif t == 'RestEndpoint':
            model['rest'].append({'name': U(el.get('name')), 'xml': ET.tostring(el, encoding='unicode')[:6000]}); el.clear()
        elif t == 'FlatByteDataSource':
            model['flat'].append({'name': U(el.get('name')), 'dso': next((gid(x) for x in el.iter() if L(x.tag) == 'defaultGenerator'), None) and None,
                                  'dsoAlt': next((gid(x) for x in el.iter() if x.get(XSI, '').endswith('FlatByteGenerateDataSourceOperation')), None),
                                  'all_ids': [gid(x) for x in el.iter() if gid(x) and x.get(XSI, '').endswith('DataSourceOperation')],
                                  'cols': [U(c.get('name')) for c in el.iter('FlatByteColumn')]}); el.clear()
        elif t == 'Folder':
            folder_elems[gid(el)] = el
        elif t == 'Project':
            project_el = el
    model['_mapping_ids'] = mapping_ids
    model['project'] = U(project_el.get('name')) if project_el is not None else None
    model['projectAnn'] = [(U(e.get('value1'))) for e in project_el.iter() if e.get('key1') == 'projectName'] if project_el is not None else []
    model['folderPath'] = walk_project(project_el, folder_elems) if project_el is not None else {}
    progress('pass1: %d mapplet graphs, %d mappings total' % (len(mapplet_graphs), len(mapping_ids)))
    return model, mapplet_graphs


if __name__ == '__main__':
    m, mg = build(sys.argv[1])
    print({k: (len(v) if hasattr(v, '__len__') else v) for k, v in m.items()})
