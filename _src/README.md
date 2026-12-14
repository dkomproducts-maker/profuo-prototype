# Profuo prototype: sources

`../index.html` shows every screen; `../Welcome.html` starts the click-through. Open either in a browser.

| File | What it does |
|---|---|
| `build.py` | Holds the sample data and writes every screen and `../index.html`. Edit screens and data here. |
| `i18n_ru.py` | The Russian wording. `build.py` translates every screen through it into `../ru/` and prints any text that has no translation yet. |
| `app.css` | All styles. The colour, radius and spacing tokens are at the top. Copied to `../assets/`. |
| `app.js` | Small behaviours: tabs, chips, toggles, the period sheet, toasts. Copied to `../assets/`. |

To rebuild after a change: `python3 build.py` (Python 3, nothing else). Do not edit the generated HTML by hand.

All amounts on the screens are computed from the `ENTRIES` and `PAYMENTS` lists in `build.py`, so the totals always agree.
