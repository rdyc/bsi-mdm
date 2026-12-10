"""Carbon-aligned style shared by gen_docs.py (Markdown, Excel) and report_pdf.py (PDF).

This follows the public IBM Carbon design system (colour tokens, IBM Plex, sentence-case headings).
It is NOT the internal IBM Consulting brand guideline, which is not public. See AGENTS.md, "Style".
"""
import datetime

# Carbon palette. Hex values taken from carbondesignsystem.com/elements/color/tokens
BLUE_60 = '#0f62fe'; BLUE_10 = '#edf5ff'
RED_60 = '#da1e28'; RED_10 = '#fff1f1'
ORANGE_40 = '#ff832b'; YELLOW_30 = '#f1c21b'; GREEN_50 = '#24a148'
GRAY_10 = '#f4f4f4'; GRAY_20 = '#e0e0e0'; GRAY_30 = '#c6c6c6'; GRAY_50 = '#8d8d8d'; GRAY_60 = '#6f6f6f'; GRAY_70 = '#525252'; GRAY_100 = '#161616'

# One severity scheme for every output. Text labels are always shown, colour is never the only signal.
SEV_ORDER = ['Critical', 'High', 'Medium', 'Low', 'Info']
SEV_COLOR = {'Critical': RED_60, 'High': ORANGE_40, 'Medium': YELLOW_30, 'Low': BLUE_60, 'Info': GRAY_60}
SEV_TEXT = {'Critical': '#ffffff', 'High': GRAY_100, 'Medium': GRAY_100, 'Low': '#ffffff', 'Info': '#ffffff'}   # readable on each fill
SEV_MARK = {'Critical': '[!!]', 'High': '[!]', 'Medium': '[~]', 'Low': '[-]', 'Info': '[i]'}                    # plain-text marker for Markdown

DOC_VERSION = '1.0'
CLASSIFICATION = 'Internal use'


def today():
    return datetime.date.today().isoformat()


def doc_header(doc_id, title, purpose, source, audience='MDM / ETL / data-quality developers and team leads', status='Generated'):
    """Markdown document-control block placed under the H1 of every generated page. No wall of text above it."""
    rows = [('Document', doc_id), ('Version', DOC_VERSION), ('Status', status), ('Generated', today()),
            ('Source', source), ('Audience', audience), ('Classification', CLASSIFICATION)]
    out = ['# %s\n' % title, '> %s\n' % purpose, '| Field | Value |', '|---|---|']
    out += ['| %s | %s |' % (k, v) for k, v in rows]
    return '\n'.join(out) + '\n'


def footer(doc_id):
    return ('\n---\n_%s | v%s | %s | Generated from the Informatica export by `run_all.py`. Static analysis only; nothing was run against a database or a domain. '
            'Edit the scripts in `tools/`, not this file._\n' % (doc_id, DOC_VERSION, CLASSIFICATION))


def callout(kind, text):
    """Markdown callout. GitHub and VS Code render the [!NOTE] style; other viewers show it as a quote with a bold label."""
    label = {'note': 'NOTE', 'warning': 'WARNING', 'important': 'IMPORTANT', 'tip': 'TIP'}[kind]
    return '> [!%s]\n> %s\n' % (label, text.replace('\n', '\n> '))


def sev_label(sev):
    return '%s **%s**' % (SEV_MARK.get(sev, ''), sev)


def toc(items):
    """items: list of (anchor_text, title). Anchors use the GitHub rule: lowercase, spaces to dashes, punctuation removed."""
    import re
    def anchor(t): return re.sub(r'[^\w\- ]', '', t.lower()).strip().replace(' ', '-')
    return '**Contents**\n\n' + '\n'.join('%d. [%s](#%s)' % (i + 1, t, anchor(t)) for i, (_, t) in enumerate(items)) + '\n'


# ---------------------------------------------------------------- PDF / HTML
FONT_SANS = "'IBM Plex Sans', 'Segoe UI', Arial, sans-serif"
FONT_MONO = "'IBM Plex Mono', Consolas, 'Courier New', monospace"


def pdf_css(footer_text):
    return """
@page { size: A4; margin: 20mm 16mm 20mm 16mm;
  @bottom-left { content: "%(foot)s"; font-family: %(sans)s; font-size: 8pt; color:%(g60)s; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font-family: %(sans)s; font-size: 8pt; color:%(g60)s; } }
body { font-family: %(sans)s; font-weight: 400; font-size: 9.5pt; color:%(g100)s; line-height:1.45; }
h1 { font-size: 26pt; font-weight: 300; margin: 0 0 6px; color:%(g100)s; letter-spacing: -0.2px; }
h2 { font-size: 14pt; font-weight: 600; color:%(g100)s; border-top: 3px solid %(b60)s; padding-top:6px; margin-top:22px; page-break-after: avoid; }
h3 { font-size: 10.5pt; font-weight: 600; margin: 0; }
.sub { color:%(g70)s; font-size: 12pt; font-weight: 300; margin-bottom: 16px; }
table { border-collapse: collapse; width:100%%; margin: 6px 0 10px; }
th, td { border:0; border-bottom:1px solid %(g30)s; padding:4px 8px; vertical-align: top; text-align:left; font-size: 8.8pt; }
th { background:%(g20)s; font-weight:600; border-bottom: 1px solid %(g50)s; }
tbody tr:nth-child(even) td, tr:nth-child(even) td { background:%(g10)s; }
.kv th { width: 26%%; } tr { page-break-inside: avoid; }
.chip { color:#fff; padding:1px 7px; font-size:8pt; font-weight:600; white-space:nowrap; border-radius: 10px; }
.bar { height: 11px; background:%(b60)s; display:inline-block; vertical-align:middle; }
.f { border:1px solid %(g30)s; border-left:4px solid %(g50)s; padding:7px 10px; margin:8px 0; page-break-inside: avoid; background:#fff; }
.f .meta { color:%(g70)s; font-size:8.3pt; margin:2px 0 4px; } .f p { margin: 3px 0; } .lbl { font-weight:600; color:%(g100)s; }
.cover { margin-top: 70px; border-left: 6px solid %(b60)s; padding-left: 18px; }
.note { background:%(b10)s; border-left:4px solid %(b60)s; padding:7px 10px; margin:8px 0; }
.small { font-size: 8.3pt; color:%(g70)s; }
code { font-family: %(mono)s; font-size: 8.4pt; background:%(g10)s; padding:0 3px; }
td:first-child { white-space: nowrap; }
.pb { page-break-before: always; } .blank { height: 14px; }
""" % {'foot': footer_text, 'sans': FONT_SANS, 'mono': FONT_MONO, 'g10': GRAY_10, 'g20': GRAY_20, 'g30': GRAY_30, 'g50': GRAY_50,
       'g60': GRAY_60, 'g70': GRAY_70, 'g100': GRAY_100, 'b60': BLUE_60, 'b10': BLUE_10}
