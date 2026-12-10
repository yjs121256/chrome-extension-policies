#!/usr/bin/env python3
"""Build privacy pages for the Chrome extension line.
Usage: python3 build.py <slug> <source.md> "<Extension name>"
Writes <slug>/privacy.html and regenerates index.html from all <slug>/privacy.html folders.
"""
import sys, re, html, pathlib, markdown

ROOT = pathlib.Path(__file__).parent
CSS = """
:root{color-scheme:light dark}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Noto Sans KR",Helvetica,Arial,sans-serif;line-height:1.65;color:#1f2328;background:#fff}
main{max-width:760px;margin:0 auto;padding:40px 20px 64px}
h1{font-size:1.8rem;line-height:1.3;margin:0 0 8px}
h2{font-size:1.2rem;margin:32px 0 8px}
a{color:#0969da}
code{background:#f3f4f6;padding:1px 5px;border-radius:4px;font-size:.92em}
footer{margin-top:48px;padding-top:16px;border-top:1px solid #d0d7de;color:#59636e;font-size:.9rem}
ul.ext li{margin:6px 0}
@media (prefers-color-scheme:dark){body{background:#0d1117;color:#e6edf3}code{background:#21262d}a{color:#4493f8}footer{border-color:#30363d;color:#9198a1}}
"""

def page(title, body, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<style>{CSS}</style>
</head>
<body>
<main>
{body}
<footer>윤주컴퍼니 (Jiseong Yun) · Contact: <a href="mailto:yjs121256@gmail.com">yjs121256@gmail.com</a></footer>
</main>
</body>
</html>
"""

def build_policy(slug, src, name):
    md = pathlib.Path(src).read_text(encoding="utf-8")
    body = markdown.markdown(md, extensions=["extra"])
    out = ROOT / slug / "privacy.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(f"Privacy Policy – {name}", body,
                        f"Privacy policy for the Chrome extension {name}."), encoding="utf-8")
    (ROOT / slug / "PRIVACY_POLICY.md").write_text(md, encoding="utf-8")

def build_index():
    items = []
    for d in sorted(p for p in ROOT.iterdir() if p.is_dir() and (p / "privacy.html").exists()):
        t = re.search(r"<title>(.*?)</title>", (d / "privacy.html").read_text(encoding="utf-8"), re.S)
        name = html.unescape(t.group(1)).replace("Privacy Policy – ", "") if t else d.name
        items.append(f'<li><a href="{d.name}/privacy.html">{html.escape(name)}</a></li>')
    body = "<h1>Chrome extension privacy policies</h1>\n<p>Privacy policies for Chrome extensions published by 윤주컴퍼니 (Jiseong Yun).</p>\n<ul class=\"ext\">\n" + "\n".join(items) + "\n</ul>"
    (ROOT / "index.html").write_text(page("Chrome extension privacy policies", body, "Privacy policies for our Chrome extensions."), encoding="utf-8")

if __name__ == "__main__":
    if len(sys.argv) == 4:
        build_policy(*sys.argv[1:])
    build_index()
    (ROOT / ".nojekyll").write_text("")
