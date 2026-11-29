# The Improviser's Almanac

An A4 DM companion booklet in classic D&D styling: random tables, design prompts and house rules.
Free to share among DMs, not for sale. Tables adapted from @dnd_elementalawakening are credited in the book.

- `dm-booklet.pdf`: print-ready, A4, double-sided friendly.
- Rebuild: `python3 src/build.py` (needs Node + Playwright/Chromium). Content lives in `src/content.py`,
  section layout in `src/build.py` / `src/sections2.py`, styles in `src/style.css`, pagination in `src/paginate.js`.
