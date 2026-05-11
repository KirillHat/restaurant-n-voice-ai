"""Render screenshots/mockups.html into one PNG per <section id="...">.

Output: screenshots/01_*.png ... 06_*.png + all_screens.png composite.

Usage:
    .venv/bin/playwright install chromium     # one-time
    .venv/bin/python screenshots/render.py
"""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "mockups.html"

SCREENS = [
    ("s01", "01_dashboard.png"),
    ("s02", "02_call_detail.png"),
    ("s03", "03_slack_lead.png"),
    ("s04", "04_funnel.png"),
    ("s05", "05_scenarios_report.png"),
    ("s06", "06_yaml_scenario.png"),
]


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"missing {SOURCE}")

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
        page = ctx.new_page()
        page.goto(SOURCE.as_uri())
        page.wait_for_load_state("networkidle")

        for sel, out_name in SCREENS:
            element = page.locator(f"#{sel}")
            target = ROOT / out_name
            element.screenshot(path=str(target))
            print(f"  wrote {target.name}  ({target.stat().st_size} bytes)")

        # Full-page composite
        full = ROOT / "all_screens.png"
        page.screenshot(path=str(full), full_page=True)
        print(f"  wrote {full.name}  ({full.stat().st_size} bytes)")

        browser.close()


if __name__ == "__main__":
    main()
