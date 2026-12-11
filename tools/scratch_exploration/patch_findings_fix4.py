import os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'findings.py')
s = open(p, encoding='utf-8').read()
a = s.index("if pbad:\n    add('Medium', 'Data Quality', 'Profiles are copies of PRF_APPEL_IKURMA")
b = s.index("Rebuild PRF_NOS_CILEM on HIST_NOS_CILEM")
b = s.index("\n", b) + 1
new = '''if pbad:
    _np = len(m['profiles'])
    _first = collections.Counter(t for _, ns_, _r in pbad for t in ns_).most_common(1)[0]
    _other = collections.Counter(t for _, ns_, _r in pbad for t in ns_ if t != _first[0])
    # a profile whose profiled object belongs to a different profile name (e.g. PRF_NOS_CILEM -> HIST_APPEL)
    _wrong_rec = [(a_, c_) for a_, b_, c_ in pbad if c_ and a_.replace('PRF_', '').upper() not in ','.join(c_).upper()]
    add('Medium', 'Data Quality', 'Profiles carry the task name of another profile (task name / profiled object not updated)', [p[0] for p in pbad],
        'In %d of %d profiles the ProfileTask name differs from the profile name; %d of them carry the name %s.%s%s'
        % (len(pbad), _np, _first[1], _first[0],
           (' Others: %s.' % ', '.join('%s (%d)' % kv for kv in _other.most_common())) if _other else '',
           (' The profiled object does not match the profile name for: %s - so those quality results describe another source.' % '; '.join('%s profiles %s' % (a_, ','.join(c_)) for a_, c_ in _wrong_rec)) if _wrong_rec else ''),
        '; '.join('%s: task=%s record=%s' % (a, ','.join(b), ','.join(c)) for a, b, c in pbad[:5]) + (' ...' if len(pbad) > 5 else ''),
        'Rename the tasks to match their profile and re-point any profile whose record does not match its name, so results are not attributed to the wrong profile.')
'''
s = s[:a] + new + s[b:]
open(p, 'w', encoding='utf-8').write(s)
print('ok')
