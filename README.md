# owed-data

The public settlement list for the **Owed** iPhone app (Canadian class action settlements, English and French).

The app downloads `settlements.json` from this repository each time it opens, so editing this file updates every user without a new App Store release.

Before publishing a change, run:

```
python3 tools/check_feed.py settlements.json
```

GitHub Actions also runs the check on every push. The app code lives in the private repository `Owedn`.
