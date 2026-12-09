#!/usr/bin/env python3
"""Publish the ANONYMIZED demo set to the public website repo (the-reno.github.io)."""
import json, subprocess, os

CLI = "/opt/hatch/bin/github"
DST = os.path.expanduser("~/workspace/tracker-anon")

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()

files = [
    {"path": "docs/job-tracker/index.html", "content": read(f"{DST}/Job Applications Tracker - HTML Copy (Anonymized).html")},
    {"path": "docs/job-tracker/data/sheet-Applications.json", "content": read(f"{DST}/sheet-Applications.json")},
    {"path": "docs/job-tracker/data/sheet-Companies.json", "content": read(f"{DST}/sheet-Companies.json")},
    {"path": "docs/job-tracker/data/sheet-DailyCheck.json", "content": read(f"{DST}/sheet-DailyCheck.json")},
    {"path": "docs/job-tracker/data/tracker-overrides.json", "content": read(f"{DST}/tracker-overrides.json")},
    {"path": "docs/job-tracker/LinkedIn_Contacts_Anonymized.csv", "content": read(f"{DST}/LinkedIn_Contacts_Anonymized.csv")},
]
args = {"owner": "the-reno", "repo": "the-reno.github.io", "branch": "main",
        "files": files, "message": "Add anonymized job tracker demo under /job-tracker/ (fictional names, salaries set to 100)"}
r = subprocess.run([CLI, "call-tool", "--name", "push_files", "--arguments-json", json.dumps(args)],
                   capture_output=True, text=True)
print("rc:", r.returncode)
print(r.stdout[:400])
