#!/usr/bin/env python3
"""Enhancement pass v3 for the anonymized demo page, per Rafa's Round 2
feedback notes (page-feedback-notes.md, notes 10-16, Dec 9, 2026):
 10. Per-column filter AND sort for Company, Area, Position, Deadline and
     Status in the Applications table (plus the existing Area/Date filters,
     smart search and status chips). Click a column header to sort, click
     again to reverse; the filter row gains Company, Position, Deadline and
     Status controls.
 11. Column width adjustment in ALL tables, for EVERY column including the
     last one: the Applications Status column gains a resizer, and the Daily
     Check positions table gains resizers on all four columns. Widths are
     remembered between visits (localStorage), columns only, not table size.
 12. Easier status change on a position: the Daily Check position detail
     shows the status as a clickable pill; clicking opens a dropdown to
     change it in place (auto-saves, and updates/creates the linked
     application like the rest of the demo).
 13. Daily Check Notes box restyled to the standard box format (inset
     background, border, radius) and its width aligned with the Positions
     table below it (max-width 640px, same cap as .postable).
 14. All tables open at a standard size with the list scrolling inside:
     fixed max-heights with sticky headers on the Applications list, the
     Daily Check positions table, and the companies list.
 15. Daily Check add-company becomes a proper form: name (only required
     field), careers/listing page link, login status, notes.
 16. Same form concept for new positions: an "+ Add a position" form with
     title (only required field), area, location, salary, date found and
     posting link, instead of an empty row landing in the table.
Run AFTER patch_demo.py and patch_v2.py on the anonymized build.
"""
import sys

PATH = '/home/hatch/workspace/tracker-anon/Job Applications Tracker - HTML Copy (Anonymized).html'
h = open(PATH, encoding='utf-8').read()
orig = h

def rep(old, new, count=1, label=''):
    global h
    assert h.count(old) == count, f'{label}: anchor count {h.count(old)} != {count}'
    h = h.replace(old, new)

# ---------- CSS (notes 11, 12, 13, 14, 15, 16) ----------
CSS = """
:root{color-scheme:dark}
.notesbox{background:var(--inset);border:1px solid var(--border);border-radius:8px;padding:8px 11px;color:var(--text);width:100%;max-width:640px;display:block;resize:vertical;font:inherit}
.listpane{max-height:560px;overflow-y:auto}
#apps-table thead th{position:sticky;top:0;background:var(--panel);z-index:7}
#apps-table .frow td{position:sticky;top:40px;background:var(--panel);z-index:7}
#apps-table th.sortable{cursor:pointer}
.sarr{color:var(--accent);font-size:10px;margin-left:4px}
.frow input{width:100%;background:var(--inset);border:1px solid var(--border);color:var(--muted);border-radius:6px;padding:5px 6px;font-size:13px}
.companies{max-height:660px;overflow-y:auto}
.postable{max-height:440px;overflow-y:auto}
#pos-table{table-layout:fixed}
#pos-table th{position:relative}
#pos-table thead th{position:sticky;top:0;background:var(--panel);z-index:7}
#pos-table td{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#pos-table td:nth-child(2){white-space:normal}
#pos-table .rz{position:absolute;right:0;top:0;width:9px;height:100%;cursor:col-resize;z-index:8}
.statusslot{cursor:pointer;display:inline-block}
#pos-status-sel{background:var(--inset);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:6px 8px;font-size:13px}
.coform select,.coform textarea{background:var(--inset);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:8px 10px;font-size:13px;width:100%}
.posform{margin-top:18px;max-width:640px}
.posform input{width:100%;background:var(--inset);border:1px solid var(--border);color:var(--text);border-radius:8px;padding:9px 11px;font-size:14px}
</style>"""
rep('</style>', CSS, 1, 'css v3')

# ---------- Applications thead: sort + per-column filters + Status resizer (notes 10, 11) ----------
OLD_HEAD = """   <thead><tr><th style="width:var(--w1,16%)">Company<span class="rz" onmousedown="startResize(event,1)"></span></th><th style="width:var(--w2,13%)">Area<span class="rz" onmousedown="startResize(event,2)"></span></th><th>Position<span class="rz" onmousedown="startResize(event,3)"></span></th><th class="c4" style="width:var(--w4,13%)">Location<span class="rz" onmousedown="startResize(event,4)"></span></th><th class="c5" style="width:var(--w5,10%)">Published<span class="rz" onmousedown="startResize(event,5)"></span></th><th class="c6" style="width:var(--w6,10%)">Deadline<span class="rz" onmousedown="startResize(event,6)"></span></th><th style="width:var(--w7,10%)">Date<span class="rz" onmousedown="startResize(event,7)"></span></th><th style="width:var(--w8,12%)">Status</th></tr>
   <tr class="frow"><td></td><td><select id="f-area" onchange="renderApps()"><option>All</option></select></td><td></td><td class="c4"></td><td class="c5"></td><td class="c6"></td><td><select id="f-date" onchange="renderApps()"><option>All</option></select></td><td></td></tr></thead>"""
NEW_HEAD = """   <thead><tr><th class="sortable" onclick="setSort('company')" style="width:var(--w1,16%)">Company<span class="sarr" id="sarr-company"></span><span class="rz" onmousedown="startResize(event,1)"></span></th><th class="sortable" onclick="setSort('area')" style="width:var(--w2,13%)">Area<span class="sarr" id="sarr-area"></span><span class="rz" onmousedown="startResize(event,2)"></span></th><th class="sortable" onclick="setSort('position')" style="width:var(--w3,26%)">Position<span class="sarr" id="sarr-position"></span><span class="rz" onmousedown="startResize(event,3)"></span></th><th class="c4" style="width:var(--w4,13%)">Location<span class="rz" onmousedown="startResize(event,4)"></span></th><th class="c5" style="width:var(--w5,10%)">Published<span class="rz" onmousedown="startResize(event,5)"></span></th><th class="c6 sortable" onclick="setSort('deadline')" style="width:var(--w6,10%)">Deadline<span class="sarr" id="sarr-deadline"></span><span class="rz" onmousedown="startResize(event,6)"></span></th><th class="sortable" onclick="setSort('date')" style="width:var(--w7,10%)">Date<span class="sarr" id="sarr-date"></span><span class="rz" onmousedown="startResize(event,7)"></span></th><th class="sortable" onclick="setSort('status')" style="width:var(--w8,12%)">Status<span class="sarr" id="sarr-status"></span><span class="rz" onmousedown="startResize(event,8)"></span></th></tr>
   <tr class="frow"><td><select id="f-company" onchange="renderApps()"><option>All</option></select></td><td><select id="f-area" onchange="renderApps()"><option>All</option></select></td><td><input id="f-position" type="text" placeholder="Filter position..." oninput="renderApps()"></td><td class="c4"></td><td class="c5"></td><td class="c6"><select id="f-deadline" onchange="renderApps()"><option>All</option></select></td><td><select id="f-date" onchange="renderApps()"><option>All</option></select></td><td><select id="f-status" onchange="renderApps()"><option>All</option></select></td></tr></thead>"""
rep(OLD_HEAD, NEW_HEAD, 1, 'thead v3')

# ---------- renderApps replacement: sorting + all per-column filters (note 10) ----------
NEW_RENDERAPPS = r'''let sortKey = null, sortDir = 1;
function setSort(k){ if(sortKey===k){ sortDir = -sortDir; } else { sortKey = k; sortDir = 1; } renderApps(); }
const SORTVAL = { company:function(a){ return a[0].toLowerCase(); }, area:function(a){ return a[1].toLowerCase(); }, position:function(a){ return a[2].toLowerCase(); }, deadline:function(a){ return a[6]||""; }, date:function(a){ return a[4]||""; }, status:function(a){ return a[7].toLowerCase(); } };
function renderApps(){
  fillFilter("f-company",[...new Set(DATA.applications.map(a=>a[0]).filter(Boolean))].sort());
  fillFilter("f-area",[...new Set(DATA.applications.map(a=>a[1]).filter(Boolean))].sort());
  fillFilter("f-date",[...new Set(DATA.applications.map(a=>dslash(a[4])))].sort().reverse());
  fillFilter("f-deadline",[...new Set(DATA.applications.map(a=>dslash(a[6])).filter(Boolean))].sort());
  fillFilter("f-status",[...new Set(DATA.applications.map(a=>a[7]).filter(Boolean))].sort());
  const words = (document.getElementById("appsearch").value||"").toLowerCase().split(/\s+/).filter(Boolean);
  const fa = document.getElementById("f-area").value, fd = document.getElementById("f-date").value;
  const fc = document.getElementById("f-company").value, fp = (document.getElementById("f-position").value||"").toLowerCase();
  const fdl = document.getElementById("f-deadline").value, fs = document.getElementById("f-status").value;
  const rows = DATA.applications.map((a,i)=>({a:a, i:i})).filter(function(r){
    const a = r.a;
    if(chipStatus!=="All" && a[7]!==chipStatus) return false;
    if(fc!=="All" && a[0]!==fc) return false;
    if(fa!=="All" && a[1]!==fa) return false;
    if(fp && a[2].toLowerCase().indexOf(fp)===-1) return false;
    if(fdl!=="All" && dslash(a[6])!==fdl) return false;
    if(fd!=="All" && dslash(a[4])!==fd) return false;
    if(fs!=="All" && a[7]!==fs) return false;
    if(words.length){ const hay = (a[0]+" "+a[1]+" "+a[2]+" "+a[3]+" "+a[7]).toLowerCase(); if(!words.every(w=>hay.indexOf(w)>-1)) return false; }
    return true;
  });
  if(sortKey){ const g = SORTVAL[sortKey]; rows.sort(function(x,y){ const vx = g(x.a), vy = g(y.a); if(vx<vy) return -sortDir; if(vx>vy) return sortDir; return x.i-y.i; }); }
  const t = document.getElementById("apps-table");
  t.classList.toggle("hide-loc", !COLVIS.loc); t.classList.toggle("hide-pub", !COLVIS.pub); t.classList.toggle("hide-dl", !COLVIS.dl);
  document.getElementById("apps-body").innerHTML = rows.map(function(r){
    const a = r.a;
    return '<tr class="row'+(r.i===selApp?" sel":"")+'" onclick="selApp='+r.i+';renderApps()">'+
    "<td><b>"+esc(a[0])+"</b></td><td>"+esc(a[1])+"</td><td>"+esc(a[2])+'</td><td class="c4">'+esc(a[3])+'</td><td class="c5">'+dslash(a[5])+'</td><td class="c6">'+dslash(a[6])+"</td><td>"+dslash(a[4])+"</td><td>"+pill(a[7])+"</td></tr>";
  }).join("");
  document.getElementById("appcount").textContent = rows.length + (rows.length===1 ? " application" : " applications");
  ["company","area","position","deadline","date","status"].forEach(function(k){ const el = document.getElementById("sarr-"+k); if(el) el.textContent = (sortKey===k ? (sortDir>0 ? "\u25B2" : "\u25BC") : ""); });
  renderChips();
  renderAppDetail();
}
'''
i = h.find('function renderApps(){')
j = h.find('let editOpen')
assert i > 0 and j > i, 'renderApps boundaries not found'
h = h[:i] + NEW_RENDERAPPS + "\n" + h[j:]

# ---------- Daily Check positions table: id + resizers on every column (note 11) ----------
OLD_POSHEAD = """<div class="postable"><table><thead><tr><th style="width:22%">Area</th><th>Position</th><th style="width:14%">Date</th><th style="width:17%">Status</th></tr></thead><tbody>"""
NEW_POSHEAD = """<div class="postable"><table id="pos-table"><thead><tr><th style="width:var(--pw1,22%)">Area<span class="rz" onmousedown="startResizePos(event,1)"></span></th><th style="width:var(--pw2,44%)">Position<span class="rz" onmousedown="startResizePos(event,2)"></span></th><th style="width:var(--pw3,15%)">Date<span class="rz" onmousedown="startResizePos(event,3)"></span></th><th style="width:var(--pw4,19%)">Status<span class="rz" onmousedown="startResizePos(event,4)"></span></th></tr></thead><tbody>"""
rep(OLD_POSHEAD, NEW_POSHEAD, 1, 'pos thead v3')

# ---------- Appended script: pos-table resizing, status dropdown, forms (notes 11, 12, 15, 16) ----------
V3_SCRIPT = r'''</script>
<script>
/* ---- v3 (Round 2, notes 10-16) ---- */
let POSW = {};
function applyPosW(){
  const t = document.getElementById("pos-table"); if(!t) return;
  try{ const w = JSON.parse(localStorage.getItem("jt-demo-posw")||"{}"); Object.keys(w).forEach(function(k){ POSW[k]=w[k]; t.style.setProperty("--pw"+k, w[k]); }); }catch(e){}
}
function startResizePos(e, idx){
  e.preventDefault(); e.stopPropagation();
  const th = e.target.parentElement, table = document.getElementById("pos-table");
  const startX = e.clientX, startW = th.offsetWidth;
  function mv(ev){ const w = Math.max(46, startW + ev.clientX - startX); POSW[idx] = w+"px"; table.style.setProperty("--pw"+idx, w+"px"); }
  function up(){ document.removeEventListener("mousemove", mv); document.removeEventListener("mouseup", up); try{ localStorage.setItem("jt-demo-posw", JSON.stringify(POSW)); }catch(e){} }
  document.addEventListener("mousemove", mv); document.addEventListener("mouseup", up);
}
const _resetColsV2 = resetCols;
resetCols = function(){
  _resetColsV2();
  POSW = {}; try{ localStorage.removeItem("jt-demo-posw"); }catch(e){}
  const t = document.getElementById("pos-table"); if(t){ [1,2,3,4].forEach(function(i){ t.style.removeProperty("--pw"+i); }); }
};
/* Note 12: click the status in the position detail to change it in place */
function renderPosStatusSlot(){
  const slot = document.getElementById("pos-status-slot"); if(!slot) return;
  const p = posList()[selPos]; if(!p) return;
  slot.innerHTML = '<span class="statusslot" onclick="editPosStatus()" title="Click to change status">' + pill(p[6]) + ' <span class="small muted">&#9662;</span></span>';
}
function editPosStatus(){
  const slot = document.getElementById("pos-status-slot"); if(!slot) return;
  const p = posList()[selPos]; if(!p) return;
  const opts = [""].concat(STATUSES);
  slot.innerHTML = '<select id="pos-status-sel" onchange="applyPosStatus(this.value)" onblur="renderPosStatusSlot()">' +
    opts.map(function(s){ return '<option value="'+s+'"'+(s===(p[6]||"")?" selected":"")+'>'+(s||"Noted")+'</option>'; }).join("") + '</select>';
  const sel = document.getElementById("pos-status-sel"); if(sel) sel.focus();
}
function applyPosStatus(v){
  const p = posList()[selPos]; if(!p) return;
  p[6] = v || null;
  if(v){
    let a = p[7] ? DATA.applications.find(function(x){ return x[10]===p[7]; }) : null;
    if(a){ a[7] = v; a[8] = todayISO(); }
    else {
      const c = DATA.companies.find(function(x){ return x.id===selCompany; });
      DATA.applications.unshift([c ? c.name : "", p[1]||"", p[2], p[3], todayISO(), "", "", v, todayISO(), p[4], p[7], "", "", ""]);
    }
  }
  saveData(); renderCompanies(); renderCompany();
}
function injectPosExtras(){
  const pd = document.querySelector("#dcpanel .posdetail"); if(!pd) return;
  const p = posList()[selPos]; if(!p) return;
  const row = document.createElement("div");
  row.className = "kv";
  row.innerHTML = '<div class="k">Status (click to change)</div><span id="pos-status-slot"></span>';
  pd.insertBefore(row, pd.children[1] || null);
  renderPosStatusSlot();
}
/* Note 16: proper add-a-position form */
let addPosOpen = false;
function injectPosForm(){
  const panel = document.getElementById("dcpanel"); if(!panel) return;
  const div = document.createElement("div");
  if(!addPosOpen){
    div.innerHTML = '<div style="margin-top:16px"><button class="btn ghost" onclick="addPosOpen=true;renderCompany()">+ Add a position</button></div>';
  } else {
    div.innerHTML = '<div class="posform"><div class="secthead" style="margin-top:0">Add a position</div>' +
     '<div class="grid2"><div class="kv"><div class="k">Role title (required)</div><input id="np-title" type="text"></div>' +
     '<div class="kv"><div class="k">Area</div><input id="np-area" type="text" placeholder="e.g. Structuring"></div></div>' +
     '<div class="grid2"><div class="kv"><div class="k">Location</div><input id="np-loc" type="text"></div>' +
     '<div class="kv"><div class="k">Salary (as posted, if stated)</div><input id="np-sal" type="text" placeholder="e.g. $100 - $100"></div></div>' +
     '<div class="grid2"><div class="kv"><div class="k">Date found</div><input id="np-date" type="date"></div>' +
     '<div class="kv"><div class="k">Job posting link</div><input id="np-url" type="text" placeholder="https://..."></div></div>' +
     '<div style="margin-top:6px"><button class="btn" onclick="submitPosForm()">Add position</button> ' +
     '<button class="btn ghost" onclick="addPosOpen=false;renderCompany()">Cancel</button></div></div>';
  }
  panel.appendChild(div);
  if(addPosOpen){ const d = document.getElementById("np-date"); if(d && !d.value) d.value = todayISO(); }
}
function submitPosForm(){
  const t = document.getElementById("np-title").value.trim();
  if(!t){ alert("Give the position a title first."); return; }
  const dv = document.getElementById("np-date").value || todayISO();
  DATA.positions.unshift([selCompany, document.getElementById("np-area").value.trim(), t,
    document.getElementById("np-loc").value.trim(), document.getElementById("np-sal").value.trim(),
    dv, null, document.getElementById("np-url").value.trim()]);
  selPos = 0; addPosOpen = false; saveData(); renderCompanies(); renderCompany();
}
/* Note 15: add-company as a proper form (name is the only required field) */
function addCoHTML(){
  if(!addCoOpen) return '<div class="addco"><button class="btn ghost" onclick="addCoOpen=true;renderCompanies()">+ Add company</button></div>';
  return '<div class="addco coform">' +
   '<input id="nc-name" type="text" placeholder="Company name (required)">' +
   '<input id="nc-url" type="text" placeholder="Careers / listing page link (https://...)">' +
   '<label class="small muted">Login status <select id="nc-login"><option>Not set up</option><option>Saved</option></select></label>' +
   '<textarea id="nc-notes" rows="2" placeholder="Notes"></textarea>' +
   '<div><button class="btn" onclick="addCompany()">Add company</button> <button class="btn ghost" onclick="addCoOpen=false;renderCompanies()">Cancel</button></div></div>';
}
function addCompany(){
  const name = document.getElementById("nc-name").value.trim();
  if(!name){ alert("Give the company a name first."); return; }
  const url = document.getElementById("nc-url").value.trim();
  const login = document.getElementById("nc-login").value;
  const notes = document.getElementById("nc-notes").value.trim();
  const id = DATA.companies.reduce(function(m,c){ return Math.max(m,c.id); },0)+1;
  const now = new Date();
  const lc = String(now.getDate()).padStart(2,"0")+" "+MONTHS[now.getMonth()]+" "+now.getFullYear();
  DATA.companies.push({name:name, url:url, login:login, notes:notes, last_checked:lc, count:0, id:id});
  selCompany = id; selPos = 0; addCoOpen = false; saveData(); renderCompanies(); renderCompany();
}
/* Wrap renderCompany so every render restores pos-table widths and injects the v3 extras */
const _renderCompanyV2 = renderCompany;
renderCompany = function(){ _renderCompanyV2(); applyPosW(); injectPosExtras(); injectPosForm(); };
renderCompany();
</script>'''
rep('</script>\n</body></html>', V3_SCRIPT + '\n</body></html>', 1, 'v3 script')

open(PATH, 'w', encoding='utf-8').write(h)
print('patch_v3 applied. size', len(orig), '->', len(h))
