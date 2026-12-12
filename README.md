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
