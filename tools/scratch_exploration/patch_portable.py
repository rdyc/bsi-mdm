s = open('report_pdf.py', encoding='utf-8').read()
a = s.index("edge = next((p for p in")
b = s.index("print('pdf bytes'")
new = r'''import tempfile, time, shutil, pathlib


def find_browser():
    """Chromium-family browser able to print a PDF headless: env BROWSER_BIN, then Edge / Chrome / Chromium on Windows, macOS, Linux."""
    env = os.environ.get('BROWSER_BIN')
    if env and os.path.exists(env): return env
    fixed = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
             r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
             '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome']
    for p in fixed:
        if os.path.exists(p): return p
    for n in ('microsoft-edge', 'microsoft-edge-stable', 'google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'chrome', 'msedge'):
        p = shutil.which(n)
        if p: return p
    return None


browser = find_browser()
if not browser:
    sys.exit('No Edge / Chrome / Chromium found. Install one, or set BROWSER_BIN to its path. The HTML is at %s (open it and print to PDF).' % out_html)
prof = tempfile.mkdtemp()
cmd = [browser, '--headless=new', '--disable-gpu', '--no-first-run', '--user-data-dir=' + prof, '--no-pdf-header-footer',
       '--print-to-pdf=' + os.path.abspath(OUTPDF), pathlib.Path(out_html).resolve().as_uri()]
if os.name == 'posix' and hasattr(os, 'geteuid') and os.geteuid() == 0:
    cmd.insert(1, '--no-sandbox')          # Chromium refuses to start as root (containers, CI) without this
r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
time.sleep(2)
shutil.rmtree(prof, ignore_errors=True)
if os.path.exists(OUTPDF): os.remove(out_html)
'''
s = s[:a] + new + s[b:]
open('report_pdf.py', 'w', encoding='utf-8').write(s)
print('ok')
