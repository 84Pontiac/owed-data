"""Validate settlements.json before publishing an update. Usage: python3 tools/check_feed.py path/to/settlements.json"""
import datetime, json, sys

REGIONS = {"CA","AB","BC","MB","NB","NL","NS","NT","NU","ON","PE","QC","SK","YT"}
CATEGORIES = {"consumer","privacy","money","business","auto","health","government","indigenous","survivors"}

def main(path):
    feed = json.load(open(path, encoding="utf-8"))
    errors, today = [], datetime.date.today()
    datetime.date.fromisoformat(feed["updated"])
    ids = set()
    for s in feed["settlements"]:
        sid = s.get("id", "?")
        if sid in ids: errors.append(f"{sid}: duplicate id")
        ids.add(sid)
        for key in ("title", "eligibility", "payout", "proof"):
            if not s.get(key, {}).get("en") or not s.get(key, {}).get("fr"):
                errors.append(f"{sid}: {key} needs both en and fr")
        if s.get("deadline"):
            d = datetime.date.fromisoformat(s["deadline"])
            if d < today: print(f"note: {sid} closed on {d}; remove it from the list")
        if s.get("region") not in REGIONS: errors.append(f"{sid}: bad region")
        if any(r not in REGIONS for r in s.get("excludes", [])): errors.append(f"{sid}: bad excludes")
        if s.get("category") not in CATEGORIES: errors.append(f"{sid}: bad category")
        if not str(s.get("claimURL", "")).startswith(("https://", "mailto:")): errors.append(f"{sid}: claimURL must be https or mailto")
        for key in ("noReceipts", "pendingApproval"):
            if not isinstance(s.get(key), bool): errors.append(f"{sid}: {key} must be true/false")
    print(f"{len(feed['settlements'])} settlements checked")
    if errors:
        print("\n".join(errors)); sys.exit(1)
    print("OK")

if __name__ == "__main__":
    main(sys.argv[1])
