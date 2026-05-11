"""Capture real screenshots of the running dashboard.

Pre-req:
    .venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8765
    PYTHONPATH=. .venv/bin/python scripts/seed_dashboard_demo.py

Run:
    .venv/bin/python screenshots/render_live.py
"""

from __future__ import annotations

from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
BASE = "http://127.0.0.1:8765"


def main() -> None:
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1280, "height": 900}, device_scale_factor=2)
        page = ctx.new_page()

        # 1 — dashboard
        page.goto(f"{BASE}/dashboard")
        page.wait_for_load_state("networkidle")
        page.screenshot(path=str(ROOT / "01_dashboard.png"), full_page=True)
        print(f"  ✓ 01_dashboard.png")

        # 2 — find Anna's row (Russian transcript) and click its view link.
        # The dashboard renders <td><strong>Anna</strong></td> ... <a>view →</a>
        # so we anchor on the Anna cell and pick the nearest 'view' link.
        import json
        import urllib.request
        with urllib.request.urlopen(f"{BASE}/analytics/calls?limit=50") as r:
            calls = json.loads(r.read())["calls"]
        anna_sid = next((c["call_sid"] for c in calls if c.get("guest_name") == "Anna"), None)
        if anna_sid:
            page.goto(f"{BASE}/dashboard/call/{anna_sid}")
            page.wait_for_load_state("networkidle")
            page.screenshot(path=str(ROOT / "02_call_detail.png"), full_page=True)
            print("  ✓ 02_call_detail.png (Anna's russian transcript)")

        browser.close()


if __name__ == "__main__":
    main()
