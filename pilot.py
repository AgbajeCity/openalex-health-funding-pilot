"""Pilot: how often do health articles in OpenAlex name a funder?

Needs Python 3 and an internet connection. No installs, no API key.
Run:  python3 pilot.py      Writes: results.csv
"""
import csv, datetime, json, urllib.parse, urllib.request

API = "https://api.openalex.org/"
HEALTH = "primary_topic.domain.id:4,type:article,publication_year:2015-2025"  # 4 = Health Sciences
FUNDED = HEALTH + ",funders.id:!null"
rows = []


def get(endpoint, **query):
    url = API + endpoint + "?" + urllib.parse.urlencode(query, safe=":,|!>.")
    with urllib.request.urlopen(url, timeout=60) as answer:
        return json.load(answer)


def count(extra="", base=HEALTH):
    return get("works", filter=base + extra, **{"per-page": 1, "select": "id"})["meta"]["count"]


def add(group, name, total, part, measure="names a funder"):
    rows.append([group, name, measure, total, part, round(100 * part / total, 1)])


add("all", "all articles", count(), count(base=FUNDED))
for label, extra in [("English", ",language:en"), ("Spanish", ",language:es"),
                     ("Portuguese", ",language:pt"), ("French", ",language:fr")]:
    add("language", label, count(extra), count(extra, FUNDED))
    doi = extra + ",has_doi:true"
    add("language, DOI only", label, count(doi), count(doi, FUNDED))
    add("language", label, count(extra), count(extra + ",has_pmid:true"), "has a PubMed record")

for field, group in [("authorships.countries", "author country"), ("publication_year", "year")]:
    total = get("works", filter=HEALTH, group_by=field, **{"per-page": 200})["group_by"]
    part = {g["key"]: g["count"] for g in
            get("works", filter=FUNDED, group_by=field, **{"per-page": 200})["group_by"]}
    for g in total:
        if g["count"] >= 2000:
            add(group, g["key_display_name"], g["count"], part.get(g["key"], 0))

for code, name in [("MZ", "Mozambique"), ("KE", "Kenya"), ("NG", "Nigeria"), ("RW", "Rwanda"), ("ZA", "South Africa")]:
    here = ",authorships.countries:" + code
    add("own-country funder", name, count(here, FUNDED),
        count(here + ",funders.country_code:" + code, FUNDED), "names a funder based in that country")

awards = get("awards", **{"per-page": 1})["meta"]["count"]
amounts = get("awards", filter="amount:!null", **{"per-page": 1})["meta"]["count"]
add("awards", "all award records", awards, amounts, "carries an amount")

with open("results.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["group", "name", "measure", "total", "count", "percent"])
    w.writerows(rows)
print(datetime.date.today(), len(rows), "rows written to results.csv")
