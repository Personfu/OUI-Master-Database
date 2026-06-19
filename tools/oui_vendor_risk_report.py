#!/usr/bin/env python3
"""Generate a defensive OUI vendor summary from an owned inventory export.

Input CSV columns:
  mac,hostname,network,asset_owner,notes

The script extracts OUI prefixes and counts vendors when a master OUI CSV is
provided. It is for owned asset inventory and SOC enrichment, not public device
tracking or personal geolocation.
"""
from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from pathlib import Path

MAC_RE = re.compile(r"([0-9a-fA-F]{2})[:-]?([0-9a-fA-F]{2})[:-]?([0-9a-fA-F]{2})")


def normalize_oui(mac: str) -> str | None:
    match = MAC_RE.search(mac or "")
    if not match:
        return None
    return ":".join(part.upper() for part in match.groups())


def load_oui(path: Path) -> dict[str, str]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        result = {}
        for row in reader:
            oui = (row.get("oui") or row.get("OUI") or "").strip().upper().replace("-", ":")
            manufacturer = (row.get("manufacturer") or row.get("Manufacturer") or "Unknown").strip()
            if oui:
                result[oui] = manufacturer
        return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize vendors from an owned MAC inventory.")
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--oui-csv", type=Path, default=Path("LISTS/master_oui.csv"))
    args = parser.parse_args()

    vendors = load_oui(args.oui_csv) if args.oui_csv.exists() else {}
    counts: Counter[str] = Counter()
    invalid = 0

    with args.inventory.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            oui = normalize_oui(row.get("mac", ""))
            if not oui:
                invalid += 1
                continue
            counts[vendors.get(oui, f"Unknown ({oui})")] += 1

    print("OUI vendor inventory report")
    print("scope: owned inventory only")
    print(f"invalid_mac_rows: {invalid}")
    for vendor, count in counts.most_common(25):
        print(f"{count:5d}  {vendor}")


if __name__ == "__main__":
    main()
