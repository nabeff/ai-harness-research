#!/usr/bin/env python3
"""Self-contained MD -> single beautiful HTML. No external deps."""
import html, re, os

FILES = [
    ("00-VISION.md", "✨ The Vision"),
    ("01-what-is-an-ai-harness.md", "🧩 What Is a Harness"),
    ("07-the-autonomous-pipeline.md", "🚀 The Pipeline"),
    ("08-ai-review-and-auto-merge.md", "🤖 Review &amp; Auto-Merge"),
    ("09-self-healing-bugs.md", "🩹 Self-Healing Bugs"),
    ("03-guardrails-anti-bug.md", "🛡️ Guardrails"),
    ("02-real-examples-and-repos.md", "📦 Real Examples"),
    ("04-context-sharing.md", "🗂️ Context Sharing"),
    ("05-proposed-pipeline.md", "🏗️ The Rollout"),
    ("06-sources.md", "📎 Sources"),
]
BASE = os.path.dirname(os.path.abspath(__file__))

def inline(t):
    # escape first
    t = html.escape(t)
    # inline code
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    # bold
    t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
    # links [text](url)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    return t

def render(md, anchor):
    out = []
    lines = md.split('\n')
    i = 0
    in_code = False
    code_buf = []
    while i < len(lines):
        line = lines[i]
        # code fence
        if line.strip().startswith('```'):
            if not in_code:
                in_code = True; code_buf = []
            else:
                in_code = False
                out.append('<pre><code>' + html.escape('\n'.join(code_buf)) + '</code></pre>')
            i += 1; continue
        if in_code:
            code_buf.append(line); i += 1; continue
        # horizontal rule
        if re.match(r'^---+\s*$', line):
            out.append('<hr>'); i += 1; continue
        # headings
        m = re.match(r'^(#{1,6})\s+(.*)$', line)
        if m:
            lvl = len(m.group(1))
            txt = inline(m.group(2))
            hid = ''
            if lvl == 1:
                hid = f' id="{anchor}"'
            out.append(f'<h{lvl}{hid}>{txt}</h{lvl}>')
            i += 1; continue
        # blockquote (possibly multi-line)
        if line.startswith('>'):
            buf = []
            while i < len(lines) and lines[i].startswith('>'):
                buf.append(re.sub(r'^>\s?', '', lines[i])); i += 1
            out.append('<blockquote>' + render('\n'.join(buf), '') + '</blockquote>')
            continue
        # table
        if '|' in line and i+1 < len(lines) and re.match(r'^\s*\|?[\s:|-]+\|?\s*$', lines[i+1]) and '|' in lines[i+1]:
            header = [c.strip() for c in line.strip().strip('|').split('|')]
            i += 2
            rows = []
            while i < len(lines) and '|' in lines[i] and lines[i].strip():
                rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')])
                i += 1
            th = ''.join(f'<th>{inline(c)}</th>' for c in header)
            body = ''
            for r in rows:
                body += '<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>'
            out.append(f'<table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>')
            continue
        # list (unordered / ordered)
        m = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', line)
        if m:
            ordered = bool(re.match(r'\d+\.', m.group(2)))
            tag = 'ol' if ordered else 'ul'
            items = []
            while i < len(lines):
                mm = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', lines[i])
                if not mm: break
                items.append(f'<li>{inline(mm.group(3))}</li>')
                i += 1
            out.append(f'<{tag}>' + ''.join(items) + f'</{tag}>')
            continue
        # blank
        if not line.strip():
            i += 1; continue
        # paragraph
        buf = [line]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,6}\s|>|\s*[-*]\s|\s*\d+\.\s|```|---+\s*$)', lines[i]) and '|' not in lines[i]:
            buf.append(lines[i]); i += 1
        out.append('<p>' + inline(' '.join(buf)) + '</p>')
    return '\n'.join(out)

sections = []
toc = []
for idx, (fn, title) in enumerate(FILES):
    path = os.path.join(BASE, fn)
    if not os.path.exists(path): continue
    with open(path) as f: md = f.read()
    anchor = f'sec{idx}'
    toc.append(f'<a href="#{anchor}" data-target="{anchor}">{html.escape(title)}</a>')
    sections.append(f'<section id="wrap-{anchor}" data-anchor="{anchor}">{render(md, anchor)}</section>')

CSS = """
:root{--bg:#0d1117;--panel:#161b22;--fg:#e6edf3;--muted:#8b949e;--accent:#7c8cff;--accent2:#38d39f;--border:#30363d;--code:#1e2530;--warn:#f7b955;}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif;background:var(--bg);color:var(--fg);line-height:1.65;font-size:16px}
#sidebar{position:fixed;top:0;left:0;width:280px;height:100vh;overflow-y:auto;background:var(--panel);border-right:1px solid var(--border);padding:28px 18px}
#sidebar h2{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin:0 0 18px 6px}
#sidebar a{display:block;padding:10px 14px;margin:3px 0;border-radius:9px;color:var(--fg);text-decoration:none;font-size:14.5px;font-weight:500;transition:.15s;border:1px solid transparent}
#sidebar a:hover{background:#1f2733}
#sidebar a.active{background:linear-gradient(90deg,rgba(124,140,255,.22),rgba(56,211,159,.12));border-color:var(--accent);color:#fff}
#main{margin-left:280px;max-width:920px;padding:56px 64px 120px}
section{border-bottom:1px dashed var(--border);padding-bottom:40px;margin-bottom:40px}
section:last-child{border-bottom:none}
h1{font-size:34px;font-weight:800;line-height:1.2;margin:10px 0 22px;background:linear-gradient(90deg,#a6b1ff,#38d39f);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
h2{font-size:24px;font-weight:700;margin:38px 0 14px;padding-top:6px}
h3{font-size:18.5px;font-weight:700;margin:28px 0 10px;color:#cdd6ff}
h4{font-size:15px;font-weight:700;margin:20px 0 8px;color:var(--muted);text-transform:uppercase;letter-spacing:.05em}
p{margin:12px 0}
a{color:var(--accent);text-decoration:none;border-bottom:1px solid rgba(124,140,255,.35)}
a:hover{color:#a6b1ff;border-bottom-color:var(--accent)}
strong{color:#fff;font-weight:700}
code{background:var(--code);color:#9fe8c9;padding:2px 7px;border-radius:6px;font-family:"SF Mono",ui-monospace,Menlo,Consolas,monospace;font-size:13.5px}
pre{background:var(--code);border:1px solid var(--border);border-radius:12px;padding:18px 20px;overflow-x:auto;margin:18px 0;box-shadow:0 4px 20px rgba(0,0,0,.25)}
pre code{background:none;color:#c9d5e5;padding:0;font-size:13px;line-height:1.55}
blockquote{border-left:4px solid var(--accent);background:linear-gradient(90deg,rgba(124,140,255,.10),transparent);margin:18px 0;padding:6px 20px;border-radius:0 10px 10px 0;color:#dbe4f0}
blockquote p{margin:8px 0}
table{border-collapse:collapse;width:100%;margin:20px 0;font-size:14.5px;border-radius:12px;overflow:hidden;box-shadow:0 2px 16px rgba(0,0,0,.2)}
th{background:#20283a;color:#fff;text-align:left;padding:12px 15px;font-weight:700;border-bottom:2px solid var(--accent)}
td{padding:11px 15px;border-bottom:1px solid var(--border);vertical-align:top}
tr:nth-child(even) td{background:rgba(255,255,255,.02)}
tr:hover td{background:rgba(124,140,255,.06)}
ul,ol{margin:12px 0;padding-left:26px}
li{margin:6px 0}
hr{border:none;border-top:1px solid var(--border);margin:30px 0}
.hero{background:linear-gradient(135deg,rgba(124,140,255,.15),rgba(56,211,159,.08));border:1px solid var(--border);border-radius:16px;padding:8px 26px 20px;margin-bottom:30px}
@media print{#sidebar{display:none}#main{margin:0;max-width:none;padding:20px}body{background:#fff;color:#111}h1{-webkit-text-fill-color:#3340cc}section{page-break-inside:avoid}}
@media(max-width:820px){#sidebar{position:static;width:100%;height:auto}#main{margin:0;padding:28px 20px}}
"""

JS = """
const links=[...document.querySelectorAll('#sidebar a')];
const secs=[...document.querySelectorAll('section')];
const obs=new IntersectionObserver((es)=>{es.forEach(e=>{if(e.isIntersecting){const a=e.target.dataset.anchor;links.forEach(l=>l.classList.toggle('active',l.dataset.target===a));}});},{rootMargin:'-20% 0px -70% 0px'});
secs.forEach(s=>obs.observe(s));
"""

htmlout = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Harness — Research Pack</title>
<style>{CSS}</style></head>
<body>
<nav id="sidebar"><h2>AI Harness</h2>{''.join(toc)}</nav>
<main id="main">{''.join(sections)}</main>
<script>{JS}</script>
</body></html>"""

with open(os.path.join(BASE, 'index.html'), 'w') as f:
    f.write(htmlout)
print("Wrote index.html", len(htmlout), "bytes")
