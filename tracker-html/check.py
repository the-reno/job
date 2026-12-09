#!/usr/bin/env python3
"""Static snapshots of the two tracker views for visual comparison (WeasyPrint, no JS)."""
import json, re
from build import companies, positions, applications

src = open("/home/hatch/workspace/tracker-html/Job Applications Tracker - HTML Copy.html").read()
css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
MONTHS = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def dslash(iso):
    if not iso: return ""
    a,b,c = iso.split("-"); return f"{c}/{b}/{a}"
def dmon(iso):
    if not iso: return ""
    a,b,c = iso.split("-"); return f"{c} {MONTHS[int(b)-1]}"
def dlong(iso):
    if not iso: return ""
    a,b,c = iso.split("-"); return f"{c}-{MONTHS[int(b)-1]}-{a}"
def pill(s):
    if not s: return '<span class="muted">Noted</span>'
    return f'<span class="pill {s.replace(" ","")}">{s}</span>'
def esc(t): return (t or "").replace("&","&amp;").replace("<","&lt;")

head = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}
@page {{ size: 1500px 1050px; margin: 0 }}
body {{ width: 1500px }}
</style></head><body>
<div class="topbar"><span class="logo"></span><h1>Job Applications Tracker</h1><span class="snap">HTML snapshot &middot; December 9, 2026 &middot; read-only copy of the tracker</span></div>
"""

# ---- View 1: Applications, MUFG selected ----
a = applications[0]
host = re.sub(r"^https?://", "", a[10]).split("/")[0] if a[10] else ""
rows = ""
for i, x in enumerate(applications):
    rows += f'<tr class="row{" sel" if i==0 else ""}"><td><b>{esc(x[0])}</b></td><td>{esc(x[1])}</td><td>{esc(x[2])}</td><td>{dslash(x[4])}</td><td>{pill(x[7])}</td></tr>'
detail = f"""<h2>{esc(a[0])} &mdash; {esc(a[2])}</h2>
<div class="srow">{pill(a[7])}<span class="sdate">{dmon(a[8])}</span></div>
<div class="small"><span class="muted">Resume: No resume file yet</span></div>
<div class="small" style="margin-top:4px">Posting: <a href="{a[10]}">{host}</a></div>
<div class="dates"><div class="kv"><div class="k">Date found</div><div class="box">{dlong(a[4])}</div></div>
<div class="kv"><div class="k">Published</div><div class="box">{dlong(a[5])}</div></div>
<div class="kv"><div class="k">Deadline</div><div class="box">{dlong(a[6])}</div></div></div>
<div class="grid2"><div class="kv"><div class="k">Location</div><div class="box">{esc(a[3])}</div></div>
<div class="kv"><div class="k">Area</div><div class="box">{esc(a[1])}</div></div></div>
<div class="kv"><div class="k">Salary (as posted, if stated)</div><div class="box">{esc(a[9])}</div></div>
<div class="kv"><div class="k">Next step</div><textarea class="box" rows="3">{esc(a[13])}</textarea></div>
<span class="editlink">&#9656; Edit company, role and links</span>
<div class="actions"><button class="btn">Save changes</button><button class="btn danger">Remove</button></div>"""
view1 = head + f"""
<div class="tabs"><button class="tab active">Applications</button><button class="tab">Daily Check</button></div>
<div class="wrap">
 <div class="toolbar"><input type="text" placeholder="Search company, area, position..."><select><option>All areas</option></select><div class="spacer"></div><button class="btn ghost">Columns</button><button class="btn">Add application</button></div>
 <div class="split"><div class="listpane"><table>
 <thead><tr><th style="width:16%">Company</th><th style="width:15%">Area</th><th>Position</th><th style="width:11%">Date</th><th style="width:13%">Status</th></tr>
 <tr class="frow"><td><select><option>All</option></select></td><td><select><option>All</option></select></td><td></td><td><select><option>All</option></select></td><td><select><option>All</option></select></td></tr></thead>
 <tbody>{rows}</tbody></table></div>
 <div class="detail">{detail}</div></div>
</div></body></html>"""

# ---- View 2: Daily Check, Citi selected ----
comp_html = ""
for c in companies:
    comp_html += f'<div class="comp{" sel" if c["id"]==10 else ""}"><span>{esc(c["name"])}</span><span class="cnt">{c["count"]}</span></div>'
pos = [p for p in positions if p[0] == 10]
prows = ""
for i, x in enumerate(pos):
    prows += f'<tr class="row{" sel" if i==0 else ""}"><td>{esc(x[1])}</td><td><b>{esc(x[2])}</b></td><td>{dslash(x[5])}</td><td>{pill(x[6])}</td></tr>'
p = pos[0]
pdetail = f"""<h3>{esc(p[2])}</h3>
<div class="grid2"><div class="kv"><div class="k">Area</div><div class="box">{esc(p[1])}</div></div>
<div class="kv"><div class="k">Location</div><div class="box">{esc(p[3])}</div></div></div>
<div class="grid2"><div class="kv"><div class="k">Salary</div><div class="box">{esc(p[4])}</div></div>
<div class="kv"><div class="k">Date found</div><div class="box">{dmon(p[5])} {p[5].split("-")[0]}</div></div></div>
<div class="posactions"><a href="{p[7]}">Open posting &#8599;</a><button class="btn">Open in Applications</button><a href="#">Archive</a></div>"""
view2 = head + f"""
<div class="tabs"><button class="tab">Applications</button><button class="tab active">Daily Check</button></div>
<div class="wrap"><div class="dc">
 <div class="companies">{comp_html}</div>
 <div class="dcpanel">
  <h2>Citibank (Citi)<a class="portal" href="https://jobs.citi.com">Portal link &#8599;</a></h2>
  <div class="loginrow">Login <span class="savedpill">Saved</span></div>
  <div class="small muted">8 noted positions &middot; Last checked 09 Dec 2026</div>
  <div class="secthead">&#9656; Notes</div><div class="notesbox small"></div>
  <div class="secthead">&#9662; Positions <span class="cnt">8</span><span class="muted small" style="font-weight:400">All positions: 0 noted, 8 applied</span><span class="right"><a href="#">Hide</a></span></div>
  <div class="poswrap"><div class="postable"><table><thead><tr><th style="width:22%">Area</th><th>Position</th><th style="width:14%">Date</th><th style="width:17%">Status</th></tr></thead><tbody>{prows}</tbody></table></div>
  <div class="posdetail">{pdetail}</div></div>
  <div class="addpos"><div class="secthead" style="margin-top:0">Add a position</div>
  <div class="grid2"><div class="kv"><div class="k">Role title</div><input type="text"></div><div class="kv"><div class="k">Area</div><input type="text" placeholder="e.g. Structuring"></div></div>
  <div class="grid2"><div class="kv"><div class="k">Location</div><input type="text"></div><div class="kv"><div class="k">Salary (as posted, if stated)</div><input type="text" placeholder="e.g. $180,000 - $220,000"></div></div>
  <div class="kv"><div class="k">Date found</div><input type="text" value="09-Dec-2026" style="max-width:300px"></div>
  <div class="kv"><div class="k">Job posting link</div><input type="text" placeholder="https://..."></div>
  <button class="btn">Add position</button></div>
 </div>
</div></div></body></html>"""

open("/home/hatch/workspace/tracker-html/check-apps.html", "w").write(view1)
open("/home/hatch/workspace/tracker-html/check-dc.html", "w").write(view2)
print("check files written")
