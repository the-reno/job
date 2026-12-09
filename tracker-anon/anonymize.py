#!/usr/bin/env python3
"""Build an anonymized copy of the tracker data: real names, companies,
salaries, dates, links and IDs replaced with invented ones. Originals untouched."""
import json, os, re, random, shutil
from datetime import date, timedelta

SRC = os.path.expanduser("~/workspace/tracker-html")
DST = os.path.expanduser("~/workspace/tracker-anon")
random.seed(20261209)
SHIFT = timedelta(days=73)

FAKE_COMPANIES = [
    "Northbridge Bank", "Harborline Capital", "Sterling & Vance", "Meridian Trust Bank",
    "Copperfield Markets", "Alder Gate Bank", "Westbrook Financial", "Pinnacle Row Bank",
    "Silverline Capital", "Granite Peak Bank", "Blueharbor Bank", "Kingsway Markets",
    "Elmsworth Bank", "Redwood Atlantic", "Fairmont Sterling", "Cobalt Ridge Bank",
    "Union Harbor Bank", "Marlowe & Finch", "Atlas North Bank", "Beacon Trail Capital",
    "Summit Vale Bank", "Ironbridge Financial", "Lakefront Markets", "Oakline Bank",
    "Verdant Capital", "Highgate Row Bank", "Foxglove Markets",
]
# real string -> fake string (longest first when applied)
PAIRS = [
    ("Citibank (Citi)", "Northbridge Bank"), ("Citibank", "Northbridge Bank"), ("Citi", "Northbridge"),
    ("Goldman Sachs", "Sterling & Vance"), ("Goldman", "Sterling"),
    ("Morgan Stanley", "Harborline Capital"), ("Morgan", "Harborline"),
    ("First Citizens Bank", "Elmsworth Bank"), ("First Citizens", "Elmsworth"),
    ("Deutsche Bank", "Cobalt Ridge Bank"), ("Deutsche", "Cobalt Ridge"),
    ("Standard Chartered", "Fairmont Sterling"), ("Scotiabank", "Redwood Atlantic"), ("Scotia", "Redwood"),
    ("Curtiss-Wright", "Ironbridge Financial"), ("Curtiss", "Ironbridge"),
    ("CastleOak Securities", "Foxglove Markets"), ("CastleOak", "Foxglove"),
    ("Balyasny Asset Management", "Beacon Trail Capital"), ("Balyasny", "Beacon Trail"), ("BAM", "BTC"),
    ("Bank of America", "Union Harbor Bank"), ("BofA", "Union Harbor"),
    ("JPMorgan", "Kingsway Markets"), ("JPM", "Kingsway"),
    ("Customers Bank", "Lakefront Markets"), ("Michael Page", "Highgate Row"),
    ("OceanFirst Bank", "Blueharbor Bank"), ("OceanFirst", "Blueharbor"),
    ("SMBC", "Meridian Trust"), ("MUFG", "Atlas North"), ("HSBC", "Granite Peak"),
    ("Mizuho", "Oakline Bank"), ("Natixis", "Verdant Capital"), ("Santander", "Summit Vale"),
    ("Vanguard", "Pinnacle Row"), ("Anthropic", "Copperfield AI"), ("OpenAI", "Copperfield Labs"),
    ("Meta", "Silverline"), ("Corpay", "Marlowe & Finch"), ("PNC", "Westbrook"),
]
PEOPLE = [
    ("Andre Carvalho", "Marco Almeida"), ("Carvalho", "Almeida"),
    ("Vitor Bovo", "Lucas Prado"), ("Bovo", "Prado"),
    ("Darin Chen", "Kevin Doyle"), ("Amy McKenney", "Sarah Linden"),
    ("Prasanna Badwe", "Ravi Menon"), ("Erik Rost", "Tomas Lindqvist"),
    ("Salvador Villanueva", "Diego Fuentes"), ("Fernando Rivera", "Paulo Serra"),
    ("Rafael Renó", "Daniel Costa"), ("Rafael Reno", "Daniel Costa"),
    ("Rafael", "Daniel"), ("Renó", "Costa"), ("Reno", "Costa"), ("Rafa", "Dan"),
]
PAIRS = PEOPLE + PAIRS
PAIRS.sort(key=lambda p: -len(p[0]))

_url_map = {}
def fake_url(u):
    if u not in _url_map:
        _url_map[u] = f"https://example.com/item/{1000 + len(_url_map)}"
    return _url_map[u]

def shift_dates(s):
    def iso(m):
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        try:
            nd = date(y, mo, d) + SHIFT
        except ValueError:
            return m.group(0)
        return nd.isoformat()
    def dmy(m):
        d, mo, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        try:
            nd = date(y, mo, d) + SHIFT
        except ValueError:
            return m.group(0)
        return nd.strftime("%d/%m/%Y")
    s = re.sub(r"\b(20\d{2})-(\d{2})-(\d{2})\b", iso, s)
    s = re.sub(r"\b(\d{2})/(\d{2})/(20\d{2})\b", dmy, s)
    return s

def rand_money(m):
    return "$100"

def scrub(s):
    if not isinstance(s, str) or not s:
        return s
    s = re.sub(r"https?://[^\s\"'<>]+", lambda m: fake_url(m.group(0)), s)
    s = shift_dates(s)
    s = re.sub(r"\$[\d,]+", rand_money, s)
    for a, b in PAIRS:
        s = re.sub(r"(?<![A-Za-z])" + re.escape(a) + r"(?![A-Za-z])", b, s)
    s = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "daniel.costa@example.com", s)
    s = re.sub(r"\(\d{3}\)\s?\d{3}-\d{4}", "(555) 010-2244", s)
    s = re.sub(r"\b\d{5,}\b", lambda m: "".join(random.choice("0123456789") for _ in m.group(0)), s)
    return s

def walk(x):
    if isinstance(x, str):
        return scrub(x)
    if isinstance(x, list):
        return [walk(v) for v in x]
    if isinstance(x, dict):
        return {(k if k == "retrieved_at" else scrub(k)): (v if k == "retrieved_at" else walk(v))
                for k, v in x.items()}
    return x

KEEP_STEMS = ("Northbridge", "Sterling", "Atlas North", "Cobalt Ridge")

def keep_row(row):
    return any(str(c).startswith(KEEP_STEMS) for c in row if isinstance(c, str))

def trim(name, d):
    if name == "sheet-Companies.json":
        d["values"] = [d["values"][0]] + [r for r in d["values"][1:] if keep_row(r)]
    elif name == "sheet-Applications.json":
        rows = [r for r in d["values"][1:] if keep_row(r)][:6]
        d["values"] = [d["values"][0]] + rows
    elif name == "sheet-DailyCheck.json":
        rows = [r for r in d["values"][1:] if keep_row(r)][:8]
        d["values"] = [d["values"][0]] + rows
    elif name == "tracker-overrides.json":
        d["applications"] = [r for r in d.get("applications", []) if keep_row(r)]
        d["positions"] = [r for r in d.get("positions", []) if keep_row(r)]
    return d

os.makedirs(DST, exist_ok=True)
for name in ["sheet-Applications.json", "sheet-Companies.json", "sheet-DailyCheck.json", "tracker-overrides.json"]:
    d = json.load(open(os.path.join(SRC, name), encoding="utf-8"))
    d = walk(d)
    d = trim(name, d)
    if "retrieved_at" in d:
        d["retrieved_at"] = {"note": "anonymized copy, few examples, salaries set to 100"}
    json.dump(d, open(os.path.join(DST, name), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("anonymized + trimmed", name)
shutil.copy(os.path.join(SRC, "build.py"), os.path.join(DST, "build.py"))
_bp = os.path.join(DST, "build.py")
_src = open(_bp, encoding="utf-8").read().replace(
    "/home/hatch/workspace/tracker-html/Job Applications Tracker - HTML Copy.html",
    "/home/hatch/workspace/tracker-anon/Job Applications Tracker - HTML Copy (Anonymized).html").replace(
    "e.g. $180,000 - $220,000", "e.g. $100 - $100").replace(
    'COMPANY_ALIASES = {"Citi": "Citibank (Citi)"}',
    'COMPANY_ALIASES = {"Northbridge": "Northbridge Bank"}')
open(_bp, "w", encoding="utf-8").write(_src)
print("DONE")
