# DM Screen Inserts

Five reference panels for the back of a DM screen made from 6 × 8 in canvas boards, using the D&D 2024 (5.5e) rules.

| Panel | Contents |
|---|---|
| I | Calendar of Harptos: year wheel, months, festivals, Selûne's phases, a write-in "today" box |
| II | All 15 conditions (2024 wording, condensed) |
| III | Special senses, light & obscurement, cover, concentration, abilities & skills, sight & hearing distances, resting |
| IV | The turn, the 12 actions, unarmed strike/grapple/shove, DCs, improvised damage, travel pace, hazards |
| V | Bonus: coinage, prices, services, spellcasting for hire, d12 names & taverns, d8 NPC quirks |

## Printing
1. Open `dm-screen-inserts.pdf` and print at **100% / Actual size** on A4, with background graphics on.
2. Cut to the crop marks to get 6 × 8 in (152 × 203 mm). The parchment runs 3 mm past the marks, so a slightly-off cut won't leave a white edge.
3. Laminate, then trim the laminate flush with the edge (or leave a 2 mm lip and wrap it around the board edge).
4. Mount with spray adhesive or double-sided tape. The laminate takes wet-erase marker, so you can write the date in the calendar's "Today" box.

## Rebuilding
`python3 src/build.py` regenerates `dm-screen-inserts.html` and `.pdf` (needs Node with Playwright and Chromium).
Page content lives in `src/pages/*.html`, styles in `src/template.html`, and the calendar wheel in `src/wheel.py`.
Fonts are Alegreya and Alegreya Sans (SIL Open Font License).
