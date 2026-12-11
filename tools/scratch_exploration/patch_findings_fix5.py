import os
here = os.path.dirname(os.path.abspath(__file__))
def edit(fn, pairs):
    p = os.path.join(here, '..', fn); s = open(p, encoding='utf-8').read()
    for old, new in pairs:
        assert s.count(old) == 1, (fn, s.count(old), old[:80])
        s = s.replace(old, new)
    open(p, 'w', encoding='utf-8').write(s)

edit('findings.py', [
 # F-19: a workflow outside an application can still be started by name from another workflow
 ("""'startWorkflow only works for workflows in a deployed Application. %s are in none. %s' % (', '.join(nia), 'Neither is called by another workflow either.' if not (set(nia) & called) else ''),""",
  """'startWorkflow only works for workflows in a deployed Application. %s are in none. %s' % (', '.join(nia),
         ('%s %s started by another workflow with infacmd (%s); check that it is deployed elsewhere. ' % (', '.join(sorted(set(nia) & called)), 'is' if len(set(nia) & called) == 1 else 'are', 'start-by-name needs a deployed application') if (set(nia) & called) else '')
         + ('%s %s called by no other workflow.' % (', '.join(sorted(set(nia) - called)), 'is' if len(set(nia) - called) == 1 else 'are') if (set(nia) - called) else '')),"""),
 # F-21: count of mapping tasks and their optimisation level from the data
 ("""which is -1 on all 378 mapping tasks in the export, and on the product version.""",
  """which is %s on all %d mapping tasks in the export, and on the product version."""),
])
print('ok')
