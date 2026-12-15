# Deal feed updates

Every change to `deals.json` is logged here, newest at the bottom.
- **Automatic clean-up** (GitHub Action, daily 00:15 UAE): removes deals whose end date has passed.
- **Daily research** (scheduled Claude task, daily 05:34 UAE): adds new deals only when a named, public source confirms the venue, dates and price. Anything uncertain is skipped.

## 2026-12-15 · version 3
- Added Arabic text (title, venue, area, badge, description, how to get it, conditions, hours, saving note) to all 120 deals.
- Added `scripts/validate_deals.py` (run before every publish) and the daily expiry clean-up.

## 2026-12-15 · automatic clean-up (version 4)
- Removed (ended 2026-12-14): Al Murabbaa Arts Festival — Ajman Heritage District, Ajman
