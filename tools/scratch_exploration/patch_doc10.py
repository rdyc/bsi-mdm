import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gen_docs.py')
s = open(p, encoding='utf-8').read()
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new)
sub("(including the 1,734 rule bindings)", "(including the @RB@ rule bindings)")
sub("the 378 session settings on workflow mapping tasks (all 378 are identical: date format",
    "the session settings on the @NT@ workflow mapping tasks (@SESS@: date format")
sub("(the same on all 230 that have them;", "(the same on all @STR@ that have them;")
sub("(the same in all 17 profiles, no sampling)", "(the same in all @NPF@ profiles, no sampling)")
sub("the update-strategy expressions (40, all `IIF(ISNULL(key), DD_INSERT, DD_UPDATE)`); and the 94 workflow tasks whose session log name differs from the task name (they are clones of one reused mapping, `m_get_wf_status`, with a numeric suffix).",
    "the update-strategy expressions (@US@); and the @LOG@. Most are clones of one reused status mapping, with a numeric suffix in the log name.")
sub("Re-run them on a new export to refresh every document and the workbook.\n')",
    "Re-run them on a new export to refresh every document and the workbook.\n'\n"
    "  .replace('@RB@', '{:,}'.format(_rb)).replace('@NT@', str(len(_mt))).replace('@SESS@', _sess_txt).replace('@STR@', str(_stream))\n"
    "  .replace('@NPF@', str(len(m['profiles']))).replace('@US@', _us_txt).replace('@LOG@', _log_txt))")
open(p, 'w', encoding='utf-8').write(s); print('ok')
