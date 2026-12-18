"""Screenshots of the guided workflow for the portfolio tour (1440 × 900, English).

New city project, the grid check, six EV requests on homes 29 to 34 (as tests/test_project_solve.py), the joint
check, the guided solve, the plans, the plan in use, the Capacity, Grid data and Evidence views, then Finalize.

    CHROMIUM_BIN=... PYTHONPATH=src python scripts/portfolio_shots.py OUTDIR
"""
import secrets
import sys
from pathlib import Path

from browser import workspace

LONG, SOLVE = 300000, 400000
ASKED = [(29, 22), (30, 11), (31, 22), (32, 11), (33, 22), (34, 22)]
CSV = "id,kind,bus,p_kw\n" + "".join(f"EV-{home},ev,{home},{kw}\n" for home, kw in ASKED)
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".scratch/portfolio")


def idle(page):
    page.wait_for_function("!document.body.classList.contains('busy')", timeout=LONG)


def shot(page, name):
    OUT.mkdir(parents=True, exist_ok=True)
    page.wait_for_timeout(900)
    page.screenshot(path=str(OUT / f"ap-{name}.png"))
    print("shot", name, flush=True)


def saved(page, n):
    page.wait_for_selector(f'#pjbar .pj-save.ok:has-text("Saved · version {n}")', timeout=LONG)


def view(page, v):
    page.click(f'#pjviews [data-act="pj-view"][data-v="{v}"]')
    idle(page)


with workspace(port=8191) as (page, errors):
    idle(page)
    page.click('[data-act="acct-signin"]')
    page.click('[data-act="acct-mode"][data-v="new"]')
    page.fill("#a-user", "guide_" + secrets.token_hex(3))
    page.fill("#a-pass", "correct-horse-battery")
    page.click('dialog#dlg button[type="submit"]')
    page.wait_for_selector(".acct-user")
    page.click("#pj-nav")
    page.click('[data-act="pj-new"]')
    page.fill("#pj-name", "City: EV chargers on feeder 3")
    page.check('input[name="net"][value="simbench_urban6_v1"]', force=True)
    page.check('input[name="assumption"][value="default"]', force=True)
    shot(page, "new-project")
    page.click('form[data-form="pj-new"] button[type="submit"]')
    saved(page, 0)
    page.wait_for_selector("#right .verdict.ok", timeout=LONG)
    idle(page)
    shot(page, "grid-ok")
    page.click('#right [data-act="pj-requests"]')
    page.set_input_files("[data-pj-csv]", files=[{"name": "feeder3.csv", "mimeType": "text/csv", "buffer": CSV.encode()}])
    saved(page, 1)
    page.wait_for_selector("#right [data-pj-verdict]", timeout=LONG)
    idle(page)
    if page.locator('#right [data-act="pj-check-all"]:not([disabled])').count() and not page.locator("#right .pj-new .pj-prob").count():
        page.click('#right [data-act="pj-check-all"]')
        idle(page)
    page.wait_for_selector("#right .pj-new .pj-prob", timeout=LONG)
    page.locator("#right .pj-new .pj-prob").first.click()
    shot(page, "problems")
    page.click('#right [data-act="pj-solve"]')
    page.wait_for_selector("#right [data-pj-solving]", timeout=30000)
    shot(page, "solving")
    page.wait_for_selector("#right [data-pj-plans]", timeout=SOLVE)
    idle(page)
    first = page.locator('#right [data-pj-plan^="full_service:"]').first
    first.locator('[data-act="pj-plan-map"]').click()
    shot(page, "plans")
    first.locator('[data-act="pj-plan-use"]').click()
    saved(page, 2)
    page.wait_for_selector("#right .verdict.ok", timeout=LONG)
    idle(page)
    shot(page, "after-plan")
    view(page, "capacity")
    shot(page, "capacity")
    view(page, "grid")
    shot(page, "griddata")
    view(page, "evidence")
    page.evaluate("document.querySelector('.ev-ref').scrollIntoView({block: 'start'})")
    shot(page, "evidence")
    view(page, "map")
    page.click('#right [data-act="pj-finalize"]')
    page.wait_for_selector('#pjbar .pj-finalized:has-text("Finalized · version 3")', timeout=LONG)
    page.wait_for_selector("#right [data-pj-total]", timeout=LONG)
    idle(page)
    shot(page, "finalized")
    print("page errors:", errors)
