# Tracker wiring: Sheet → HTML build (Dec 9, 2026)

`build.py` no longer carries hardcoded data. It reads the three JSON exports
of the Job Applications Database Sheet (refreshed from the live Sheet on
Dec 9, 2026, ~6:10 PM ET) and merges them into the tracker HTML:

- Companies: name, listing URL, login, notes, last checked (per company).
  Position counts are recomputed (the Sheet's own count column was stale).
- Applications: all 14 fields; newest first (date found desc, Sheet ID desc).
- Daily Check: noted positions, in both the 6-column shape and the
  10-column Natixis shape (Area in col B, URL in col I, Notes in col J).
- Positions = Daily Check rows ∪ applications, matched by posting URL
  (Deutsche Bank job ids live in the URL fragment, so the fragment is
  part of the match key).

Result of the first wired build: 26 companies, 51 positions, 22 applications.
Applications order is identical to the old hardcoded build.

## What the wiring caught (drift the old build had)

- SMBC Global Sponsor Coverage, VP was in the Sheet's Daily Check tab but
  missing from the tracker. It now appears (SMBC count 2 → 3).
- CastleOak and Corpay next steps in the Sheet record the confirmation
  emails (12:24 PM and 9:18 AM ET Dec 9); the old build still said "not
  yet in Gmail".
- First Citizens status date corrected to 2026-11-13 (was 2026-12-08).
- Deutsche Bank count recomputed to 8 (Sheet column said 5).

## Deliberate overrides (tracker-overrides.json)

- Two "Found" applications live only in the tracker, not in the Sheet
  Applications tab: MUFG LatAm Planning & Portfolio Management
  Administrator and Scotiabank Associate Director, Loan Capital Markets
  LatAm.
- One noted position lives only in the tracker: Vanguard Senior Emerging
  Markets Trader (the Sheet's Daily Check tab has only a fragment row
  for it, company and area in columns I–J, no title or URL).
- Areas for six noted positions, because the Daily Check tab has no Area
  column on its 6-column rows: Deutsche Bank SRM LATAM (Wealth
  Management), two Deutsche GEM Financing Traders (EM Trading), Mizuho
  Global Subsidiary Coverage (Corporate Banking), SMBC Project Finance
  (Project Finance), Scotiabank Counterparty Credit Risk LATAM Lead
  (Credit Risk).

## Still to fix in the Sheet (build.py only reports these)

- Four Citi roles: the Applications tab standardises the salary to
  $170,000–$300,000 while Daily Check has the precise posted ranges
  (Brazil Lead $175,840–$263,760; Fixed Income Structurer
  $200,000–$300,000; Banker VP Multinationals $200,000–$225,000;
  Commercial Bank FX Salesperson $175,000–$300,000). Daily Check shows
  the precise range; the two tabs disagree until the Sheet is reconciled.
- Two fragment rows at the bottom of the Daily Check tab (Vanguard /
  EM Trading and MUFG / Corporate Banking in columns I–J only).
- The Deutsche Bank application URL in the Sheet carries a LinkedIn
  tracking fragment (?test.html?kid=linkedinjobwrap); build.py strips it
  when building.
- Titles differ between tabs for the same role (Daily Check wording wins
  in Daily Check, e.g. "Payables Finance Fee Income & Infrastructure
  Monetization, Director" vs "Director, Payables Finance..." in
  Applications; same for Curtiss-Wright "Treasury Analyst, Sr (JR14158)"
  and Deutsche "Flow FX LATAM, Global Emerging Markets Local Markets FX
  Trader (Director)").
- Company notes in the Sheet are shorter than the tracker's old wording
  (Balyasny, Bank of America, Corpay, Customers Bank, HSBC, JPMorgan,
  Natixis, PNC, Santander, Vanguard).

## Backups

- `build.py.2026-12-09.bak`: the old hardcoded build script (the old HTML
  is reproducible from it).
- To re-run after a Sheet change: refresh the three `sheet-*.json`
  exports, then `python3 build.py`. Every override and conflict is
  printed on each run.
