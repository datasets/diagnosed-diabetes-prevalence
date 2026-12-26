#!/usr/bin/env python3
"""Rebuild data/diabetes-by-county-2023.csv from the CDC's PLACES county table (2025 release).

Standard library only: python3 scripts/fetch_2023.py
"""
import csv
import json
import os
import urllib.request

URL = "https://data.cdc.gov/resource/swc5-untb.json?$where=measureid='DIABETES'&$limit=10000"
AGENT = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "diabetes-by-county-2023.csv")
FIELDS = ["fips", "state", "county", "year", "percent", "percent_low", "percent_high",
          "age_adjusted_percent", "age_adjusted_low", "age_adjusted_high", "adults"]


def main():
    request = urllib.request.Request(URL.replace(" ", "%20").replace("'", "%27"), headers={"User-Agent": AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        records = json.load(response)
    rows = {}
    for r in records:
        if r["stateabbr"] == "US" or "data_value" not in r:  # the CDC publishes no figure for some states
            continue
        row = rows.setdefault(r["locationid"], {"fips": r["locationid"], "state": r["statedesc"], "county": r["locationname"].replace("Ã±", "ñ"),  # the CDC garbles Doña Ana
                                               
                                                "year": r["year"], "adults": r["totalpop18plus"]})
        prefix = {"CrdPrv": "percent", "AgeAdjPrv": "age_adjusted"}[r["datavaluetypeid"]]
        row["percent" if prefix == "percent" else "age_adjusted_percent"] = r["data_value"]
        row[prefix + "_low"] = r["low_confidence_limit"]
        row[prefix + "_high"] = r["high_confidence_limit"]
    if len(rows) < 2800 or any(set(FIELDS) - set(r) for r in rows.values()) or {r["year"] for r in rows.values()} != {"2023"}:
        raise SystemExit(f"unexpected answer ({len(rows)} counties); file left alone")
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[k] for k in sorted(rows))
    print(len(rows), "counties")


if __name__ == "__main__":
    main()
