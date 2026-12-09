#!/usr/bin/env python3
"""Replicate the whole job applications system into a new folder inside the Drive project folder."""
import json, subprocess, os, sys

CLI = "/opt/hatch/bin/hatch_gws_cli"
ROOT_PARENT = "1HyzCV8LusSFday52Zt-cK9FB5CdUEosi"
LOCAL = os.path.expanduser("~/workspace/job-automation")

def run(args, body=None):
    cmd = [CLI] + args
    if body is not None:
        cmd += ["--json", json.dumps(body)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAIL", args[:3], r.stdout[:200], r.stderr[:200]); return None
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"raw": r.stdout}

def mkdir(name, parent):
    d = run(["drive", "files", "create"], {"name": name, "parents": [parent], "mimeType": "application/vnd.google-apps.folder"})
    fid = d.get("id")
    print("folder:", name, fid)
    return fid

def copy_file(fid, name, parent):
    d = run(["drive", "files", "copy", "--params", json.dumps({"fileId": fid})], {"name": name, "parents": [parent]})
    ok = bool(d and d.get("id"))
    print("copy", "OK" if ok else "FAIL", name)
    return ok

def upload(path, parent, name=None):
    name = name or os.path.basename(path)
    d = run(["drive", "files", "create", "--upload", path], {"name": name, "parents": [parent]})
    ok = bool(d and d.get("id"))
    print("upload", "OK" if ok else "FAIL", name)
    return ok

# --- structure ---
root = mkdir("Job Applications System - Replica 2026-12-09", ROOT_PARENT)
sub = {
    "01": mkdir("01 - Tracker and Database", root),
    "02": mkdir("02 - Resumes", root),
    "03": mkdir("03 - Position Sheets", root),
    "04": mkdir("04 - Playbooks, Skill and Build Sources", root),
    "05": mkdir("05 - Reference", root),
}

# --- classify and copy Drive files ---
lst = run(["drive", "files", "list", "--params", json.dumps({"q": f"'{ROOT_PARENT}' in parents and trashed=false", "fields": "files(id,name,mimeType)", "pageSize": 100})])
files = lst.get("files", [])
counts = {"01": 0, "02": 0, "03": 0, "05": 0}
drive_target_names = set()
for f in files:
    n = f["name"]
    if n in ("Job Applications Database", "Job Application Process Manual") or n.endswith("System Manual.pdf") or "HTML Copy" in n:
        tgt = "01"
    elif n.startswith("Rafael Reno - ") or n == "Rafael_Reno_Derivatives_Resume.pdf":
        tgt = "02"
    elif n.startswith("Target Role - ") or n.startswith("Why Anthropic") or n.startswith("Resume - Tailored"):
        tgt = "03"; drive_target_names.add(n)
    elif n.endswith(".csv"):
        tgt = "05"
    else:
        print("skip unclassified:", n); continue
    if copy_file(f["id"], n, sub[tgt]):
        counts[tgt] += 1

# --- local-only position sheets into 03 ---
local_targets = [x for x in os.listdir(LOCAL) if x.startswith("Target Role - ") and x.endswith(".md")]
for x in sorted(local_targets):
    if x not in drive_target_names:
        if upload(os.path.join(LOCAL, x), sub["03"]):
            counts["03"] += 1
for extra in ["goldman-latam-structuring-vp.md"]:
    p = os.path.join(LOCAL, extra)
    if os.path.exists(p) and upload(p, sub["03"]):
        counts["03"] += 1

# --- 04: playbooks, skill, sources, build scripts ---
n04 = 0
for x in ["site-playbooks.md", "job-application-process-manual.txt"]:
    if upload(os.path.join(LOCAL, x), sub["04"]):
        n04 += 1
if upload(os.path.expanduser("~/workspace/custom-skills/job_application_workflow/SKILL.md"), sub["04"], "Skill - job_application_workflow - SKILL.md"):
    n04 += 1
for x in sorted(os.listdir(LOCAL)):
    if (x.startswith("resume-") and x.endswith(".md")) or (x.startswith("build_resume") and x.endswith(".py")):
        if upload(os.path.join(LOCAL, x), sub["04"]):
            n04 += 1
if upload(os.path.expanduser("~/workspace/tracker-html/build.py"), sub["04"], "Tracker HTML - build.py"):
    n04 += 1
counts["04"] = n04

# --- 05: reference extras ---
for x in ["goldman-outreach.md", "next-positions.md", "smbc-corporate-risk-solutions-vp.md"]:
    p = os.path.join(LOCAL, x)
    if os.path.exists(p) and upload(p, sub["05"]):
        counts["05"] += 1

print("ROOT:", root)
print("COUNTS:", counts)
print("DONE")
