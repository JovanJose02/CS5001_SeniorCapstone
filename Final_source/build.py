"""Builds the final-report PDFs: final_report.pdf (from README.md), notebooks/*_notebook.pdf, essays/*_self_assessment.pdf (filled-in ones) and,
if present, the private assessment. Needs `pip install markdown` and Google Chrome.
Run: python3 Final_source/build.py
Relative links become GitHub links in the PDF so they still work outside the repository."""
import os, re, glob, subprocess, markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
GH = "https://github.com/JovanJose02/CS5001_SeniorCapstone/blob/main/"
CSS = """
@page { size: Letter; margin: 13mm 11mm; }
body { font-family: 'Helvetica Neue', Arial, sans-serif; font-size: 9.4pt; line-height: 1.35; color: #111; }
h1 { font-size: 19pt; margin: 0 0 6px 0; } h2 { font-size: 13.5pt; margin: 18px 0 6px; border-bottom: 1px solid #bbb; padding-bottom: 2px; break-after: avoid; }
h3 { font-size: 11pt; margin: 12px 0 4px; break-after: avoid; } p { margin: 3px 0 7px; } hr { border: 0; border-top: 1px solid #ccc; margin: 10px 0; }
table { border-collapse: collapse; width: 100%; margin: 5px 0 10px; font-size: 7.6pt; line-height: 1.25; }
th { background: #E9EEF5; text-align: left; } th, td { border: 1px solid #9aa; padding: 2px 4px; vertical-align: top; }
tr { break-inside: avoid; } thead { display: table-header-group; }
code { font-family: Menlo, monospace; font-size: 0.86em; background: #F1F1F1; padding: 0 2px; }
img { max-width: 100%; break-inside: avoid; } ul { margin: 3px 0 7px 18px; padding: 0; } a { color: #1a4f9c; text-decoration: none; }
blockquote { margin: 6px 0; padding: 4px 10px; border-left: 3px solid #bbb; color: #333; }
"""

def build(src, out, base_rel):
    text = open(src).read()
    def fix(m):
        label, target = m.group(1), m.group(2)
        if re.match(r"(https?:|#|mailto:)", target) or label.startswith("!"):
            return m.group(0)
        path = os.path.normpath(os.path.join(base_rel, target)).replace("%20", " ")
        return f"{label}({GH}{path.replace(' ', '%20')})"
    text = re.sub(r"(!?\[[^\]]*\])\(([^)\s]+)\)", fix, text)
    body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "toc"])
    html_path = os.path.splitext(out)[0] + ".tmp.html"
    with open(html_path, "w") as f:
        f.write(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
    # images resolve relative to the html file, which sits next to the source
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    f"--print-to-pdf={out}", "file://" + html_path], check=True, capture_output=True)
    os.remove(html_path)
    print("built", os.path.relpath(out, ROOT))

build(os.path.join(ROOT, "README.md"), os.path.join(ROOT, "final_report.pdf"), "")
for nb in glob.glob(os.path.join(ROOT, "notebooks", "*_notebook.md")):
    if "To be completed by" not in open(nb).read():
        build(nb, nb[:-3] + ".pdf", "notebooks")
for es in glob.glob(os.path.join(ROOT, "essays", "*_self_assessment.md")):
    if "To be written by" not in open(es).read():
        build(es, es[:-3] + ".pdf", "essays")
for p in glob.glob(os.path.join(ROOT, "private", "*.md")):
    build(p, p[:-3] + ".pdf", "private")
