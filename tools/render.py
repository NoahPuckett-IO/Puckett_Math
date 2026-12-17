"""Render Markdown write-ups to PDF in the house style.

House style: Newsreader, black text on white, and only three kinds of
emphasis (size, italics, bold). Math is typeset with KaTeX.

Usage:
    python tools/render.py FILE.md [FILE2.md ...]     # writes FILE.pdf next to each
    python tools/render.py --all                      # every write-up in the repo

Requires Microsoft Edge or Google Chrome (headless printing). Fonts and
the renderers are loaded from public CDNs at print time.
"""
import html, json, os, pathlib, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
BROWSERS = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "/usr/bin/google-chrome", "/usr/bin/chromium",
]

CSS = """
@page { size: Letter; margin: 1in 1.1in; }
html { color: #000; background: #fff; }
body { font-family: 'Newsreader', Georgia, serif; font-size: 12pt; line-height: 1.55;
       font-optical-sizing: auto; max-width: 6.3in; margin: 0 auto; }
h1 { font-size: 23pt; font-weight: 600; line-height: 1.2; margin: 0 0 .5em; }
h2 { font-size: 16pt; font-weight: 600; margin: 1.6em 0 .4em; }
h3 { font-size: 13pt; font-weight: 600; font-style: italic; margin: 1.3em 0 .3em; }
p, li { margin: 0 0 .75em; }
a { color: #000; text-decoration: underline; text-decoration-thickness: .5px; }
code { font-family: 'Newsreader', serif; font-style: italic; }
pre { font-family: 'Newsreader', serif; white-space: pre-wrap; }
blockquote { margin: 1em 0; padding: 0 0 0 1.2em; font-style: italic; border: 0; }
table { border-collapse: collapse; margin: 1em 0; font-size: 11pt; }
th, td { padding: .25em .7em; text-align: left; vertical-align: top; border: 0; }
th { font-weight: 600; }
hr { border: 0; text-align: center; margin: 1.5em 0; }
hr:after { content: "*  *  *"; }
.katex { font-size: 1.05em; color: #000; }
.katex-display { margin: .9em 0; }
"""

TEMPLATE = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400;1,6..72,600&display=block">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<style>{css}</style></head><body><main id="doc"></main>
<script>
const src = {src};
// Protect math from the Markdown parser, then typeset it with KaTeX.
const math = [];
const keep = (tex, display) => {{ math.push([tex, display]); return '\\u0000' + (math.length - 1) + '\\u0000'; }};
let s = src.replace(/\\$\\$([\\s\\S]+?)\\$\\$/g, (_, t) => keep(t, true))
           .replace(/(^|[^\\\\$])\\$([^$\\n]+?)\\$/g, (_, pre, t) => pre + keep(t, false));
let out = marked.parse(s);
out = out.replace(/\\u0000(\\d+)\\u0000/g, (_, i) => {{
  const [tex, display] = math[+i];
  try {{ return katex.renderToString(tex, {{displayMode: display, throwOnError: false}}); }}
  catch (e) {{ return tex; }}
}});
document.getElementById('doc').innerHTML = out;
document.fonts.ready.then(() => document.body.setAttribute('data-ready', '1'));
</script></body></html>"""


def browser():
    for b in BROWSERS:
        if os.path.exists(b):
            return b
    sys.exit("No Edge or Chrome found.")


def render(md_path: pathlib.Path) -> pathlib.Path:
    text = md_path.read_text(encoding="utf-8")
    title = next((l.lstrip("# ").strip() for l in text.splitlines() if l.startswith("# ")), md_path.stem)
    page = TEMPLATE.format(title=html.escape(title), css=CSS, src=json.dumps(text))
    pdf = md_path.with_suffix(".pdf")
    with tempfile.TemporaryDirectory() as tmp:
        h = pathlib.Path(tmp) / "page.html"
        h.write_text(page, encoding="utf-8")
        before = pdf.stat().st_mtime if pdf.exists() else None
        for i, b in enumerate(x for x in BROWSERS if os.path.exists(x)):
            subprocess.run([b, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                            "--virtual-time-budget=15000", f"--user-data-dir={tmp}/profile{i}",
                            f"--print-to-pdf={pdf}", h.as_uri()],
                           capture_output=True, timeout=120)
            if pdf.exists() and pdf.stat().st_mtime != before:
                return pdf
    sys.exit(f"No browser wrote {pdf}.")


def all_writeups():
    skip = {".git", "node_modules", "lean"}
    for p in sorted(ROOT.rglob("*.md")):
        if not skip.intersection(p.relative_to(ROOT).parts):
            yield p


if __name__ == "__main__":
    targets = list(all_writeups()) if sys.argv[1:] == ["--all"] else [pathlib.Path(a).resolve() for a in sys.argv[1:]]
    for t in targets:
        print(render(t))
