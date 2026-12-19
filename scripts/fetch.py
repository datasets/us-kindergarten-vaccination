"""Download CDC's kindergarten vaccination coverage and exemptions table into archive/.
    python3 scripts/fetch.py        (standard library only)

CDC's SchoolVaxView data (data.cdc.gov dataset ijqb-a7ye) is served by the Socrata SODA API; the old
rows.csv export is deprecated. Writes archive/ijqb-a7ye.csv and the dataset metadata (as downloaded)
and archive/sources.json (URLs, bytes, sha256, date, rowsUpdatedAt). Requests carry an identified
User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
FILES = {"ijqb-a7ye.csv": "https://data.cdc.gov/resource/ijqb-a7ye.csv?$limit=500000",
         "ijqb-a7ye.metadata.json": "https://data.cdc.gov/api/views/ijqb-a7ye"}

files, meta = [], {}
for name, url in FILES.items():
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                body = r.read()
            break
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)
    (ARCHIVE / name).write_bytes(body)
    files.append({"name": name, "url": url, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    if name.endswith(".json"):
        meta = json.loads(body)
    print(f"{url}: {len(body)} bytes")
out = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
       "rowsUpdatedAt": datetime.datetime.fromtimestamp(meta.get("rowsUpdatedAt", 0), datetime.timezone.utc).date().isoformat(),
       "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(out, indent=2) + "\n")
