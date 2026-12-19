"""Build data/*.csv from archive/ijqb-a7ye.csv.
    python3 scripts/build.py        (standard library only)

kindergarten-vaccination.csv: CDC's long table with plain column names; coverage is empty where CDC
gives NA (not available), NReq (not required by the state) or NR (not reported), and that code goes in
`status`; where CDC gives no dose, `dose` is "required doses" (the state's requirement). national.csv: the United States estimates for the main vaccines and exemptions, one row per
school year. Stops if the columns change or a row repeats.
"""
import collections, csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
HEADER = ["vaccine", "dose", "geography_type", "geography", "year_season", "coverage_estimate", "population_sample_size",
          "percent_surveyed", "foot_notes", "number_of_exemptions", "survey_type"]
with open(ROOT / "archive" / "ijqb-a7ye.csv", newline="", encoding="utf-8") as f:
    r = csv.DictReader(f)
    if r.fieldnames != HEADER:
        raise SystemExit(f"build: columns changed: {r.fieldnames}")
    rows = list(r)
clean = lambda v: re.sub(r"\s+", " ", v or "").strip()
STATUS = {"NA": "not available", "NREQ": "not required", "NR": "not reported", "NAN": "not available"}
num = lambda v: v if re.fullmatch(r"\d+(\.\d+)?", clean(v)) else ""
out, seen = [], set()
for x in rows:
    key = (x["year_season"], x["geography"], x["vaccine"], x["dose"])
    if key in seen:
        raise SystemExit(f"build: repeated row {key}")
    seen.add(key)
    cov = clean(x["coverage_estimate"])
    out.append([x["year_season"], x["geography"], "national" if x["geography_type"] == "National" else "state",
                x["vaccine"], "potentially achievable" if x["vaccine"] == "MMR (PAC)" else clean(x["dose"]) or "required doses", num(cov),
                "" if num(cov) else STATUS.get(cov.upper(), cov.lower()), num(x["population_sample_size"]),
                num(x["percent_surveyed"]), num(x["number_of_exemptions"]), "" if clean(x["survey_type"]).upper() in ("NA", "NAN") else clean(x["survey_type"]).strip(" ."),
                clean(x["foot_notes"])])
out.sort(key=lambda o: (o[0], o[2] != "national", o[1], o[3], o[4]))


def write(path, header, data):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(data)
    print(f"data/{path}: {len(data)} rows")


write("kindergarten-vaccination.csv", ["school_year", "geography", "geography_type", "vaccine", "dose", "coverage_pct", "status",
                                       "population", "percent_surveyed", "exemptions", "survey_type", "footnotes"], out)
COLS = {("MMR", "required doses"): "mmr_pct", ("DTP, DTaP, or DT", "required doses"): "dtap_pct", ("Polio", "required doses"): "polio_pct",
        ("Exemption", "Any Exemption"): "any_exemption_pct", ("Exemption", "Non-Medical Exemption"): "non_medical_exemption_pct",
        ("Exemption", "Medical Exemption"): "medical_exemption_pct"}
nat = collections.defaultdict(dict)
for o in out:
    if o[1] == "United States" and (o[3], o[4]) in COLS:
        nat[o[0]][COLS[(o[3], o[4])]] = o[5]
write("national.csv", ["school_year", *COLS.values()], [[y, *(nat[y].get(c, "") for c in COLS.values())] for y in sorted(nat)])
