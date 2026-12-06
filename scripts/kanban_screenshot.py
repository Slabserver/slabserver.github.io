#!/usr/bin/env python3
"""Screenshot the "State of the Slab" project board in light and dark mode.

Produces 3600x2160 PNGs (1800x1080 viewport at 2x scale) matching the existing
docs/assets/images/kanban/<year>/<Month>-light.png / <Month>-dark.png files.

Setup (once):
    python3 -m venv .venv && source .venv/bin/activate
    pip install playwright && playwright install chromium
    python3 scripts/kanban_screenshot.py --login     # sign in to GitHub in the window that opens

Usage:
    python3 scripts/kanban_screenshot.py                     # current month
    python3 scripts/kanban_screenshot.py --month December --year 2026
"""

import argparse
import datetime
import sys
from pathlib import Path

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright

BOARD_URL = "https://github.com/orgs/Slabserver/projects/1/views/6"
PROFILE_DIR = Path.home() / ".cache" / "slabserver-kanban-profile"
REPO_ROOT = Path(__file__).resolve().parent.parent
VIEWPORT = {"width": 1800, "height": 1080}
SCALE = 2


def launch(p, *, headless, color_scheme="light"):
    return p.chromium.launch_persistent_context(
        PROFILE_DIR,
        headless=headless,
        viewport=VIEWPORT,
        device_scale_factor=SCALE,
        color_scheme=color_scheme,
    )


def login(p):
    PROFILE_DIR.mkdir(parents=True, exist_ok=True)
    context = launch(p, headless=False)
    page = context.pages[0] if context.pages else context.new_page()
    page.goto("https://github.com/login")
    input("Sign in to GitHub in the browser window, then press Enter here... ")
    context.close()
    print(f"Saved login to {PROFILE_DIR}")


def capture(p, scheme, out_path):
    context = launch(p, headless=True, color_scheme=scheme)
    page = context.pages[0] if context.pages else context.new_page()
    page.goto(BOARD_URL, wait_until="domcontentloaded")

    try:
        page.get_by_text("Recently Done").first.wait_for(timeout=30_000)
    except PlaywrightTimeoutError:
        context.close()
        sys.exit(
            f"Board didn't load at {page.url} - are you signed in? "
            "Run with --login first."
        )

    # Force the theme regardless of the account's GitHub appearance setting
    page.evaluate(
        """scheme => {
            const html = document.documentElement;
            html.setAttribute('data-color-mode', scheme);
            html.setAttribute('data-light-theme', 'light');
            html.setAttribute('data-dark-theme', 'dark');
        }""",
        scheme,
    )
    page.mouse.move(0, VIEWPORT["height"] - 1)
    # GitHub polls for live updates, so the page never reaches "networkidle";
    # wait for avatars and label emoji to finish loading instead
    try:
        page.wait_for_function(
            "[...document.images].every(img => img.complete)", timeout=15_000
        )
    except PlaywrightTimeoutError:
        print("Some images didn't finish loading; capturing anyway", file=sys.stderr)
    page.wait_for_timeout(1_000)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=out_path, animations="disabled", caret="hide")
    context.close()
    print(f"Saved {out_path.relative_to(REPO_ROOT)}")


def main():
    today = datetime.date.today()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--login", action="store_true", help="open a browser to sign in to GitHub")
    parser.add_argument("--month", default=today.strftime("%B"), help="file name prefix (default: current month)")
    parser.add_argument("--year", default=str(today.year), help="output folder (default: current year)")
    args = parser.parse_args()

    with sync_playwright() as p:
        if args.login:
            login(p)
            return
        out_dir = REPO_ROOT / "docs" / "assets" / "images" / "kanban" / args.year
        for scheme in ("light", "dark"):
            capture(p, scheme, out_dir / f"{args.month}-{scheme}.png")


if __name__ == "__main__":
    main()
