#!/usr/bin/env python3
"""Enhancement pass v2 for the anonymized demo page, per Rafa's feedback notes
(page-feedback-notes.md, Dec 9, 2026):
 1. Toolbar "Add application" button wired (newApp) - it had no handler.
 2. "Columns" button wired: menu to show/hide Location, Published, Deadline + Reset.
 3. Adjustable columns: drag the right edge of a header to resize; widths persist.
 4. "Edit company, role and links" works: expands an edit form.
 5. No Save changes / Remove buttons: every field auto-saves on change.
 6+7. Search/filter reworked: one smart search (all words, all fields), status
    chips, header filters kept for Area and Date only; the Company filter and the
    separate Area dropdown are removed.
 8. Daily Check: "Add a position" block removed; new "+ Add company" flow added.
 9. Portal link sits next to the company name; the Positions "Hide" link removed.
Run AFTER patch_demo.py on the anonymized build.
"""
import re, sys

PATH = '/home/hatch/workspace/tracker-anon/Job Applications Tracker - HTML Copy (Anonymized).html'
h = open(PATH, encoding='utf-8').read()
orig = h

def rep(old, new, count=1, label=''):
    global h
    assert h.count(old) == count, f'{label}: anchor count {h.count(old)} != {count}'
    h = h.replace(old, new)

# ---------- CSS ----------
CSS = """
.chips{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 12px}
.chip{background:var(--panel2);color:var(--text);border:1px solid var(--border);border-radius:20px;padding:4px 14px;font-size:13px;cursor:pointer}
.chip.active{background:#2c4a75;color:#cfe0f7;border-color:#33507e}
.colwrap{position:relative}
.colmenu{position:absolute;right:0;top:42px;background:var(--panel);border:1px solid var(--border);border-radius:10px;padding:12px 14px;z-index:30;display:flex;flex-direction:column;gap:8px;min-width:190px}
.colmenu.hidden{display:none}
.colmenu label{font-size:13px;display:flex;gap:8px;align-items:center;cursor:pointer}
.colmenu .btn{display:inline-block}
#apps-table{table-layout:fixed}
#apps-table td{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#apps-table td:nth-child(3){white-space:normal}
#apps-table th{position:relative}
#apps-table .rz{position:absolute;right:0;top:0;width:9px;height:100%;cursor:col-resize}
#apps-table.hide-loc .c4,#apps-table.hide-pub .c5,#apps-table.hide-dl .c6{display:none}
.portal{margin-left:10px}
.editform{margin-top:10px;display:flex;flex-direction:column;gap:8px}
.editform input{width:100%;background:var(--inset);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:8px 10px;font-size:13px}
.editlink{cursor:pointer}
.addco{margin-top:12px;display:flex;flex-direction:column;gap:8px}
.addco input{background:var(--inset);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:8px 10px;font-size:13px;width:100%}
.addco .btn{display:inline-block}
</style>"""
rep('</style>', CSS, 1, 'css')

# ---------- Toolbar (notes 1, 2, 6, 7) ----------
OLD_TOOLBAR = """ <div class="toolbar">
  <input type="text" id="appsearch" placeholder="Search company, area, position..." oninput="renderApps()">
  <select id="apparea" onchange="renderApps()"><option value="">All areas</option></select>
  <div class="spacer"></div>
  <button class="btn ghost">Columns</button>
  <button class="btn">Add application</button>
 </div>"""
NEW_TOOLBAR = """ <div class="toolbar">
  <input type="text" id="appsearch" placeholder="Search anything: company, role, area, location, status..." oninput="renderApps()">
  <span class="small muted" id="appcount"></span>
  <div class="spacer"></div>
  <div class="colwrap"><button class="btn ghost" onclick="toggleColMenu()">Columns</button>
   <div class="colmenu hidden" id="colmenu">
    <label><input type="checkbox" id="cv-loc" onchange="toggleCol('loc',this.checked)"> Location</label>
    <label><input type="checkbox" id="cv-pub" onchange="toggleCol('pub',this.checked)"> Published</label>
    <label><input type="checkbox" id="cv-dl" onchange="toggleCol('dl',this.checked)"> Deadline</label>
    <button class="btn small" onclick="resetCols()">Reset columns</button>
   </div>
  </div>
  <button class="btn" onclick="newApp()">Add application</button>
 </div>
 <div class="chips" id="statuschips"></div>"""
rep(OLD_TOOLBAR, NEW_TOOLBAR, 1, 'toolbar')

# ---------- Table head (notes 2, 3, 6) ----------
rep('<div class="listpane"><table>', '<div class="listpane"><table id="apps-table" class="hide-loc hide-pub hide-dl">', 1, 'table id')
OLD_HEAD = """   <thead><tr><th style="width:16%">Company</th><th style="width:15%">Area</th><th>Position</th><th style="width:11%">Date</th><th style="width:13%">Status</th></tr>
   <tr class="frow"><td><select id="f-company" onchange="renderApps()"><option>All</option></select></td><td><select id="f-area" onchange="renderApps()"><option>All</option></select></td><td></td><td><select id="f-date" onchange="renderApps()"><option>All</option></select></td><td><select id="f-status" onchange="renderApps()"><option>All</option></select></td></tr></thead>"""
NEW_HEAD = """   <thead><tr><th style="width:var(--w1,16%)">Company<span class="rz" onmousedown="startResize(event,1)"></span></th><th style="width:var(--w2,13%)">Area<span class="rz" onmousedown="startResize(event,2)"></span></th><th>Position<span class="rz" onmousedown="startResize(event,3)"></span></th><th class="c4" style="width:var(--w4,13%)">Location<span class="rz" onmousedown="startResize(event,4)"></span></th><th class="c5" style="width:var(--w5,10%)">Published<span class="rz" onmousedown="startResize(event,5)"></span></th><th class="c6" style="width:var(--w6,10%)">Deadline<span class="rz" onmousedown="startResize(event,6)"></span></th><th style="width:var(--w7,10%)">Date<span class="rz" onmousedown="startResize(event,7)"></span></th><th style="width:var(--w8,12%)">Status</th></tr>
   <tr class="frow"><td></td><td><select id="f-area" onchange="renderApps()"><option>All</option></select></td><td></td><td class="c4"></td><td class="c5"></td><td class="c6"></td><td><select id="f-date" onchange="renderApps()"><option>All</option></select></td><td></td></tr></thead>"""
rep(OLD_HEAD, NEW_HEAD, 1, 'thead')

# ---------- renderApps replacement + column/search helpers (notes 2, 3, 6, 7) ----------
NEW_RENDERAPPS = r'''let chipStatus = "All";
let COLVIS = { loc:false, pub:false, dl:false };
try{ const cv = localStorage.getItem("jt-demo-colvis"); if(cv) COLVIS = Object.assign(COLVIS, JSON.parse(cv)); }catch(e){}
let COLW = {};
function renderChips(){
  const sts = ["All"].concat([...new Set(DATA.applications.map(a=>a[7]).filter(Boolean))].sort());
  document.getElementById("statuschips").innerHTML = sts.map(s=>'<button class="chip'+(s===chipStatus?" active":"")+'" onclick="chipStatus=\''+s+'\';renderApps()">'+esc(s)+"</button>").join("");
}
function toggleColMenu(){ document.getElementById("colmenu").classList.toggle("hidden"); }
function toggleCol(key, on){
  COLVIS[key] = on;
  try{ localStorage.setItem("jt-demo-colvis", JSON.stringify(COLVIS)); }catch(e){}
  renderApps();
}
function applyColPrefs(){
  const t = document.getElementById("apps-table");
  try{ const w = JSON.parse(localStorage.getItem("jt-demo-colw")||"{}"); Object.keys(w).forEach(k=>{ COLW[k]=w[k]; t.style.setProperty("--w"+k, w[k]); }); }catch(e){}
  ["loc","pub","dl"].forEach(k=>{ const cb = document.getElementById("cv-"+k); if(cb) cb.checked = !!COLVIS[k]; });
}
function saveColW(){ try{ localStorage.setItem("jt-demo-colw", JSON.stringify(COLW)); }catch(e){} }
function resetCols(){
  COLW = {}; saveColW();
  COLVIS = { loc:false, pub:false, dl:false };
  try{ localStorage.setItem("jt-demo-colvis", JSON.stringify(COLVIS)); }catch(e){}
  const t = document.getElementById("apps-table");
  [1,2,3,4,5,6,7,8].forEach(i=>t.style.removeProperty("--w"+i));
  ["loc","pub","dl"].forEach(k=>{ const cb = document.getElementById("cv-"+k); if(cb) cb.checked = false; });
  renderApps();
}
function startResize(e, idx){
  e.preventDefault(); e.stopPropagation();
  const th = e.target.parentElement, table = document.getElementById("apps-table");
  const startX = e.clientX, startW = th.offsetWidth;
  function mv(ev){ const w = Math.max(50, startW + ev.clientX - startX); COLW[idx] = w+"px"; table.style.setProperty("--w"+idx, w+"px"); }
  function up(){ document.removeEventListener("mousemove", mv); document.removeEventListener("mouseup", up); saveColW(); }
  document.addEventListener("mousemove", mv); document.addEventListener("mouseup", up);
}
function renderApps(){
  const words = (document.getElementById("appsearch").value||"").toLowerCase().split(/\s+/).filter(Boolean);
  const fa = document.getElementById("f-area").value, fd = document.getElementById("f-date").value;
  const rows = DATA.applications.map((a,i)=>({a:a, i:i})).filter(function(r){
    const a = r.a;
    if(chipStatus!=="All" && a[7]!==chipStatus) return false;
    if(fa!=="All" && a[1]!==fa) return false;
    if(fd!=="All" && dslash(a[4])!==fd) return false;
    if(words.length){ const hay = (a[0]+" "+a[1]+" "+a[2]+" "+a[3]+" "+a[7]).toLowerCase(); if(!words.every(w=>hay.indexOf(w)>-1)) return false; }
    return true;
  });
  const t = document.getElementById("apps-table");
  t.classList.toggle("hide-loc", !COLVIS.loc); t.classList.toggle("hide-pub", !COLVIS.pub); t.classList.toggle("hide-dl", !COLVIS.dl);
  document.getElementById("apps-body").innerHTML = rows.map(function(r){
    const a = r.a;
    return '<tr class="row'+(r.i===selApp?" sel":"")+'" onclick="selApp='+r.i+';renderApps()">'+
    "<td><b>"+esc(a[0])+"</b></td><td>"+esc(a[1])+"</td><td>"+esc(a[2])+'</td><td class="c4">'+esc(a[3])+'</td><td class="c5">'+dslash(a[5])+'</td><td class="c6">'+dslash(a[6])+"</td><td>"+dslash(a[4])+"</td><td>"+pill(a[7])+"</td></tr>";
  }).join("");
  document.getElementById("appcount").textContent = rows.length + (rows.length===1 ? " application" : " applications");
  renderChips();
  renderAppDetail();
}
'''
i = h.find('function renderApps(){')
j = h.find('function renderAppDetail(){')
assert i > 0 and j > i
h = h[:i] + NEW_RENDERAPPS + h[j:]

# ---------- renderAppDetail replacement: auto-save, working edit, no Save/Remove (notes 4, 5) ----------
NEW_DETAIL = r'''let editOpen = false;
function toggleEdit(){ editOpen = !editOpen; renderAppDetail(); }
function autoStatus(v){ const a = DATA.applications[selApp]; if(!a) return; if(v!==a[7]){ a[7]=v; a[8]=todayISO(); } saveData(); renderApps(); }
function autoNext(v){ const a = DATA.applications[selApp]; if(!a) return; a[13]=v; saveData(); }
function editField(idx, v){ const a = DATA.applications[selApp]; if(!a) return; a[idx]=v; saveData(); renderApps(); }
function newApp(){
  DATA.applications.unshift(["New Company","","New position","",todayISO(),"","","Found",todayISO(),"","","","",""]);
  selApp = 0; editOpen = true; saveData(); showView("apps"); renderApps();
}
function fld(label, idx, type){
  const a = DATA.applications[selApp];
  return '<div class="kv"><div class="k">'+label+'</div><input type="'+(type||"text")+'" value="'+esc(a[idx]).replace(/"/g,"&quot;")+'" onchange="editField('+idx+',this.value)"></div>';
}
function renderAppDetail(){
  const a = DATA.applications[selApp]; if(!a){ document.getElementById("app-detail").innerHTML = ""; return; }
  const host = a[10]? a[10].replace(/^https?:\/\//,"").split("/")[0] : "";
  document.getElementById("app-detail").innerHTML =
   "<h2>"+esc(a[0])+" &mdash; "+esc(a[2])+"</h2>"+
   '<div class="srow">'+pill(a[7])+'<span class="sdate" title="Status date">'+dmon(a[8])+"</span>"+
   '<select onchange="autoStatus(this.value)" style="margin-left:8px">'+STATUSES.map(s=>"<option"+(s===a[7]?" selected":"")+">"+s+"</option>").join("")+"</select></div>"+
   '<div class="small">'+(a[11]? 'Resume: <a href="'+a[12]+'" target="_blank" rel="noopener">'+esc(a[11])+"</a>" : '<span class="muted">Resume: No resume file yet</span>')+"</div>"+
   '<div class="small" style="margin-top:4px">'+(a[10]? 'Posting: <a href="'+a[10]+'" target="_blank" rel="noopener">'+host+"</a>" : "")+"</div>"+
   '<div class="dates"><div class="kv"><div class="k">Date found</div><div class="box">'+dslash(a[4])+'</div></div><div class="kv"><div class="k">Published</div><div class="box">'+(dslash(a[5])||"&mdash;")+'</div></div><div class="kv"><div class="k">Deadline</div><div class="box">'+(dslash(a[6])||"&mdash;")+"</div></div></div>"+
   '<div class="grid2"><div class="kv"><div class="k">Location</div><div class="box">'+esc(a[3])+'</div></div><div class="kv"><div class="k">Area</div><div class="box">'+esc(a[1])+"</div></div></div>"+
   '<div class="kv"><div class="k">Salary</div><div class="box">'+esc(a[9])+"</div></div>"+
   '<div class="kv"><div class="k">Next step</div><textarea class="box" rows="3" oninput="autoNext(this.value)">'+esc(a[13])+"</textarea></div>"+
   '<span class="editlink" onclick="toggleEdit()">'+(editOpen? "&#9662;" : "&#9656;")+" Edit company, role and links</span>"+
   (editOpen? '<div class="editform">'+fld("Company",0)+fld("Role",2)+fld("Location",3)+fld("Area",1)+fld("Salary",9)+fld("Date found",4,"date")+fld("Published",5,"date")+fld("Deadline",6,"date")+fld("Posting link",10)+fld("Resume file name",11)+fld("Resume link",12)+"</div>" : "");
}
'''
i = h.find('function renderAppDetail(){')
j = h.find('/* ---------- Daily Check view ---------- */')
assert i > 0 and j > i
h = h[:i] + NEW_DETAIL + h[j:]

# ---------- init: drop removed controls, apply column prefs ----------
OLD_INIT = """  const areas=[...new Set(DATA.applications.map(a=>a[1]).filter(Boolean))].sort();
  document.getElementById("apparea").innerHTML='<option value="">All areas</option>'+areas.map(a=>"<option>"+esc(a)+"</option>").join("");
  fillFilter("f-company",[...new Set(DATA.applications.map(a=>a[0]))].sort());
  fillFilter("f-area",areas);
  fillFilter("f-date",[...new Set(DATA.applications.map(a=>dslash(a[4])))].sort().reverse());
  fillFilter("f-status",[...new Set(DATA.applications.map(a=>a[7]))].sort());
  renderApps(); renderCompanies(); renderCompany();"""
NEW_INIT = """  const areas=[...new Set(DATA.applications.map(a=>a[1]).filter(Boolean))].sort();
  fillFilter("f-area",areas);
  fillFilter("f-date",[...new Set(DATA.applications.map(a=>dslash(a[4])))].sort().reverse());
  applyColPrefs();
  renderApps(); renderCompanies(); renderCompany();"""
rep(OLD_INIT, NEW_INIT, 1, 'init')

# ---------- Daily Check: add-company flow (note 8) ----------
rep('''</span><span class="cnt">'+DATA.positions.filter(p=>p[0]===c.id).length+"</span></div>").join("");''',
    '''</span><span class="cnt">'+DATA.positions.filter(p=>p[0]===c.id).length+"</span></div>").join("") + addCoHTML();''', 1, 'companies append')

ADDCO = r'''let addCoOpen = false;
function addCoHTML(){
  if(!addCoOpen) return '<div class="addco"><button class="btn ghost" onclick="addCoOpen=true;renderCompanies()">+ Add company</button></div>';
  return '<div class="addco"><input id="nc-name" type="text" placeholder="Company name"><input id="nc-url" type="text" placeholder="Careers page link (https://...)"><div><button class="btn" onclick="addCompany()">Add company</button> <button class="btn ghost" onclick="addCoOpen=false;renderCompanies()">Cancel</button></div></div>';
}
function addCompany(){
  const name = document.getElementById("nc-name").value.trim();
  if(!name){ alert("Give the company a name first."); return; }
  const url = document.getElementById("nc-url").value.trim();
  const id = DATA.companies.reduce((m,c)=>Math.max(m,c.id),0)+1;
  const now = new Date();
  const lc = String(now.getDate()).padStart(2,"0")+" "+MONTHS[now.getMonth()]+" "+now.getFullYear();
  DATA.companies.push({name:name, url:url, login:"Not set up", notes:"", last_checked:lc, count:0, id:id});
  selCompany = id; selPos = 0; addCoOpen = false; saveData(); renderCompanies(); renderCompany();
}
function renderCompany(){'''
rep('function renderCompany(){', ADDCO, 1, 'addco functions')

# ---------- renderCompany: remove Hide (note 9), remove Add a position (note 8) ----------
rep('<span class="right"><a href="#" onclick="return false">Hide</a></span>', '', 1, 'hide link')
h2, n = re.subn(r'"</div>"\+\s*\'<div class="addpos">.*?Add position</button></div>\';', '"</div>";', h, flags=re.S)
assert n == 1, f'addpos removal: {n} replacements'
h = h2

open(PATH, 'w', encoding='utf-8').write(h)
print('patch_v2 applied. size', len(orig), '->', len(h))
