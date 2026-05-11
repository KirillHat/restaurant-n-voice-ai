# Screenshots

Two production-rendered screenshots and four HTML mockups used by the project README and the Upwork portfolio card.

## Files

| File | Source | What |
|---|---|---|
| `01_dashboard.png` | **live render** | Manager dashboard at `/dashboard` — fictional demo data seeded by `scripts/seed_dashboard_demo.py` |
| `02_call_detail.png` | **live render** | Per-call page at `/dashboard/call/<sid>` — real Russian transcript bubbles (Anna's birthday booking) |
| `03_slack_lead.png` | HTML mockup | Slack lead alert card (the actual Slack integration ships with the repo; this mock keeps the static layout) |
| `04_funnel.png` | HTML mockup | Conversion funnel + phrase usage zoom |
| `05_scenarios_report.png` | HTML mockup | 32-scenario Markdown report |
| `06_yaml_scenario.png` | HTML mockup | YAML scenario source |
| `all_screens.png` | HTML mockup | Composite of all six mockups |

## Regenerate

### Live screenshots (01, 02)

```bash
# 1. Seed fictional dashboard data
cp .env.example .env  # any dummy values work
PYTHONPATH=. .venv/bin/python scripts/seed_dashboard_demo.py

# 2. Run the app locally
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8765

# 3. In another shell — render the live shots
.venv/bin/playwright install chromium     # one-time
.venv/bin/python screenshots/render_live.py
```

### Mockups (03–06)

```bash
.venv/bin/python screenshots/render.py
```

That overwrites all `screenshots/0?_*.png` from `mockups.html`. Use `render.py` for the mockups and `render_live.py` for the live shots.

Everything in this folder is fictional / synthetic — names like *Anna*, *David*, *Olga* are placeholders. No real caller data is referenced.
