#!/usr/bin/env python3
"""Bug-fix pass v4 for the anonymized demo page, after the live browser test
of Dec 9, 2026 (6/8 items passed; three defects confirmed and reproduced
locally in Chrome 160 via puppeteer):

 1. COLUMN RESIZING (top priority). Two root causes:
    a) With table-layout:fixed and the other columns in %, setting one
       column's width var in px makes the browser redistribute the slack
       across all columns, so the dragged column renders far off the stored
       px (Company stored 259px rendered 373px) and the LAST column barely
       moves (stored 75px rendered 109px) because it absorbs the remainder.
    b) A drag that starts and ends on the same header fires a click on
       mouseup, toggling the sort.
    Fix: beginColDrag() freezes every visible column at its rendered px
    width, then trades width with the neighbouring visible column (next,
    or previous for the last column) so the fixed-layout total is constant
    and every width is honoured exactly. The handle is widened to straddle
    the border (16px, right:-6px), the body gets col-resize cursor and
    user-select:none during the drag, and a capture-phase click suppressor
    swallows the click that follows a drag.
 2. STATUS SINGLE SOURCE OF TRUTH. A position's status lived in two
    stores (position p[6] and the linked application a[7]) and the
    Applications-view writer (autoStatus) updated only the application, so
    Daily Check kept showing the old status (reproduced: app set to
    Interview, Daily Check still showed Found). Fix: posStatus(p) derives
    a position's effective status from its linked application when one
    exists, and every render (table pill, counts, detail slot) goes
    through it; autoStatus now also syncs the linked position rows.
 3. RESET DEMO. The old control only removed jt-demo-v1, was gated behind
    a confirm() (which automation/headless browsers dismiss, so the reset
    silently never ran), and left the column-width keys behind
    (reproduced: jt-demo-colw and jt-demo-posw survived a reset). Fix:
    the shipped dataset is kept as a pristine SEED_DATA constant and
    resetDemo() removes EVERY jt-demo* key, re-seeds jt-demo-v1 with
    exactly the shipped dataset (4 companies, 15 positions, 7
    applications) and reloads. No confirm(), so it always runs.
Run AFTER patch_demo.py, patch_v2.py and patch_v3.py on the anonymized build.
"""
import sys

PATH = '/home/hatch/workspace/tracker-anon/Job Applications Tracker - HTML Copy (Anonymized).html'
h = open(PATH, encoding='utf-8').read()
orig = h

def rep(old, new, count=1, label=''):
    global h
    assert h.count(old) == count, f'{label}: anchor count {h.count(old)} != {count}'
    h = h.replace(old, new)

# ---------- 3a) Pristine seed + loader + resetDemo (first script block) ----------
rep('let DATA = (function(){ try{ const s = localStorage.getItem("jt-demo-v1"); if(s){ return JSON.parse(s); } }catch(e){} return ',
    'const SEED_DATA = ', 1, 'loader prefix')
rep('}})();\nfunction saveData(){',
    '};\n'
    'let DATA = (function(){ try{ const s = localStorage.getItem("jt-demo-v1"); if(s){ return JSON.parse(s); } }catch(e){} return JSON.parse(JSON.stringify(SEED_DATA)); })();\n'
    'function resetDemo(){ try{ Object.keys(localStorage).filter(function(k){ return k.indexOf("jt-demo")===0; }).forEach(function(k){ localStorage.removeItem(k); }); localStorage.setItem("jt-demo-v1", JSON.stringify(SEED_DATA)); }catch(e){} location.reload(); }\n'
    'function linkedApp(p){ if(!p || !p[7]) return null; return DATA.applications.find(function(a){ return a[10]===p[7]; }) || null; }\n'
    'function posStatus(p){ const a = linkedApp(p); return a ? a[7] : (p ? (p[6]||null) : null); }\n'
    'function saveData(){', 1, 'loader suffix + resetDemo + status helpers')
rep('''onclick="if(confirm('Reset the demo to its original data?')){localStorage.removeItem('jt-demo-v1');location.reload();}"''',
    'onclick="resetDemo()"', 1, 'reset button')

# ---------- 2) Status: all Daily Check renders derive via posStatus ----------
rep('pos.filter(p=>!p[6]).length', 'pos.filter(p=>!posStatus(p)).length', 1, 'dc counts')
rep('pill(x[6])', 'pill(posStatus(x))', 1, 'dc table pill')
rep('pill(p[6])', 'pill(posStatus(p))', 1, 'dc slot pill')
rep('(s===(p[6]||"")?" selected":"")', '(s===(posStatus(p)||"")?" selected":"")', 1, 'dc slot select value')
rep('function autoStatus(v){ const a = DATA.applications[selApp]; if(!a) return; if(v!==a[7]){ a[7]=v; a[8]=todayISO(); } saveData(); renderApps(); }',
    'function autoStatus(v){ const a = DATA.applications[selApp]; if(!a) return; if(v!==a[7]){ a[7]=v; a[8]=todayISO(); DATA.positions.forEach(function(p){ if(p[7] && p[7]===a[10]) p[6]=v; }); } saveData(); renderApps(); }',
    1, 'autoStatus syncs positions')

# ---------- 1a) Wider, border-straddling handles ----------
rep('#apps-table .rz{position:absolute;right:0;top:0;width:9px;height:100%;cursor:col-resize}',
    '#apps-table .rz{position:absolute;right:-6px;top:0;width:16px;height:100%;cursor:col-resize;z-index:9}',
    1, 'apps rz css')
rep('#pos-table .rz{position:absolute;right:0;top:0;width:9px;height:100%;cursor:col-resize;z-index:8}',
    '#pos-table .rz{position:absolute;right:-6px;top:0;width:16px;height:100%;cursor:col-resize;z-index:9}',
    1, 'pos rz css')

# ---------- 1b) Replace both drag implementations with the shared helper ----------
OLD_STARTRESIZE = '''function startResize(e, idx){
  e.preventDefault(); e.stopPropagation();
  const th = e.target.parentElement, table = document.getElementById("apps-table");
  const startX = e.clientX, startW = th.offsetWidth;
  function mv(ev){ const w = Math.max(50, startW + ev.clientX - startX); COLW[idx] = w+"px"; table.style.setProperty("--w"+idx, w+"px"); }
  function up(){ document.removeEventListener("mousemove", mv); document.removeEventListener("mouseup", up); saveColW(); }
  document.addEventListener("mousemove", mv); document.addEventListener("mouseup", up);
}'''
rep(OLD_STARTRESIZE, 'function startResize(e, idx){ beginColDrag(e, "apps-table", "--w", COLW, saveColW); }', 1, 'startResize')

OLD_STARTRESIZEPOS = '''function startResizePos(e, idx){
  e.preventDefault(); e.stopPropagation();
  const th = e.target.parentElement, table = document.getElementById("pos-table");
  const startX = e.clientX, startW = th.offsetWidth;
  function mv(ev){ const w = Math.max(46, startW + ev.clientX - startX); POSW[idx] = w+"px"; table.style.setProperty("--pw"+idx, w+"px"); }
  function up(){ document.removeEventListener("mousemove", mv); document.removeEventListener("mouseup", up); try{ localStorage.setItem("jt-demo-posw", JSON.stringify(POSW)); }catch(e){} }
  document.addEventListener("mousemove", mv); document.addEventListener("mouseup", up);
}'''
rep(OLD_STARTRESIZEPOS, 'function startResizePos(e, idx){ beginColDrag(e, "pos-table", "--pw", POSW, savePosW); }', 1, 'startResizePos')

# ---------- 1c) Appended v4 block: shared drag engine + click suppression ----------
V4_BLOCK = r'''</script>
<style>.rz:hover{background:rgba(143,180,236,.28)}</style>
<script>
/* ---- v4 bug fixes: robust column dragging ---- */
window.__rzUntil = 0;
document.addEventListener("click", function(e){ if(window.__rzUntil && Date.now() < window.__rzUntil){ e.preventDefault(); e.stopPropagation(); } }, true);
function savePosW(){ try{ localStorage.setItem("jt-demo-posw", JSON.stringify(POSW)); }catch(e){} }
function beginColDrag(e, tableId, prefix, store, saveFn){
  e.preventDefault(); e.stopPropagation();
  const handle = e.target;
  const th = handle.closest ? handle.closest("th") : handle.parentElement;
  const table = document.getElementById(tableId);
  if(!th || !table) return;
  const ths = Array.prototype.slice.call(table.querySelectorAll("thead tr:first-child th"));
  const di = ths.indexOf(th); if(di < 0) return;
  /* Read ALL rendered widths first, then write: interleaving reads and
     writes corrupts the capture, because fixing one column to px changes
     the percentage slack of the columns not yet read. */
  const widths = ths.map(function(t){ return t.offsetWidth; });
  const visible = widths.map(function(w){ return w > 0; });
  /* Freeze every visible column at its rendered px width: with
     table-layout:fixed the widths are then honoured exactly, because
     their total stays equal to the table width (no slack to redistribute). */
  ths.forEach(function(t, i){ if(visible[i]){ store[i+1] = widths[i] + "px"; table.style.setProperty(prefix + (i+1), store[i+1]); } });
  /* Compensation neighbour: next visible column, else the previous one
     (the last column trades width with its left neighbour). */
  let ni = -1;
  for(let i = di + 1; i < ths.length; i++){ if(visible[i]){ ni = i; break; } }
  if(ni < 0){ for(let i = di - 1; i >= 0; i--){ if(visible[i]){ ni = i; break; } } }
  if(ni < 0) return;
  const startX = e.clientX;
  const startD = widths[di], startN = widths[ni], total = startD + startN;
  const prevCursor = document.body.style.cursor, prevSelect = document.body.style.userSelect;
  document.body.style.cursor = "col-resize"; document.body.style.userSelect = "none";
  function mv(ev){
    let w = startD + (ev.clientX - startX);
    w = Math.max(46, Math.min(total - 46, w));
    store[di+1] = w + "px"; table.style.setProperty(prefix + (di+1), store[di+1]);
    store[ni+1] = (total - w) + "px"; table.style.setProperty(prefix + (ni+1), store[ni+1]);
  }
  function up(){
    document.removeEventListener("mousemove", mv); document.removeEventListener("mouseup", up);
    document.body.style.cursor = prevCursor; document.body.style.userSelect = prevSelect;
    window.__rzUntil = Date.now() + 350; /* swallow the click the drag would otherwise fire */
    saveFn();
  }
  document.addEventListener("mousemove", mv); document.addEventListener("mouseup", up);
}
</script>
</body></html>'''
rep('</script>\n</body></html>', V4_BLOCK, 1, 'v4 block')

open(PATH, 'w', encoding='utf-8').write(h)
print('patch_v4 applied. size', len(orig), '->', len(h))
