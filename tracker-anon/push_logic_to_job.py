#!/usr/bin/env python3
"""Push the anonymization logic + anonymized demo set into the PRIVATE job repo."""
import json, subprocess, os

CLI = "/opt/hatch/bin/github"
DST = os.path.expanduser("~/workspace/tracker-anon")

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

files = [
    {"path": "tracker-anon/README.md", "content":
     "# Anonymized demo set\n\n"
     "Scripts and outputs used to build the public demo of the job tracker.\n\n"
     "- `anonymize.py` builds an anonymized, trimmed copy of the tracker data "
     "(invented names and companies, every salary set to $100, dates shifted, links replaced) "
     "and a patched `build.py` that renders it.\n"
     "- `anonymize_contacts.py` builds the anonymized LinkedIn contacts examples.\n"
     "- `publish.py` publishes the anonymized set to the website repo under docs/job-tracker/.\n"
     "- The remaining files are the anonymized outputs (data exports, page, contacts CSV).\n"
     "Live demo: https://ronu.one/job-tracker/\n"},
    {"path": "tracker-anon/anonymize.py", "content": read(f"{DST}/anonymize.py")},
    {"path": "tracker-anon/anonymize_contacts.py", "content": read(f"{DST}/anonymize_contacts.py")},
    {"path": "tracker-anon/publish.py", "content": read(f"{DST}/publish.py")},
    {"path": "tracker-anon/push_logic_to_job.py", "content": read(f"{DST}/push_logic_to_job.py")},
    {"path": "tracker-anon/build.py", "content": read(f"{DST}/build.py")},
    {"path": "tracker-anon/patch_demo.py", "content": read(f"{DST}/patch_demo.py")},
    {"path": "tracker-anon/patch_v2.py", "content": read(f"{DST}/patch_v2.py")},
    {"path": "tracker-anon/patch_v3.py", "content": read(f"{DST}/patch_v3.py")},
    {"path": "tracker-anon/patch_v4.py", "content": read(f"{DST}/patch_v4.py")},
    {"path": "tracker-anon/page-feedback-notes.md", "content": read(f"{DST}/page-feedback-notes.md")},
    {"path": "tracker-anon/sheet-Applications.json", "content": read(f"{DST}/sheet-Applications.json")},
    {"path": "tracker-anon/sheet-Companies.json", "content": read(f"{DST}/sheet-Companies.json")},
    {"path": "tracker-anon/sheet-DailyCheck.json", "content": read(f"{DST}/sheet-DailyCheck.json")},
    {"path": "tracker-anon/tracker-overrides.json", "content": read(f"{DST}/tracker-overrides.json")},
    {"path": "tracker-anon/LinkedIn_Contacts_Anonymized.csv", "content": read(f"{DST}/LinkedIn_Contacts_Anonymized.csv")},
    {"path": "tracker-anon/Job Applications Tracker - HTML Copy (Anonymized).html",
     "content": read(f"{DST}/Job Applications Tracker - HTML Copy (Anonymized).html")},
]
MSG = "Add tracker-anon: anonymization logic, publish script and anonymized demo outputs"
# Chunk the push: each call's JSON argument must stay under the OS per-argument limit.
chunks, cur, size = [], [], 0
for f in files:
    n = len(f["content"]) + len(f["path"]) + 40
    if cur and size + n > 60000:
        chunks.append(cur); cur, size = [], 0
    cur.append(f); size += n
if cur:
    chunks.append(cur)
for i, ch in enumerate(chunks, 1):
    args = {"owner": "the-reno", "repo": "job", "branch": "main", "files": ch,
            "message": f"{MSG} (part {i}/{len(chunks)})" if len(chunks) > 1 else MSG}
    r = subprocess.run([CLI, "call-tool", "--name", "push_files", "--arguments-json", json.dumps(args)],
                       capture_output=True, text=True)
    ok = '"isError":true' not in r.stdout and r.returncode == 0
    print(("OK  " if ok else "FAIL"), f"part {i}/{len(chunks)}", "|", len(ch), "files | rc:", r.returncode)
    if not ok:
        print(r.stdout[:300]); raise SystemExit(1)
print("push_logic_to_job: all parts pushed")
