# Cheap Thrills — live deals feed

`deals.json` is read by the Cheap Thrills Android app every time it opens.

## Updating deals
1. Edit `deals.json` (click it, then the pencil icon on GitHub).
2. **Increase `"version"` by 1.** The app only takes the update when the number goes up.
3. Commit. Phones pick it up within about 5 minutes.

Rules: every deal needs a public source (`sourceName`, `sourceUrl`). Dates are `YYYY-MM-DD` in UAE time; deals hide themselves after `endDate`.
`type` is one of FREE, DISCOUNT, BUNDLE, PROMO, LOWCOST. `emirate` is Dubai, Sharjah or Ajman.
Set `precise` to false when the map pin is approximate; navigation then searches `navQuery` by name.

This repository is public on purpose: it only contains public deal information. Never put keys, passwords or user data here.

## Arabic
Each deal carries Arabic text in fields ending `_ar`: `title_ar`, `venue_ar`, `area_ar`, `badge_ar`, `description_ar`, `howToClaim_ar`, `conditions_ar` (same order and count as `conditions`), `hours_ar`, `savingNote_ar`.
The app shows them when the phone or app language is Arabic and falls back to English for any field left out.

## Checks and automation
- `python3 scripts/validate_deals.py` must print `OK` before any push.
- `.github/workflows/prune-expired.yml` removes ended deals every night (00:15 UAE) and bumps `version`.
- A scheduled Claude task researches and adds new verified deals once a day. Every change is logged in `UPDATES.md`.
