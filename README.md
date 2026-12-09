# Job Application Automation — project copy

Private cloud copy of Rafael Reno's job application system, pushed December 9, 2026.
This repository holds the complete working system in text form: code, data exports,
resume sources, playbooks and manuals. The rendered resume PDFs live in the Google
Drive folder "Job Application Automation" (and its Replica subfolder); every PDF
rebuilds from the sources and build scripts in `job-automation/`.

## Structure

- `tracker-html/` — the standalone HTML tracker.
  - `build.py` builds the tracker page from the Sheet exports (`sheet-Applications.json`,
    `sheet-Companies.json`, `sheet-DailyCheck.json`) plus `tracker-overrides.json`
    for the rows that live only in the tracker.
  - `check.py` renders visual check pages; `manual.html` is the source of the
    Job Applications System Manual; `build-report-2026-12-09.md` is the first
    wired build report; `replicate.py` built the Drive replica folder.
  - `Job Applications Tracker - HTML Copy.html` is the built page (Dec 9, 2026 snapshot).
- `job-automation/` — the application machinery.
  - `resume-*.md` — tailored resume sources, one per position.
  - `Target Role - *.md` — position sheets: posting facts, fit notes, honest gaps.
  - `build_resume*.py` — per-role PDF build scripts (HTML/CSS rendered with WeasyPrint),
    all following the approved Goldman Sachs layout standard.
  - `site-playbooks.md` — per-portal operating notes, read before every fill,
    updated after every fill.
  - `job-application-process-manual.txt` — the working process manual.
  - `goldman-outreach.md`, `next-positions.md` — drafts and working notes.
- `custom-skills/job_application_workflow/SKILL.md` — the reusable workflow skill
  ("Prepare a job application") that orders the whole process.

## Rules of the system (summary)

1. The company's own posting is the source of record for every role.
2. Every tailored resume is checked page by page against the approved Goldman
   Sachs PDF before delivery. No em dashes in documents.
3. Logins are set up when a company joins the watchlist; passwords are set and
   saved only by Rafael; applications stop at review and Rafael submits.
4. The Google Sheet "Job Applications Database" is the database of record;
   the tracker mirrors it.
