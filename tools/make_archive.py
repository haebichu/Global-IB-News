#!/usr/bin/env python3
"""Usage: python3 tools/make_archive.py YYYY-MM-DD
Copies index.html to archive/YYYY-MM-DD.html and rebuilds archive/index.html."""
import sys, re, shutil, glob, os, html

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(root)
if len(sys.argv) > 1:
    d = sys.argv[1]
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", d), "date must be YYYY-MM-DD"
    os.makedirs("archive", exist_ok=True)
    shutil.copyfile("index.html", f"archive/{d}.html")

WD = "월화수목금토일"
import datetime
rows = []
for p in sorted(glob.glob("archive/????-??-??.html"), reverse=True):
    d = os.path.basename(p)[:-5]
    txt = open(p, encoding="utf-8").read()
    n24 = len(re.findall(r'<article(?![^>]*x72)', txt))
    n72 = len(re.findall(r'<article[^>]*x72', txt))
    dt = datetime.date.fromisoformat(d)
    label = f"{dt.year}.{dt.month:02d}.{dt.day:02d} ({WD[dt.weekday()]})"
    if 'id="b24"' in txt:
        cnt = f"24h {n24}건 · 72h {n72}건"
    else:
        cnt = f"직전 3일 {n24 + n72}건"
    rows.append(f'<li><a href="{d}.html">{label}</a><span>{cnt}</span></li>')

page = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BRIEFCAST — 지난 브리핑</title>
<style>
:root{{--bg:#f6f7f9;--card:#fff;--ink:#1a2230;--mute:#667085;--line:#e3e7ee;--accent:#0b6e5c}}
@media (prefers-color-scheme:dark){{:root{{--bg:#10151c;--card:#171e28;--ink:#e8edf4;--mute:#93a0b3;--line:#273142;--accent:#4fd1b5}}}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif}}
.wrap{{max-width:760px;margin:0 auto;padding:20px 16px 48px}}
h1{{margin:0;font-size:13px;letter-spacing:.18em;color:var(--accent)}}
h2{{margin:6px 0 16px;font-size:24px}}
ul{{list-style:none;padding:0;margin:0}}
li{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin-bottom:8px;display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap}}
li a{{color:var(--ink);font-weight:650;text-decoration:none}}
li span{{color:var(--mute);font-size:13px}}
.top{{display:inline-block;margin-bottom:14px;color:var(--accent);font-size:14px}}
</style></head><body><div class="wrap">
<h1>BRIEFCAST</h1><h2>지난 브리핑</h2>
<a class="top" href="../">← 오늘 브리핑으로</a>
<ul>
{chr(10).join(rows)}
</ul></div></body></html>"""
open("archive/index.html", "w", encoding="utf-8").write(page)
print(len(rows), "editions")
