"""Offline aggregate of the existing TShark DNS CSV; exports no names or IDs."""
import argparse
import csv
from collections import Counter
import io
import json
import math
from pathlib import Path

HEADER = ["frame.time_relative", "dns.flags.response", "dns.qry.name", "dns.flags.rcode"]
MAX_BYTES = 8 * 1024 * 1024
STAGES = ((0, 60, "baseline"), (60, 120, "apps"), (120, 210, "tunein"),
          (210, 240, "return_apps"), (240, 330, "weather_or_idle"), (330, 360, "return_end"))
GUARD = 2.0


def stage_for(relative, offset):
    if offset is None:
        return "unaligned"
    elapsed = relative + offset
    for start, end, name in STAGES:
        if start + GUARD <= elapsed < end - GUARD:
            return name
    return "boundary_or_outside"


def summarize(text, offset=None):
    if offset is not None and (not math.isfinite(offset) or not -360 <= offset <= 360):
        raise ValueError("Invalid measured offset")
    reader = csv.reader(io.StringIO(text), strict=True)
    if next(reader, None) != HEADER:
        raise ValueError("Unexpected CSV header")
    totals = Counter()
    groups = {}
    for row in reader:
        if len(row) != 4:
            totals["invalid_rows"] += 1
            continue
        try:
            relative = float(row[0])
        except ValueError:
            relative = -1
        if not math.isfinite(relative) or not 0 <= relative <= 360 or row[1] not in ("0", "1"):
            totals["invalid_rows"] += 1
            continue
        name = row[2].rstrip(".").lower()
        # Multiple occurrences, blank or escaped names cannot be reliably attributed.
        if not name or len(name) > 253 or any(c not in "abcdefghijklmnopqrstuvwxyz0123456789.-_" for c in name):
            totals["unusable_name_rows"] += 1
            continue
        key = stage_for(relative, offset)
        group = groups.setdefault(key, {"queries": 0, "responses": 0, "names": set(), "rcode": Counter()})
        group["queries" if row[1] == "0" else "responses"] += 1
        if row[1] == "0":
            group["names"].add(name)
        else:
            code = row[3] if row[3] in {str(x) for x in range(16)} else "other_or_missing"
            group["rcode"][code] += 1
        totals["usable_rows"] += 1
    baseline = groups.get("baseline", {}).get("names", set())
    out = {}
    for key, group in sorted(groups.items()):
        out[key] = {"queries": group["queries"], "responses": group["responses"],
                    "distinct_queried_names": len(group["names"]), "response_codes": dict(group["rcode"])}
        if offset is not None and baseline and key != "boundary_or_outside":
            out[key]["queried_names_not_seen_in_baseline"] = len(group["names"] - baseline)
    return {"stage_alignment": "operator-supplied approximate offset" if offset is not None else "unknown; no stage attribution",
            "counts": dict(totals), "groups": out,
            "limitations": "DNS rows, not connections or ownership. No completeness proof; caching/DoH/IPv6 can hide traffic. No names exported."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--first-packet-offset", type=float,
                        help="measured seconds from stage-clock zero to first captured packet; omit if unknown")
    args = parser.parse_args()
    try:
        if not args.csv.is_file() or args.csv.is_symlink():
            raise ValueError("Expected regular CSV file")
        with args.csv.open("rb") as f:
            raw = f.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("CSV exceeds limit")
        print(json.dumps(summarize(raw.decode("utf-8-sig"), args.first_packet_offset), indent=2, sort_keys=True))
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(1, f"CSV rejected: {type(exc).__name__}\n")


if __name__ == "__main__":
    main()
