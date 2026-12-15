#!/usr/bin/env python3
"""Checks deals.json before it is published. Exit code 1 means: do not push.

Usage: python3 scripts/validate_deals.py [deals.json]
"""
import json
import re
import sys
from datetime import date

TYPES = {"FREE", "DISCOUNT", "BUNDLE", "PROMO", "LOWCOST"}
CATEGORIES = {"Shopping", "Events", "Culture", "Outdoors", "Beaches"}
EMIRATES = {"Dubai", "Sharjah", "Ajman"}
REQUIRED = ["id", "title", "venue", "area", "emirate", "category", "type", "badge", "description",
            "howToClaim", "sourceName", "sourceUrl", "lat", "lng"]
AR_TEXT = ["title_ar", "venue_ar", "area_ar", "badge_ar", "description_ar", "howToClaim_ar", "hours_ar", "savingNote_ar"]
ARABIC = re.compile(r"[؀-ۿ]")


def check(path):
    errors = []
    data = json.load(open(path, encoding="utf-8"))
    if not isinstance(data.get("version"), int) or data["version"] < 1:
        errors.append("version must be a positive integer")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(data.get("verifiedOn", ""))):
        errors.append("verifiedOn must be YYYY-MM-DD")
    deals = data.get("deals", [])
    if not deals:
        errors.append("no deals")
    seen = set()
    for i, d in enumerate(deals):
        tag = d.get("id", f"#{i}")
        for k in REQUIRED:
            if d.get(k) in (None, ""):
                errors.append(f"{tag}: missing {k}")
        if tag in seen:
            errors.append(f"{tag}: duplicate id")
        seen.add(tag)
        if not re.fullmatch(r"[a-z0-9-]+", str(d.get("id", ""))):
            errors.append(f"{tag}: id must be lowercase letters, digits and dashes")
        if d.get("type") not in TYPES:
            errors.append(f"{tag}: bad type {d.get('type')}")
        if d.get("category") not in CATEGORIES:
            errors.append(f"{tag}: bad category {d.get('category')}")
        if d.get("emirate") not in EMIRATES:
            errors.append(f"{tag}: bad emirate {d.get('emirate')}")
        if not str(d.get("sourceUrl", "")).startswith("https://"):
            errors.append(f"{tag}: sourceUrl must be https")
        lat, lng = d.get("lat"), d.get("lng")
        if not (isinstance(lat, (int, float)) and isinstance(lng, (int, float)) and 22.5 <= lat <= 26.5 and 51.0 <= lng <= 56.5):
            errors.append(f"{tag}: lat/lng outside the UAE")
        start = end = None
        for k in ("startDate", "endDate"):
            v = d.get(k)
            if v is not None:
                try:
                    parsed = date.fromisoformat(v)
                    if k == "startDate":
                        start = parsed
                    else:
                        end = parsed
                except Exception:
                    errors.append(f"{tag}: {k} must be YYYY-MM-DD or null")
        if start and end and end < start:
            errors.append(f"{tag}: endDate before startDate")
        if not isinstance(d.get("conditions", []), list):
            errors.append(f"{tag}: conditions must be a list")
        # Arabic: every deal needs at least an Arabic title and description; any Arabic field must contain Arabic.
        for k in ("title_ar", "description_ar", "howToClaim_ar"):
            if not d.get(k):
                errors.append(f"{tag}: missing {k}")
        for k in AR_TEXT:
            v = d.get(k)
            if v and not ARABIC.search(v):
                errors.append(f"{tag}: {k} has no Arabic text")
        ca = d.get("conditions_ar")
        if ca is not None and (not isinstance(ca, list) or len(ca) != len(d.get("conditions", []))):
            errors.append(f"{tag}: conditions_ar must match conditions one-to-one")
    return errors, len(deals)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "deals.json"
    errs, n = check(path)
    if errs:
        print(f"FAILED: {len(errs)} problem(s) in {path}")
        for e in errs:
            print(" -", e)
        sys.exit(1)
    print(f"OK: {n} deals valid in {path}")
