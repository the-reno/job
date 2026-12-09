#!/usr/bin/env python3
"""Build a standalone HTML replica of the Job Applications Tracker.

Data comes from the Google Sheet "Job Applications Database" (the database
of record), via the JSON exports in this folder, instead of hardcoded lists.
Refresh the exports from the live Sheet first, then run:

    python3 build.py

Exports are read with the Sheets helper (read-only):
    hatch_gws_cli sheets +read --spreadsheet 1HYUj7d_6mEUs6N0Wm_7FaAHN_g2ZfXWdN_fQLJDFXfw \\
        --range "Applications!A1:O1000"   -> sheet-Applications.json
        --range "Companies!A1:O1000"      -> sheet-Companies.json
        --range "'Daily Check'!A1:J1000"  -> sheet-DailyCheck.json

How the three tabs merge into the tracker:
- Companies: name, careers listing URL, login status, notes, last checked.
  The position count is recomputed from the merged positions (the Sheet's
  own count column goes stale, e.g. Deutsche Bank said 5, it has 8).
- Applications: the 14 fields of an application row, dates DD/MM/YYYY.
  Display order is newest first (date found desc, then Sheet ID desc).
- Daily Check: noted positions. Rows come in two shapes: the plain
  6-column shape (Company, Position, Location, Salary, Posting URL,
  Date Added) and a 10-column shape used for Natixis (Company, Area,
  Position, Location, Salary, Date Added, ..., Posting URL, Notes).
  Rows with no title or URL (stray fragments) are skipped and reported.
- Positions shown in Daily Check are the union of Daily Check rows and
  applications. A Daily Check row matched to an application (by posting
  URL) takes its area and status from the application. Applications with
  no Daily Check row (e.g. Goldman, Morgan Stanley, First Citizens,
  Standard Chartered, SMBC Risk, Mizuho DRS) are appended as positions.
  Applications whose company is not on the Companies tab (Michael Page,
  a recruiter) appear only in Applications, not in Daily Check.
- tracker-overrides.json holds rows that live only in the tracker so far:
  the two "Found" applications and the Vanguard noted position. Add them
  to the Sheet and delete them here.

Known Sheet-vs-tracker conflicts, printed by every build (fix in the
Sheet, not here):
- Daily Check salaries for four Citi roles are the precise posted ranges
  (e.g. Brazil Lead $175,840-$263,760); the Applications tab standardises
  them to $170,000-$300,000. Positions show the Daily Check figure.
- The Deutsche Bank application URL in the Sheet carries a LinkedIn
  tracking fragment (?test.html?kid=linkedinjobwrap); it is stripped here.
- Company notes in the Sheet are shorter than the tracker's old wording.
"""
import json
import os
import re
from urllib.parse import unquote, urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
# Application company names that differ from the Companies tab name.
# (Anonymized: real alias was {"Citi": "Citibank (Citi)"}; the short
# "Northbridge" in Applications must map to "Northbridge Bank" in
# Companies, or those applications never become Daily Check positions.)
COMPANY_ALIASES = {"Northbridge": "Northbridge Bank"}

REPORT = []


def load_json(name):
    with open(os.path.join(HERE, name)) as f:
        return json.load(f)


def cell(row, i):
    return row[i] if i < len(row) else ""


def dmy_to_iso(s):
    s = (s or "").strip()
    if not s:
        return ""
    d, m, y = s.split("/")
    return "%s-%s-%s" % (y, m, d)


def iso_to_dmon(iso):
    if not iso:
        return ""
    y, m, d = iso.split("-")
    return "%s %s %s" % (d, MONTHS[int(m) - 1], y)


def clean_url(u):
    """Strip a LinkedIn tracking fragment from a posting URL; otherwise
    leave the URL exactly as the Sheet has it (no unquoting)."""
    return re.sub(r"/\?test\.html[^#]*?linkedinjobwrap", "/",
                  (u or "").strip())


def norm_url(u):
    p = urlparse(clean_url(u))
    # Deutsche Bank puts the job id in the # fragment; keep it, drop the
    # query (e.g. First Citizens ?lang=en-us) so the same job still matches.
    frag = ("#" + p.fragment) if p.fragment else ""
    return (p.netloc + p.path).rstrip("/").lower() + frag


# ---------- Companies (Sheet order -> alphabetical display order) ----------
comp_rows = load_json("sheet-Companies.json")["values"][1:]
companies = []
for r in comp_rows:
    if not cell(r, 0):
        continue
    companies.append({
        "name": cell(r, 0),
        "url": cell(r, 1),
        "login": cell(r, 2),
        "notes": cell(r, 3),
        "last_checked": iso_to_dmon(dmy_to_iso(cell(r, 5))),
        "count": 0,
    })
companies.sort(key=lambda c: c["name"].lower())
for i, c in enumerate(companies, 1):
    c["id"] = i
name_to_id = {c["name"]: c["id"] for c in companies}

# ---------- Applications ----------
app_rows = load_json("sheet-Applications.json")["values"][1:]
raw_apps = []  # (sheet_id, [company, area, role, location, date_found,
               #  published, deadline, status, status_date, salary,
               #  posting_url, resume_file, resume_url, next_step])
for r in app_rows:
    if not cell(r, 1):
        continue
    try:
        sid = int(cell(r, 0))
    except ValueError:
        sid = 0
    raw_apps.append((sid, [
        cell(r, 1), cell(r, 2), cell(r, 3), cell(r, 4),
        dmy_to_iso(cell(r, 5)), dmy_to_iso(cell(r, 6)), dmy_to_iso(cell(r, 7)),
        cell(r, 8), dmy_to_iso(cell(r, 9)), cell(r, 10),
        clean_url(cell(r, 11)), cell(r, 12), cell(r, 13), cell(r, 14),
    ]))

# Areas the Daily Check tab does not carry (6-col rows have no Area
# column); keyed by posting URL. Fix by adding an Area column to the
# Sheet one day, then delete this.
AREA_OVERRIDES = {}
_over = load_json("tracker-overrides.json")
for _u, _a in _over.get("areas", {}).items():
    AREA_OVERRIDES[norm_url(_u)] = _a

# ---------- Tracker-only rows (not in the Sheet yet) ----------
overrides = load_json("tracker-overrides.json")
for row in overrides.get("applications", []):
    sid = 100 + len(raw_apps)
    raw_apps.append((sid, [
        row[0], row[1], row[2], row[3],
        row[4], row[5], row[6], row[7], row[8], row[9],
        clean_url(row[10]), row[11], row[12], row[13],
    ]))
    REPORT.append("override application (not in Sheet Applications tab): "
                  "%s - %s [%s]" % (row[0], row[2], row[7]))
# Newest first: date found desc, then Sheet ID desc (reproduces the
# tracker's established order).
raw_apps.sort(key=lambda t: (t[1][4], t[0]), reverse=True)
applications = [row for _, row in raw_apps]

app_by_url = {}
for a in applications:
    if a[10]:
        app_by_url.setdefault(norm_url(a[10]), a)

# ---------- Positions: Daily Check rows + applications without one ----------
dc_rows = load_json("sheet-DailyCheck.json")["values"][1:]
positions = []
seen_urls = set()
for r in dc_rows:
    if len(r) >= 10 and cell(r, 8):
        company, area, title = cell(r, 0), cell(r, 1), cell(r, 2)
        loc, salary, date, url = cell(r, 3), cell(r, 4), cell(r, 5), cell(r, 8)
    elif len(r) >= 6 and cell(r, 0):
        company, area, title = cell(r, 0), "", cell(r, 1)
        loc, salary, date, url = cell(r, 2), cell(r, 3), cell(r, 5), cell(r, 4)
    else:
        REPORT.append("skipped Daily Check fragment row (no title/URL): %r" % (r,))
        continue
    if not company or not title or not url:
        REPORT.append("skipped Daily Check fragment row (no title/URL in "
                      "columns A-F): %r" % (r,))
        continue
    cid = name_to_id.get(company)
    if cid is None:
        REPORT.append("skipped Daily Check row, unknown company %r: %s" % (company, title))
        continue
    app = app_by_url.get(norm_url(url))
    status = app[7] if app else None
    if app and app[1]:
        area = app[1]
    if not area and norm_url(url) in AREA_OVERRIDES:
        area = AREA_OVERRIDES[norm_url(url)]
        REPORT.append("area from tracker overrides (Daily Check has no Area "
                      "column): %s - %s -> %s" % (company, title, area))
    def norm_salary(x):
        return re.sub(r"\s*-\s*", " to ", (x or "").strip())
    if app and norm_salary(app[9]) != norm_salary(salary):
        REPORT.append("salary differs, Sheet Applications vs Daily Check: "
                      "%s - %s (Applications %s, Daily Check %s; showing Daily Check)"
                      % (company, title, app[9], salary))
    positions.append([cid, area, title, loc, salary, dmy_to_iso(date), status, clean_url(url)])
    seen_urls.add(norm_url(url))

for a in applications:
    if not a[10] or norm_url(a[10]) in seen_urls:
        continue
    company = COMPANY_ALIASES.get(a[0], a[0])
    cid = name_to_id.get(company)
    if cid is None:
        REPORT.append("application has no Daily Check position (company %s "
                      "not on Companies tab): %s" % (a[0], a[2]))
        continue
    positions.append([cid, a[1], a[2], a[3], a[9], a[4], a[7], a[10]])
    seen_urls.add(norm_url(a[10]))

for row in overrides.get("positions", []):
    cid = name_to_id.get(row["company"])
    if cid is None:
        continue
    positions.append([cid, row.get("area", ""), row["title"], row.get("location", ""),
                      row.get("salary", ""), row.get("date_found", ""),
                      row.get("status"), clean_url(row.get("url", ""))])
    REPORT.append("override position (not in Sheet Daily Check tab): "
                  "%s - %s" % (row["company"], row["title"]))

for c in companies:
    c["count"] = sum(1 for p in positions if p[0] == c["id"])

data = {"companies": companies, "positions": positions, "applications": applications}

print("build from Sheet exports: %d companies, %d positions, %d applications"
      % (len(companies), len(positions), len(applications)))
for line in REPORT:
    print("  note: " + line)

HTML = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Job Applications Tracker</title>
<style>
:root{--bg:#0c0e11;--panel:#14171c;--panel2:#191d24;--inset:#101318;--border:#262c36;--text:#e9ebee;--muted:#98a1ad;--faint:#6b7480;--accent:#8fb4ec;--btn:#bcd4f7;--btntext:#12233f;}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font:14px/1.45 -apple-system,"Segoe UI",Roboto,Inter,Arial,sans-serif}
a{color:var(--accent);text-decoration:none}
button,input,select,textarea{font:inherit}
a:hover{text-decoration:underline}
.topbar{display:flex;align-items:center;gap:10px;padding:12px 18px;border-bottom:1px solid var(--border)}
.topbar .logo{width:18px;height:18px;border:1.5px solid var(--muted);border-radius:4px;display:inline-block}
.topbar h1{font-size:16px;margin:0;font-weight:600}
.topbar .snap{margin-left:auto;color:var(--faint);font-size:12px}
.tabs{display:flex;gap:26px;padding:14px 18px 0}
.tab{padding:8px 14px;border:1px solid transparent;border-radius:8px;color:var(--text);cursor:pointer;font-size:15px;background:none}
.tab.active{border-color:var(--accent);background:rgba(120,160,230,.08)}
.wrap{padding:14px 18px 26px}
.toolbar{display:flex;gap:12px;align-items:center;margin-bottom:12px;flex-wrap:wrap}
.toolbar input[type=text],.toolbar select{background:var(--inset);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:9px 12px;font-size:14px}
.toolbar input[type=text]{width:300px}
.spacer{flex:1}
.btn{background:var(--btn);color:var(--btntext);border:none;border-radius:8px;padding:9px 16px;font-size:14px;cursor:pointer;font-weight:500}
.btn.ghost{background:var(--panel2);color:var(--text);border:1px solid var(--border)}
.btn.danger{background:none;color:#e06c5f;border:1px solid #5a2e29}
.split{display:flex;gap:0;align-items:flex-start}
.listpane{flex:1;min-width:0;border:1px solid var(--border);border-radius:10px;background:var(--panel);overflow:hidden}
table{width:100%;border-collapse:collapse}
th{font-size:13px;color:var(--muted);text-align:left;padding:10px 12px;border-bottom:1px solid var(--border);font-weight:500;white-space:nowrap}
td{padding:11px 12px;border-bottom:1px solid #1d222a;vertical-align:top}
tr.sel td{background:#1b2740}
tr.row{cursor:pointer}
tr.row:hover td{background:#171c26}
tr.sel:hover td{background:#1b2740}
.frow select{width:100%;background:var(--inset);border:1px solid var(--border);color:var(--muted);border-radius:6px;padding:5px 6px;font-size:13px}
.pill{display:inline-block;padding:2px 10px;border-radius:20px;font-size:12px;white-space:nowrap}
.pill.Submitted{background:#123324;color:#3fb96f;border:1px solid #1e5c38}
.pill.ResumeTailored{background:#3d2408;color:#f0a832;border:1px solid #6e4a12}
.pill.ApplicationPrepared{background:#40200a;color:#f07f2e;border:1px solid #7a3c10}
.pill.Found{background:#232c3d;color:#9db4d8;border:1px solid #35445e}
.pill.Closed{background:#26262a;color:#9a9aa2;border:1px solid #3a3a40}
.pill.Interview{background:#1d2c4d;color:#7aa5ec;border:1px solid #2f4a7d}
.detail{width:390px;flex:none;margin-left:16px;border:1px solid var(--border);border-radius:10px;background:var(--panel);padding:16px}
.detail h2{font-size:17px;margin:0 0 10px;line-height:1.35}
.detail .srow{display:flex;align-items:center;gap:10px;margin-bottom:12px}
.detail .sdate{margin-left:auto;color:var(--muted);font-size:13px}
.kv{margin:10px 0}
.kv .k{color:var(--muted);font-size:13px;margin-bottom:4px}
.box{background:var(--inset);border:1px solid var(--border);border-radius:8px;padding:8px 11px;min-height:36px}
.dates{display:flex;gap:10px}
.dates .kv{flex:1}
.small{font-size:13px}
.muted{color:var(--muted)}
textarea.box{width:100%;color:var(--text);font:inherit;resize:vertical;min-height:64px}
.detail .actions{display:flex;gap:10px;margin-top:14px}
.editlink{color:var(--accent);font-size:13px;cursor:pointer;margin-top:8px;display:inline-block}
/* Daily check */
.dc{display:flex;gap:0;align-items:flex-start}
.companies{width:300px;flex:none;border-right:1px solid var(--border);padding-right:14px}
.comp{display:flex;justify-content:space-between;align-items:center;padding:9px 10px;border-radius:8px;cursor:pointer;color:var(--text)}
.comp:hover{background:#151a21}
.comp.sel{background:#1b2740;border:1px solid #33507e}
.comp .cnt{background:#232a35;color:#aeb9c6;border-radius:12px;padding:0 9px;font-size:12px}
.comp.sel .cnt{background:#2c4a75;color:#cfe0f7}
.dcpanel{flex:1;padding-left:18px;min-width:0}
.dcpanel h2{font-size:19px;margin:2px 0 4px;display:flex;align-items:baseline;gap:12px}
.dcpanel h2 .portal{font-size:13px;font-weight:400;margin-left:auto}
.loginrow{font-size:13px;color:var(--muted);display:flex;gap:8px;align-items:center;margin-bottom:6px}
.savedpill{background:#123324;color:#3fb96f;border:1px solid #1e5c38;border-radius:12px;padding:0 8px;font-size:11px}
.notpill{background:#2a2d33;color:#9a9aa2;border:1px solid #3a3a40;border-radius:12px;padding:0 8px;font-size:11px}
.secthead{display:flex;align-items:center;gap:10px;margin:16px 0 8px;font-weight:600}
.secthead .cnt{background:#232a35;color:#aeb9c6;border-radius:12px;padding:0 9px;font-size:12px;font-weight:400}
.secthead .right{margin-left:auto;font-weight:400;font-size:13px}
.poswrap{display:flex;gap:16px;align-items:flex-start}
.postable{flex:1;border:1px solid var(--border);border-radius:10px;background:var(--panel);overflow:hidden;max-width:640px}
.posdetail{width:400px;flex:none;border:1px solid var(--border);border-radius:10px;background:var(--panel);padding:14px 16px}
.posdetail h3{margin:0 0 12px;font-size:16px;line-height:1.35}
.grid2{display:flex;gap:12px}
.grid2 .kv{flex:1}
.posactions{display:flex;gap:14px;align-items:center;margin-top:12px;font-size:13.5px}
.posactions .btn{padding:6px 12px;font-size:13px}
.addpos{margin-top:22px;max-width:700px}
.addpos .grid2 .kv input{width:100%;background:var(--inset);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:9px 11px;font-size:14px}
.notesbox{max-width:700px;color:var(--muted)}
.hidden{display:none}
@media print{.tab,.toolbar .btn{display:none}}
</style></head>
<body>
<div class="topbar"><span class="logo"></span><h1>Job Applications Tracker</h1><span class="snap">HTML snapshot &middot; December 9, 2026 &middot; read-only copy of the tracker</span></div>
<div class="tabs">
 <button class="tab active" id="tab-apps" onclick="showView('apps')">Applications</button>
 <button class="tab" id="tab-dc" onclick="showView('dc')">Daily Check</button>
</div>

<div class="wrap" id="view-apps">
 <div class="toolbar">
  <input type="text" id="appsearch" placeholder="Search company, area, position..." oninput="renderApps()">
  <select id="apparea" onchange="renderApps()"><option value="">All areas</option></select>
  <div class="spacer"></div>
  <button class="btn ghost">Columns</button>
  <button class="btn">Add application</button>
 </div>
 <div class="split">
  <div class="listpane"><table>
   <thead><tr><th style="width:16%">Company</th><th style="width:15%">Area</th><th>Position</th><th style="width:11%">Date</th><th style="width:13%">Status</th></tr>
   <tr class="frow"><td><select id="f-company" onchange="renderApps()"><option>All</option></select></td><td><select id="f-area" onchange="renderApps()"><option>All</option></select></td><td></td><td><select id="f-date" onchange="renderApps()"><option>All</option></select></td><td><select id="f-status" onchange="renderApps()"><option>All</option></select></td></tr></thead>
   <tbody id="apps-body"></tbody>
  </table></div>
  <div class="detail" id="app-detail"></div>
 </div>
</div>

<div class="wrap hidden" id="view-dc">
 <div class="dc">
  <div class="companies" id="companies"></div>
  <div class="dcpanel" id="dcpanel"></div>
 </div>
</div>

<script>
const DATA = __DATA__;
const MONTHS=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
function dslash(iso){ if(!iso) return ""; const[a,b,c]=iso.split("-"); return c+"/"+b+"/"+a; }
function dmon(iso){ if(!iso) return ""; const[a,b,c]=iso.split("-"); return c+" "+MONTHS[parseInt(b,10)-1]; }
function dlong(iso){ if(!iso) return ""; const[a,b,c]=iso.split("-"); return c+"-"+MONTHS[parseInt(b,10)-1]+"-"+a; }
function pill(s){ if(!s) return '<span class="muted">Noted</span>'; return '<span class="pill '+s.replace(/ /g,"")+'">'+s+'</span>'; }
function esc(t){ return (t||"").replace(/&/g,"&amp;").replace(/</g,"&lt;"); }

/* ---------- Applications view ---------- */
let selApp = 0;
function fillFilter(id, values){ const el=document.getElementById(id); const cur=el.value; el.innerHTML="<option>All</option>"+values.map(v=>'<option'+(v===cur?" selected":"")+'>'+esc(v)+'</option>').join(""); }
function renderApps(){
  const q=(document.getElementById("appsearch").value||"").toLowerCase();
  const areaSel=document.getElementById("apparea").value;
  const fc=document.getElementById("f-company").value, fa=document.getElementById("f-area").value,
        fd=document.getElementById("f-date").value, fs=document.getElementById("f-status").value;
  const rows=DATA.applications.map((a,i)=>({a,i})).filter(({a})=>{
    if(q && !(a[0]+" "+a[1]+" "+a[2]).toLowerCase().includes(q)) return false;
    if(areaSel && a[1]!==areaSel) return false;
    if(fc!=="All" && a[0]!==fc) return false;
    if(fa!=="All" && a[1]!==fa) return false;
    if(fd!=="All" && dslash(a[4])!==fd) return false;
    if(fs!=="All" && a[7]!==fs) return false;
    return true;
  });
  document.getElementById("apps-body").innerHTML = rows.map(({a,i})=>
    '<tr class="row'+(i===selApp?" sel":"")+'" onclick="selApp='+i+';renderApps()">'+
    "<td><b>"+esc(a[0])+"</b></td><td>"+esc(a[1])+"</td><td>"+esc(a[2])+"</td><td>"+dslash(a[4])+"</td><td>"+pill(a[7])+"</td></tr>").join("");
  renderAppDetail();
}
function renderAppDetail(){
  const a=DATA.applications[selApp]; if(!a){document.getElementById("app-detail").innerHTML="";return;}
  const host=a[10]? a[10].replace(/^https?:\/\//,"").split("/")[0] : "";
  document.getElementById("app-detail").innerHTML =
   "<h2>"+esc(a[0])+" &mdash; "+esc(a[2])+"</h2>"+
   '<div class="srow">'+pill(a[7])+'<span class="sdate">'+dmon(a[8])+"</span></div>"+
   '<div class="small">'+(a[11]? 'Resume: <a href="'+a[12]+'" target="_blank">'+esc(a[11])+"</a>" : '<span class="muted">Resume: No resume file yet</span>')+"</div>"+
   '<div class="small" style="margin-top:4px">'+(a[10]? 'Posting: <a href="'+a[10]+'" target="_blank">'+host+"</a>" : "")+"</div>"+
   '<div class="dates"><div class="kv"><div class="k">Date found</div><div class="box">'+dlong(a[4])+'</div></div>'+
   '<div class="kv"><div class="k">Published</div><div class="box">'+dlong(a[5])+'</div></div>'+
   '<div class="kv"><div class="k">Deadline</div><div class="box">'+dlong(a[6])+"</div></div></div>"+
   '<div class="grid2"><div class="kv"><div class="k">Location</div><div class="box">'+esc(a[3])+'</div></div>'+
   '<div class="kv"><div class="k">Area</div><div class="box">'+esc(a[1])+"</div></div></div>"+
   '<div class="kv"><div class="k">Salary (as posted, if stated)</div><div class="box">'+esc(a[9])+"</div></div>"+
   '<div class="kv"><div class="k">Next step</div><textarea class="box" rows="3">'+esc(a[13])+"</textarea></div>"+
   '<span class="editlink">&#9656; Edit company, role and links</span>'+
   '<div class="actions"><button class="btn">Save changes</button><button class="btn danger">Remove</button></div>';
}

/* ---------- Daily Check view ---------- */
let selCompany = 10, selPos = 0;
function renderCompanies(){
  document.getElementById("companies").innerHTML = DATA.companies.map(c=>
   '<div class="comp'+(c.id===selCompany?" sel":"")+'" onclick="selCompany='+c.id+';selPos=0;renderCompanies();renderCompany()">'+
   "<span>"+esc(c.name)+'</span><span class="cnt">'+c.count+"</span></div>").join("");
}
function renderCompany(){
  const c=DATA.companies.find(x=>x.id===selCompany);
  const pos=DATA.positions.filter(p=>p[0]===selCompany);
  const noted=pos.filter(p=>!p[6]).length, applied=pos.length-noted;
  const p=pos[selPos];
  document.getElementById("dcpanel").innerHTML =
   "<h2>"+esc(c.name)+'<a class="portal" href="'+c.url+'" target="_blank">Portal link &#8599;</a></h2>'+
   '<div class="loginrow">Login '+(c.login==="Saved"? '<span class="savedpill">Saved</span>' : '<span class="notpill">Not set up</span>')+"</div>"+
   '<div class="small muted">'+pos.length+" noted positions &middot; Last checked "+(c.last_checked||"09 Dec 2026")+"</div>"+
   '<div class="secthead">&#9656; Notes</div><div class="notesbox small">'+esc(c.notes||"")+"</div>"+
   '<div class="secthead">&#9662; Positions <span class="cnt">'+pos.length+'</span><span class="muted small" style="font-weight:400">All positions: '+noted+" noted, "+applied+' applied</span><span class="right"><a href="#" onclick="return false">Hide</a></span></div>'+
   '<div class="poswrap"><div class="postable"><table><thead><tr><th style="width:22%">Area</th><th>Position</th><th style="width:14%">Date</th><th style="width:17%">Status</th></tr></thead><tbody>'+
   pos.map((x,i)=>'<tr class="row'+(i===selPos?" sel":"")+'" onclick="selPos='+i+';renderCompany()"><td>'+esc(x[1])+"</td><td><b>"+esc(x[2])+"</b></td><td>"+dslash(x[5])+"</td><td>"+pill(x[6])+"</td></tr>").join("")+
   "</tbody></table></div>"+
   (p? '<div class="posdetail"><h3>'+esc(p[2])+'</h3>'+
     '<div class="grid2"><div class="kv"><div class="k">Area</div><div class="box">'+esc(p[1])+'</div></div>'+
     '<div class="kv"><div class="k">Location</div><div class="box">'+esc(p[3])+"</div></div></div>"+
     '<div class="grid2"><div class="kv"><div class="k">Salary</div><div class="box">'+esc(p[4])+'</div></div>'+
     '<div class="kv"><div class="k">Date found</div><div class="box">'+dmon(p[5])+" "+p[5].split("-")[0]+"</div></div></div>"+
     '<div class="posactions"><a href="'+p[7]+'" target="_blank">Open posting &#8599;</a>'+(p[6]? '<button class="btn">Open in Applications</button>' : '<button class="btn">Add application</button>')+'<a href="#" onclick="return false">Archive</a></div></div>' : "")+
   "</div>"+
   '<div class="addpos"><div class="secthead" style="margin-top:0">Add a position</div>'+
   '<div class="grid2"><div class="kv"><div class="k">Role title</div><input type="text"></div><div class="kv"><div class="k">Area</div><input type="text" placeholder="e.g. Structuring"></div></div>'+
   '<div class="grid2"><div class="kv"><div class="k">Location</div><input type="text"></div><div class="kv"><div class="k">Salary (as posted, if stated)</div><input type="text" placeholder="e.g. $100 - $100"></div></div>'+
   '<div class="kv"><div class="k">Date found</div><input type="text" value="09-Dec-2026" style="max-width:300px"></div>'+
   '<div class="kv"><div class="k">Job posting link</div><input type="text" placeholder="https://..."></div>'+
   '<button class="btn">Add position</button></div>';
}
function showView(v){
  document.getElementById("view-apps").classList.toggle("hidden", v!=="apps");
  document.getElementById("view-dc").classList.toggle("hidden", v!=="dc");
  document.getElementById("tab-apps").classList.toggle("active", v==="apps");
  document.getElementById("tab-dc").classList.toggle("active", v==="dc");
}
/* init */
(function(){
  const areas=[...new Set(DATA.applications.map(a=>a[1]).filter(Boolean))].sort();
  document.getElementById("apparea").innerHTML='<option value="">All areas</option>'+areas.map(a=>"<option>"+esc(a)+"</option>").join("");
  fillFilter("f-company",[...new Set(DATA.applications.map(a=>a[0]))].sort());
  fillFilter("f-area",areas);
  fillFilter("f-date",[...new Set(DATA.applications.map(a=>dslash(a[4])))].sort().reverse());
  fillFilter("f-status",[...new Set(DATA.applications.map(a=>a[7]))].sort());
  renderApps(); renderCompanies(); renderCompany();
  if(new URLSearchParams(location.search).get("view")==="dc") showView("dc");
})();
</script>
</body></html>
"""

out = HTML.replace("__DATA__", json.dumps(data))
path = "/home/hatch/workspace/tracker-anon/Job Applications Tracker - HTML Copy (Anonymized).html"
with open(path, "w") as f:
    f.write(out)
print("written", path, len(out), "bytes")
