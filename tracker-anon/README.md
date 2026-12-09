# Anonymized demo set

Scripts and outputs used to build the public demo of the job tracker.

- `anonymize.py` builds an anonymized, trimmed copy of the tracker data (invented names and companies, every salary set to $100, dates shifted, links replaced) and a patched `build.py` that renders it.
- `anonymize_contacts.py` builds the anonymized LinkedIn contacts examples.
- `publish.py` publishes the anonymized set to the website repo under docs/job-tracker/.
- The remaining files are the anonymized outputs (data exports, page, contacts CSV).
Live demo: https://ronu.one/job-tracker/
