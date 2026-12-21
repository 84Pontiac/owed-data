# owed-data

The public settlement lists for the **Owed** iPhone app: `settlements.json` (Canada, English and French) and `us.json` (United States).

The app downloads the list for the user's country from this repository each time it opens, so editing this file updates every user without a new App Store release.

Before publishing a change, run:

```
python3 tools/check_feed.py settlements.json us.json
```

GitHub Actions also runs the check on every push. The app code lives in the private repository `Owedn`.
