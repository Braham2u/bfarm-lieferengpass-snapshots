#!/usr/bin/env python3
"""Daily snapshot of the BfArM Lieferengpassmeldungen CSV export.

Stores the raw bytes gzipped, exactly as the server returned them, and
appends one provenance row per run to manifest.csv.
"""
import csv
import gzip
import hashlib
import os
import sys
import urllib.request
from datetime import datetime, timezone

URL = "https://anwendungen.pharmnet-bund.de/lieferengpassmeldungen/public/csv"
DATA_DIR = "data"
MANIFEST = "manifest.csv"
UA = "thesis-data-collector/1.0 (academic research; contact: borborjra@gmail.com)"


def main():
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=120) as r:
        if r.status != 200:
            sys.exit("HTTP {}".format(r.status))
        raw = r.read()

    if len(raw) < 10000:
        sys.exit("suspiciously small response: {} bytes".format(len(raw)))

    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, "lieferengpaesse_{}.csv.gz".format(stamp))
    with gzip.open(path, "wb") as f:
        f.write(raw)

    digest = hashlib.sha256(raw).hexdigest()
    lines = raw.count(b"\n")
    fresh = not os.path.exists(MANIFEST)
    with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if fresh:
            w.writerow(["date_utc", "file", "bytes", "lines", "sha256"])
        w.writerow([stamp, path, len(raw), lines, digest])

    print("saved {} - {} bytes, {} lines, sha256 {}".format(
        path, len(raw), lines, digest[:12]))


if __name__ == "__main__":
    main()
