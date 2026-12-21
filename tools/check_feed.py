"""Validate a settlement list before publishing.

Usage: python3 tools/check_feed.py settlements.json   (Canada)
       python3 tools/check_feed.py us.json            (United States)
"""
import datetime, json, sys

CA_REGIONS = {"ALL", "AB", "BC", "MB", "NB", "NL", "NS", "NT", "NU", "ON", "PE", "QC", "SK", "YT"}
US_REGIONS = {"ALL", "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "DC", "FL", "GA", "HI", "ID", "IL", "IN", "IA",
              "KS", "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM",
              "NY", "NC", "ND", "OH", "OK", "OR", "PA", "PR", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA",
              "WA", "WV", "WI", "WY"}
CATEGORIES = {"consumer", "privacy", "money", "business", "auto", "health", "government", "indigenous", "survivors"}


def main(path):
    feed = json.load(open(path, encoding="utf-8"))
    errors, today = [], datetime.date.today()
    country = feed.get("country")
    if country not in ("CA", "US"):
        errors.append('top level "country" must be "CA" or "US"')
    regions = CA_REGIONS if country == "CA" else US_REGIONS
    if feed.get("version") != 2:
        errors.append('top level "version" must be 2')
    datetime.date.fromisoformat(feed["updated"])
    ids = set()
    for s in feed["settlements"]:
        sid = s.get("id", "?")
        if sid in ids:
            errors.append(f"{sid}: duplicate id")
        ids.add(sid)
        for key in ("title", "eligibility", "payout", "proof"):
            text = s.get(key, {})
            if not text.get("en"):
                errors.append(f"{sid}: {key} needs English text")
            if country == "CA" and not text.get("fr"):
                errors.append(f"{sid}: {key} needs French text (Canada list)")
        if s.get("deadline"):
            d = datetime.date.fromisoformat(s["deadline"])
            if d < today:
                print(f"note: {sid} closed on {d}; remove it from the list")
        if not s.get("regions") or any(r not in regions for r in s["regions"]):
            errors.append(f"{sid}: regions must be a non-empty list of {country} codes (ALL = nationwide)")
        if any(r not in regions for r in s.get("excludes", [])):
            errors.append(f"{sid}: bad excludes")
        if s.get("category") not in CATEGORIES:
            errors.append(f"{sid}: bad category")
        if not str(s.get("claimURL", "")).startswith(("https://", "mailto:")):
            errors.append(f"{sid}: claimURL must be https or mailto")
        for key in ("noReceipts", "pendingApproval"):
            if not isinstance(s.get(key), bool):
                errors.append(f"{sid}: {key} must be true/false")
        if not isinstance(s.get("tags", []), list):
            errors.append(f"{sid}: tags must be a list")
        mx = s.get("maxPayout")
        if mx is not None and not isinstance(mx, (int, float)):
            errors.append(f"{sid}: maxPayout must be a number or null")
    print(f"{len(feed['settlements'])} settlements checked ({country})")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        main(p)
