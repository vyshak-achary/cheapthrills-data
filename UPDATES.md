# Deal feed updates

Every change to `deals.json` is logged here, newest at the bottom.
- **Automatic clean-up** (GitHub Action, daily 00:15 UAE): removes deals whose end date has passed.
- **Daily research** (scheduled Claude task, daily 05:34 UAE): adds new deals only when a named, public source confirms the venue, dates and price. Anything uncertain is skipped.

## 2026-12-15 · version 3
- Added Arabic text (title, venue, area, badge, description, how to get it, conditions, hours, saving note) to all 120 deals.
- Added `scripts/validate_deals.py` (run before every publish) and the daily expiry clean-up.

## 2026-12-15 · automatic clean-up (version 4)
- Removed (ended 2026-12-14): Al Murabbaa Arts Festival — Ajman Heritage District, Ajman

## 2026-12-16 · daily research (version 5)
- Added: Madinat Jumeirah Festive Market: free entry — Fort Island, Madinat Jumeirah, Dubai · FREE/FREE · 2026-12-04 to 2026-12-27 · source: Jumeirah (official) https://www.jumeirah.com/en/stay/dubai/madinat-jumeirah/experiences/madinat-jumeirah-festive-market
- Added: F1H2O powerboat racing on Khalid Lagoon: free to watch — Khalid Lagoon and Al Majaz Waterfront, Sharjah · FREE/FREE · 2026-12-18 to 2026-12-20 · source: Visit Sharjah (official) https://www.visitsharjah.com/events/sharjah-world-championship-week/
- Added: New Year's Eve fireworks at Burj Khalifa: free public viewing — Downtown Dubai public viewing areas, Dubai · FREE/FREE · 2026-12-31 · source: The National (15 Dec 2026) https://www.thenationalnews.com/lifestyle/things-to-do/2026/12/07/dubai-fireworks-2027-abu-dhabi-nye-uae-locations-where-to-watch/
- Skipped: Dawahi 26 festival, Al Qarayen 5 Park, Sharjah (entry fee not stated, sources disagree on hours); Hatta Winter festivals (no price stated for 2026–27); Sharjah Eco-Winter events incl. Fili Family Festival, Winter at Buhais and Desert Park Festival (no price stated); Sharjah Desert Theatre Festival (ends today, ticketing unclear); Ripe Market (entry fee not stated for this season); Winter City at Expo City (ticketed, AED 60); Coca-Cola Arena winter market and DXB Winter Festival (price not stated); DSF Rooftop Festive Village, Nakheel Mall (no dates on source); Masfout Festival, Ajman (details could not be opened); Burj Al Arab NYE fireworks from Umm Suqeim beaches (single source); Sharjah and Ajman NYE 2027 fireworks (not yet announced).

## 2026-12-16 · automatic clean-up (version 6)
- Removed (ended 2026-12-15): Special deals at the Blue Souq — Central Souq (Blue Souq), Sharjah
- Removed (ended 2026-12-15): Special deals at Souq Al Arsah — Souq Al Arsah, Sharjah
