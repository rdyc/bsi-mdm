import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'findings.py'); s = open(p, encoding='utf-8').read()
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
sub("""on all %d mapping tasks in the export, and on the product version. The export does not show which.',
        ', '.join(pd), 'Confirm whether pushdown is intended for these mappings. If not, clear it; if it is, document why only these four use it.'""",
    """on all %d mapping tasks in the export, and on the product version. The export does not show which.' % (_lv, _nt),
        ', '.join(pd), 'Confirm whether pushdown is intended for these mappings. If not, clear it; if it is, document why only these %d use it.' % len(pd)""")
sub("pd = [x['name'] for x in m['mappings'] if x.get('pushdown')]\n",
    "pd = [x['name'] for x in m['mappings'] if x.get('pushdown')]\n"
    "_lvs = collections.Counter(str((t.get('cfg') or {}).get('optimizationLevel')) for w in m['workflows'] for t in w['tasks'] if t['type'] == 'MappingTask')\n"
    "_nt = sum(_lvs.values()); _lv = ', '.join(sorted(_lvs)) if len(_lvs) == 1 else 'set differently (%s)' % ', '.join('%s x%d' % kv for kv in _lvs.most_common())\n")
open(p, 'w', encoding='utf-8').write(s); print('ok')
