s = open('perf_rules.py', encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)

rep("Total run time is therefore close to the sum of the stage times, not the longest one.'",
    "The run time of the serial stages therefore adds up instead of overlapping.'")
rep("'wf_customer holds only dummy source and target tables; its two mappings exist to run a stored procedure in the pre/post SQL.' % '; '.join('%s / %s' % p for p in free),\n                '; '.join('%s: reads %d, writes %d tables' % (n, len(data[n][0]), len(data[n][1])) for n in names),",
    "'Tables counted exclude TABLE_REFRESH_CONTROL, WORKFLOW_RUNNING_STATUS and the DUMMY_SOURCE / DUMMY_TARGET placeholders. wf_customer has none left: its two mappings read and write only dummy tables and exist to run a stored procedure in the pre/post SQL.' % '; '.join('%s / %s' % p for p in free),\n                '; '.join('%s: reads %d, writes %d data tables' % (n, len(data[n][0]), len(data[n][1])) for n in names),")
rep("'%s runs %d mappings in a single line. They form %d source-to-history pipelines (%s) that touch different tables, apart from",
    "'%s runs %d mappings in a single line. The first %d of them form %d source-to-history pipelines (%s) that touch different tables, apart from")
rep("% (wn, len(seq), len(groups), '; '.join('%s -> %s' % (a, b) for a, b, _ in groups)),",
    "% (wn, len(seq), 2 * len(groups), len(groups), '; '.join('%s -> %s' % (a, b) for a, b, _ in groups)),")
rep("'Time one launch of m_get_wf_status. If it is more than a second or two, replace the status mappings with an infacmd/SQL command task, or use the exit code of startWorkflow -w, which the workflow already receives ($var:v_exit_code).',",
    "'Time one launch of m_get_wf_status. If it is more than a second or two, ask whether a command task that reads the status table (or the exit code of startWorkflow -w, which the workflow already tests in v_exit_code) can replace it. '\n            'The mapping may be used because it reads the per-mapping result, which the exit code alone may not give.',")
open('perf_rules.py', 'w', encoding='utf-8').write(s)
print('ok')
