"""Compare what the model holds about workflows with the raw element counts (probe_wf_paths.py)."""
import json, os, collections
here = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(here, '..', 'tmp', 'model.json'), encoding='utf-8'))
W = M['workflows']; T = [t for w in W for t in w['tasks']]
raw = {'Characteristic': 49, 'UserDefinedParameter': 1, 'Variable': 822, 'TaskInstance': 1026, 'AssignmentExpression': 73, 'InputBinding': 26366, 'OutputBinding': 457,
       'SequenceFlow': 1151, 'NameValuePair': 547, 'commandTaskConfig': 180, 'mappingTaskConfig': 509, 'endMode': 59, 'literal binding values': 193}
got = {'Characteristic': sum(len(w['chars']) for w in W), 'UserDefinedParameter': sum(len(w['params']) for w in W), 'Variable': sum(len(w['vars']) for w in W),
       'TaskInstance': len(T), 'AssignmentExpression': sum(len(t['assign']) for t in T), 'InputBinding': sum(len(t['bindings']) for t in T),
       'OutputBinding': sum(len(t['outBindings']) for t in T), 'SequenceFlow': sum(len(w['flows']) for w in W),
       'NameValuePair': sum(len(t['notes']) for t in T), 'commandTaskConfig': sum(1 for t in T if t['cmdCfg'] is not None), 'mappingTaskConfig': sum(1 for t in T if 'cfg' in t),
       'endMode': sum(1 for t in T if t['endMode']), 'literal binding values': sum(1 for t in T for b in t['bindings'] if b['kind'] == 'Literal' and b['value'] is not None)}
for k in raw: print('%-26s raw %6d  model %6d  %s' % (k, raw[k], got[k], 'ok' if raw[k] == got[k] else '<-- DIFFERS'))
print('bindings by kind:', collections.Counter(b['kind'] for t in T for b in t['bindings']))
print('NameValuePair names:', collections.Counter(n for t in T for n in t['notes']))
