#!/usr/bin/env python3
"""Make the anonymized demo page run like the original tracker: wire the
existing buttons to a browser-local store (localStorage) seeded from the
embedded demo data. Static hosting, so changes persist per browser."""
import os

P = os.path.expanduser("~/workspace/tracker-anon/Job Applications Tracker - HTML Copy (Anonymized).html")
h = open(P, encoding="utf-8").read()
orig_len = len(h)

def rep(old, new, n=1):
    global h
    c = h.count(old)
    assert c == n, f"anchor hit {c}x (expected {n}): {old[:70]!r}"
    h = h.replace(old, new)

# 1) DATA becomes mutable and persistent
rep("const DATA = ",
    'let DATA = (function(){ try{ const s = localStorage.getItem("jt-demo-v1"); if(s){ return JSON.parse(s); } }catch(e){} return ')
rep(";\nconst MONTHS",
    '})();\nfunction saveData(){ try{ localStorage.setItem("jt-demo-v1", JSON.stringify(DATA)); }catch(e){} }\n'
    'function todayISO(){ return new Date().toISOString().slice(0,10); }\n'
    'const STATUSES = ["Found","Resume Tailored","Application Prepared","Ready to Submit","Submitted","Interview","Closed"];\n'
    'function saveApp(){ const a = DATA.applications[selApp]; if(!a) return; const ns = document.getElementById("ns-text"); if(ns) a[13] = ns.value; '
    'const st = document.getElementById("st-sel"); if(st && st.value !== a[7]){ a[7] = st.value; a[8] = todayISO(); } saveData(); renderApps(); }\n'
    'function removeApp(){ const a = DATA.applications[selApp]; if(!a) return; if(!confirm("Remove this application?")) return; '
    'DATA.applications.splice(selApp, 1); selApp = 0; saveData(); renderApps(); }\n'
    'function posList(){ return DATA.positions.filter(p=>p[0]===selCompany); }\n'
    'function addAppFromPos(){ const p = posList()[selPos]; if(!p) return; const c = DATA.companies.find(x=>x.id===selCompany); '
    'DATA.applications.unshift([c.name, p[1]||"", p[2], p[3], p[5], "", "", "Found", todayISO(), p[4], p[7], "", "", ""]); '
    'p[6] = "Found"; saveData(); selApp = 0; showView("apps"); renderApps(); renderCompanies(); renderCompany(); }\n'
    'function openInApps(){ const p = posList()[selPos]; if(!p) return; let i = DATA.applications.findIndex(a=>a[10]===p[7]); '
    'if(i<0) i = DATA.applications.findIndex(a=>a[2]===p[2]); if(i<0) return; selApp = i; showView("apps"); renderApps(); }\n'
    'function archivePos(){ const list = posList(); const p = list[selPos]; if(!p) return; const gi = DATA.positions.indexOf(p); '
    'if(gi>=0) DATA.positions.splice(gi, 1); if(selPos>0) selPos--; saveData(); renderCompanies(); renderCompany(); }\n'
    'function addPos(){ const t = document.getElementById("ap-title").value.trim(); if(!t){ alert("Give the position a title first."); return; } '
    'let iso = todayISO(); const dv = document.getElementById("ap-date").value.trim(); const m = dv.match(/^(\\d{1,2})-([A-Za-z]{3})-(\\d{4})$/); '
    'if(m){ const mi = MONTHS.indexOf(m[2]); if(mi>=0) iso = m[3]+"-"+String(mi+1).padStart(2,"0")+"-"+m[1].padStart(2,"0"); } '
    'DATA.positions.unshift([selCompany, document.getElementById("ap-area").value.trim(), t, document.getElementById("ap-loc").value.trim(), '
    'document.getElementById("ap-sal").value.trim(), iso, null, document.getElementById("ap-url").value.trim()]); '
    'selPos = 0; saveData(); renderCompanies(); renderCompany(); }\n'
    'function saveNotes(v){ const c = DATA.companies.find(x=>x.id===selCompany); if(c){ c.notes = v; saveData(); } }\n'
    "const MONTHS")

# 1b) Default selected company must exist in the trimmed demo data
rep("let selCompany = 10, selPos = 0;",
    "let selCompany = (DATA.companies[0] ? DATA.companies[0].id : 0), selPos = 0;")

# 2) Application detail: status select, textarea id, wired buttons
rep("'<div class=\"srow\">'+pill(a[7])+'<span class=\"sdate\">'+dmon(a[8])+\"</span></div>\"+",
    "'<div class=\"srow\">'+pill(a[7])+'<span class=\"sdate\">'+dmon(a[8])+'</span>'+\n"
    "   '<select id=\"st-sel\" style=\"margin-left:10px\">'+STATUSES.map(s=>'<option'+(s===a[7]?\" selected\":\"\")+'>'+s+'</option>').join(\"\")+'</select></div>'+")
rep("'<div class=\"kv\"><div class=\"k\">Next step</div><textarea class=\"box\" rows=\"3\">'+esc(a[13])+\"</textarea></div>\"+",
    "'<div class=\"kv\"><div class=\"k\">Next step</div><textarea id=\"ns-text\" class=\"box\" rows=\"3\">'+esc(a[13])+\"</textarea></div>\"+")
rep("'<div class=\"actions\"><button class=\"btn\">Save changes</button><button class=\"btn danger\">Remove</button></div>';",
    "'<div class=\"actions\"><button class=\"btn\" onclick=\"saveApp()\">Save changes</button><button class=\"btn danger\" onclick=\"removeApp()\">Remove</button></div>';")

# 3) Daily Check: live counts, editable notes, wired position actions and add form
rep("'</span><span class=\"cnt\">'+c.count+\"</span></div>\").join(\"\");",
    "'</span><span class=\"cnt\">'+DATA.positions.filter(p=>p[0]===c.id).length+\"</span></div>\").join(\"\");")
rep("'<div class=\"secthead\">&#9656; Notes</div><div class=\"notesbox small\">'+esc(c.notes||\"\")+\"</div>\"+",
    "'<div class=\"secthead\">&#9656; Notes</div><textarea class=\"notesbox small\" rows=\"2\" onchange=\"saveNotes(this.value)\">'+esc(c.notes||\"\")+\"</textarea>\"+")
rep("(p[6]? '<button class=\"btn\">Open in Applications</button>' : '<button class=\"btn\">Add application</button>')+'<a href=\"#\" onclick=\"return false\">Archive</a>",
    "(p[6]? '<button class=\"btn\" onclick=\"openInApps()\">Open in Applications</button>' : '<button class=\"btn\" onclick=\"addAppFromPos()\">Add application</button>')+'<a href=\"#\" onclick=\"archivePos();return false\">Archive</a>")
rep("'<div class=\"grid2\"><div class=\"kv\"><div class=\"k\">Role title</div><input type=\"text\"></div><div class=\"kv\"><div class=\"k\">Area</div><input type=\"text\" placeholder=\"e.g. Structuring\"></div></div>'+",
    "'<div class=\"grid2\"><div class=\"kv\"><div class=\"k\">Role title</div><input id=\"ap-title\" type=\"text\"></div><div class=\"kv\"><div class=\"k\">Area</div><input id=\"ap-area\" type=\"text\" placeholder=\"e.g. Structuring\"></div></div>'+")
rep("'<div class=\"grid2\"><div class=\"kv\"><div class=\"k\">Location</div><input type=\"text\"></div><div class=\"kv\"><div class=\"k\">Salary (as posted, if stated)</div><input type=\"text\" placeholder=\"e.g. $100 - $100\"></div></div>'+",
    "'<div class=\"grid2\"><div class=\"kv\"><div class=\"k\">Location</div><input id=\"ap-loc\" type=\"text\"></div><div class=\"kv\"><div class=\"k\">Salary (as posted, if stated)</div><input id=\"ap-sal\" type=\"text\" placeholder=\"e.g. $100 - $100\"></div></div>'+")
rep("'<div class=\"kv\"><div class=\"k\">Date found</div><input type=\"text\" value=\"09-Dec-2026\" style=\"max-width:300px\"></div>'+",
    "'<div class=\"kv\"><div class=\"k\">Date found</div><input id=\"ap-date\" type=\"text\" value=\"09-Dec-2026\" style=\"max-width:300px\"></div>'+")
rep("'<div class=\"kv\"><div class=\"k\">Job posting link</div><input type=\"text\" placeholder=\"https://...\"></div>'+",
    "'<div class=\"kv\"><div class=\"k\">Job posting link</div><input id=\"ap-url\" type=\"text\" placeholder=\"https://...\"></div>'+")
rep("'<button class=\"btn\">Add position</button></div>';",
    "'<button class=\"btn\" onclick=\"addPos()\">Add position</button></div>';")

# 4) Header note: no longer read-only, plus a reset control
rep("snapshot &middot; December 9, 2026 &middot; read-only copy of the tracker</span>",
    "Interactive demo &middot; changes save in this browser</span>"
    "<button class=\"btn\" style=\"margin-left:12px\" onclick=\"if(confirm('Reset the demo to its original data?')){localStorage.removeItem('jt-demo-v1');location.reload();}\">Reset demo</button>")

open(P, "w", encoding="utf-8").write(h)
print("patched OK, bytes:", orig_len, "->", len(h))
