import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'troubleshoot.py'); s = open(p, encoding='utf-8').read()
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:80]); s = s.replace(old, new)
sub("""        ['Exit code of `infacmd ... startWorkflow -w`', 'Variable `v_exit_code` and the `exitCode` output of the command task', 'The command task that starts a child workflow', 'The exclusive gateway after it'],""",
    """        ['Exit code of `infacmd ... startWorkflow -w`', 'Variable `v_exit_code`, captured by %s only' % (', '.join('`%s/%s`' % x for x in exit_tasks) or 'no task'), 'The command task that starts a child workflow', 'Not read by the gateways: they test the `v_status_*` variables below'],
        ['Status variables `v_status_*`, `v_at_status_*`', 'Workflow variables of the parent. Gateway conditions test them (for example `$var:v_status_1=0`)', 'Mapping tasks (`taskStatus` output) and assignment tasks', 'Exclusive gateways: one branch continues, the default branch ends the workflow'],""")
sub("""    sf = collections.Counter(); logs = collections.Counter()""",
    """    exit_tasks = [(w['name'], t['name']) for w in m['workflows'] for t in w['tasks'] for o in t['outBindings'] if o['source'] == 'exitCode']
    sf = collections.Counter(); logs = collections.Counter()""")
sub("""A wrong or expired password fails every one of them at once; the symptom is that the first `startWorkflow` in a run fails and the rest are never reached.\n'""",
    """A wrong or expired password makes every one of them fail the same way, so check it first when many start commands fail together. What each failure then does depends on the branch after it (see the gateways under *By workflow*).\n'""")
open(p, 'w', encoding='utf-8').write(s); print('ok')
