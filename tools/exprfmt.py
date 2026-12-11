"""Readable layout for Informatica transformation-language expressions.

format_expr() only changes whitespace outside string literals. It never edits the text of a literal, a name or an operator.
That property is checked by same_tokens() and by the round-trip test in run_all.py --verify / tools/verify_raw.py.
"""
import re

_TOKEN = re.compile(r"""
    (?P<str>'(?:[^']|'')*')           # string literal; '' is an escaped quote
  | (?P<ws>\s+)
  | (?P<open>\()
  | (?P<close>\))
  | (?P<comma>,)
  | (?P<concat>\|\|)
  | (?P<word>(?:(?!\|\|)[^\s(),'])+)   # identifiers, numbers, other operators
""", re.X)

# a call is split over several lines when it is longer than this, or holds a nested call with arguments
LINE = 78
KEYWORDS_BREAK = ('AND', 'OR')


def tokens(s):
    """Split into (kind, text). Unterminated quotes fall through as plain words so nothing is lost."""
    out = []; i = 0
    while i < len(s):
        m = _TOKEN.match(s, i)
        if not m:                      # lone quote with no closing pair: keep the rest verbatim
            out.append(('word', s[i:])); break
        out.append((m.lastgroup, m.group())); i = m.end()
    return out


def same_tokens(a, b):
    """True when two expressions differ only in whitespace outside string literals."""
    def norm(s):
        return [t for k, t in tokens(s) if k != 'ws']
    return norm(a) == norm(b)


def _parse(toks):
    """Tree of ('call', name, [args]) / ('text', str). Arguments are lists of nodes."""
    pos = 0

    def seq(stop_on_close):
        nonlocal pos
        args = [[]]
        while pos < len(toks):
            k, t = toks[pos]
            if k == 'close':
                if stop_on_close: return args, True
                args[-1].append(('text', ')')); pos += 1; continue
            if k == 'comma' and stop_on_close:
                args.append([]); pos += 1; continue
            if k == 'open':
                pos += 1
                inner, closed = seq(True)
                if closed: pos += 1
                # a '(' directly after a word is a call: attach it to that word
                cur = args[-1]
                if cur and cur[-1][0] == 'text' and cur[-1][1] and re.search(r'[\w$:]$', cur[-1][1]) and cur[-1][2:] == ():
                    name = cur.pop()[1]
                    cur.append(('call', name, inner))
                else:
                    cur.append(('group', '', inner))
                continue
            if k == 'ws':
                cur = args[-1]
                if cur and cur[-1][0] != 'sp': cur.append(('sp', ' '))
                pos += 1; continue
            if k == 'comma':
                args[-1].append(('text', ',')); pos += 1; continue
            args[-1].append(('text', t)); pos += 1
        return args, False
    top, _ = seq(False)
    return top[0]


def _flat(nodes):
    out = []
    for n in nodes:
        if n[0] in ('text', 'sp'): out.append(n[1])
        else:
            inner = ', '.join(_flat(x) for x in n[2])
            out.append('%s(%s)' % (n[1], inner))
    return re.sub(r'\s+', ' ', ''.join(out)).strip()


def _split_bool(nodes):
    """Split a node list at top-level AND / OR / || so each part starts a line. Returns [(prefix, nodes)]."""
    parts = [('', [])]
    for n in nodes:
        if n[0] == 'text' and (n[1].upper() in KEYWORDS_BREAK or n[1] == '||') and parts[-1][1]:
            parts.append((n[1].upper() + ' ', [])); continue
        parts[-1][1].append(n)
    return parts


def _lines(nodes, ind):
    """Lines for nodes at indent level ind; each line already carries its indent."""
    pad = '    ' * ind
    flat = _flat(nodes)
    if len(flat) + 4 * ind <= LINE: return [pad + flat]
    parts = _split_bool(nodes)
    if len(parts) > 1:
        out = []
        for pre, body in parts:
            sub = _lines(body, ind)
            sub[0] = pad + pre + sub[0][len(pad):]
            out.extend(sub)
        return out
    for idx, n in enumerate(nodes):
        if n[0] in ('call', 'group') and len(_flat([n])) > LINE - 6 - 4 * ind:
            head = _flat(nodes[:idx]); tail = _flat(nodes[idx + 1:])
            out = [pad + (head + ' ' if head else '') + (n[1] if n[0] == 'call' else '') + '(']
            for i, arg in enumerate(n[2]):
                sub = _lines(arg, ind + 1)
                if i < len(n[2]) - 1: sub[-1] += ','
                out.extend(sub)
            out.append(pad + ')' + (' ' + tail if tail else ''))
            return out
    return [pad + flat]


def format_expr(s):
    """Return a multi-line layout of s, or s unchanged when it is already short. Never changes tokens."""
    if s is None: return ''
    s = str(s).strip()
    if len(re.sub(r'\s+', ' ', s)) <= LINE: return re.sub(r'\s+', ' ', s)
    try:
        out = chr(10).join(_lines(_parse(tokens(s)), 0))
    except RecursionError:
        return s
    # safety net: if anything about the tokens changed, return the original text
    return out if same_tokens(s, out) else s
