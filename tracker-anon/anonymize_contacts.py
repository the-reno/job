#!/usr/bin/env python3
"""Anonymized, few-examples version of the LinkedIn contacts export.
Real names, companies and profile URLs replaced; dates shifted like the tracker demo."""
import csv, os, random, re
from datetime import date, timedelta

SRC = os.path.expanduser("~/workspace/linkedin-contacts/Rafael_LinkedIn_Contacts_2026-09-29.csv")
DST = os.path.expanduser("~/workspace/tracker-anon/LinkedIn_Contacts_Anonymized.csv")
random.seed(20261209)
SHIFT = timedelta(days=73)
KEEP = 12

KNOWN = {
    "ANZ": "Harborline Bank", "MUFG": "Atlas North", "MUFG Bank": "Atlas North",
    "Citibank": "Northbridge Bank", "Citi": "Northbridge Bank", "Citi Brasil": "Northbridge Bank",
    "HSBC": "Granite Peak Bank", "JPMorgan": "Kingsway Markets", "JPMorgan Chase": "Kingsway Markets",
    "BNP Paribas": "Verdant Capital", "Bradesco": "Summit Vale Bank", "Goldman Sachs": "Sterling & Vance",
    "Deutsche Bank": "Cobalt Ridge Bank", "Morgan Stanley": "Harborline Capital",
    "Bank of America": "Union Harbor Bank", "Santander": "Summit Vale", "Natixis": "Verdant Capital",
    "Mizuho": "Oakline Bank", "Scotiabank": "Redwood Atlantic", "Standard Chartered": "Fairmont Sterling",
    "SMBC": "Meridian Trust", "XP Investimentos": "Foxglove Markets", "XP Inc.": "Foxglove Markets",
    "PMC Treasury": "Marlowe & Finch", "Lloyds TSB": "Elmsworth Bank", "Novartis": "Silverline Health",
}
PRE = ["North", "Harbor", "Sterling", "Atlas", "Granite", "Cobalt", "Summit", "Verdant",
       "Pinnacle", "Elmsworth", "Kingsway", "Redwood", "Marlowe", "Beacon", "Union", "Lakefront"]
SUF = ["Bank", "Capital", "Markets", "Financial", "Group", "Partners", "Trust", "Advisors"]
_company_map = dict(KNOWN)
_used_fake = set(KNOWN.values())
def fake_company(real):
    if not real:
        return ""
    if real not in _company_map:
        for _ in range(200):
            cand = random.choice(PRE) + " " + random.choice(SUF)
            if cand not in _used_fake:
                _used_fake.add(cand)
                _company_map[real] = cand
                break
        else:
            _company_map[real] = "Example Company"
    return _company_map[real]

FIRST = ["Daniel", "Marco", "Lucas", "Kevin", "Sarah", "Emma", "James", "Priya", "Tomas", "Ana",
         "Michael", "Sofia", "David", "Laura", "Ken", "Julia", "Peter", "Nina", "Omar", "Grace"]
LAST = ["Costa", "Almeida", "Prado", "Doyle", "Linden", "Frost", "Hayes", "Menon", "Lindqvist", "Rocha",
        "Turner", "Marsh", "Owen", "Blake", "Sato", "Reis", "Falk", "Vidal", "Haddad", "Wells"]
_used_names = set()
def fake_name():
    for _ in range(200):
        cand = random.choice(FIRST) + " " + random.choice(LAST)
        if cand not in _used_names:
            _used_names.add(cand)
            return cand
    return "Example Person"

def shift(s):
    m = re.fullmatch(r"(20\d{2})-(\d{2})-(\d{2})", (s or "").strip())
    if not m:
        return s
    try:
        return (date(int(m.group(1)), int(m.group(2)), int(m.group(3))) + SHIFT).isoformat()
    except ValueError:
        return s

rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig")))
picked = [r for r in rows if r.get("Full Name") and r.get("Company")][:KEEP]
out = []
for i, r in enumerate(picked, 1):
    out.append({
        "Full Name": fake_name(),
        "Company": fake_company(r["Company"].strip()),
        "Job Title": r["Job Title"],
        "LinkedIn Profile URL": f"https://example.com/in/person-{i}",
        "Connected On": shift(r["Connected On"]),
        "Recruiter Keyword Match": r["Recruiter Keyword Match"],
        "Senior Role Keyword Match": r["Senior Role Keyword Match"],
    })
with open(DST, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader()
    w.writerows(out)
print("wrote", DST, "rows:", len(out))
for o in out[:4]:
    print(o)
