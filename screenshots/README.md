# Screenshots

Static PNG mockups used by the project README and the Upwork portfolio card.

## Regenerate

The screens are rendered from a single `mockups.html` page via Playwright + headless Chromium.

```bash
.venv/bin/pip install playwright
.venv/bin/playwright install chromium       # one-time, ~150 MB
.venv/bin/python screenshots/render.py
```

That overwrites all `screenshots/0?_*.png` files and a full-page `all_screens.png` composite.

## Files

| File | What |
|---|---|
| `mockups.html` | All screens, one `<section id="sNN">` per image |
| `render.py` | Playwright script — opens the HTML, screenshots each section |
| `01_dashboard.png` | Manager dashboard — leads / calls / funnel / phrase metrics |
| `02_call_detail.png` | Per-call page — transcript bubbles + audio player |
| `03_slack_lead.png` | Slack lead alert card |
| `04_funnel.png` | Conversion funnel zoom + phrase usage table |
| `05_scenarios_report.png` | 32-scenario report Markdown rendered |
| `06_yaml_scenario.png` | YAML scenario source with assertions |
| `all_screens.png` | Full-page composite of all six |

Everything in this folder is fictional / synthetic — names like *Anna*, *David*, *Olga* are just placeholders. No real caller data is referenced.
