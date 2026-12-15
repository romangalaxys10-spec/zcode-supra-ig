"""Smooth Instagram login the way browser-use 1.0 intends for social media.

Repo recipe (skills/cloud/references/sessions.md, Social Media Automation):
  1. One cloud profile, reused forever.
  2. Same residential proxy country every time.
  3. First login is HUMAN, in the live view. The agent never types the password.
  4. Stop the browser to save the profile. Later runs skip login.

Usage:
  export BROWSER_USE_API_KEY=bu_...
  uv run python ig_cloud_login.py          # first time: prints liveUrl, waits for sessionid
  uv run python ig_cloud_login.py --check  # later: is the profile still signed in?
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import urllib.request
from pathlib import Path

from browser_use import Browser
from playwright.async_api import async_playwright

ROOT = Path("/Users/d/.cache/supra-ig")
PROFILE_NAME = "supra-ig"
PROFILE_ID_FILE = ROOT / "cloud-profile-id.txt"
PROXY_CC = "us"  # always the same country, per the repo's social-media recipe
API = "https://api.browser-use.com/api/v2"


def key() -> str:
    k = os.environ.get("BROWSER_USE_API_KEY", "").strip()
    if not k:
        raise SystemExit(
            "BROWSER_USE_API_KEY is not set.\n"
            "Get one: https://cloud.browser-use.com/new-api-key\n"
            "Or: uv run browser-use login\n"
            "Then: export BROWSER_USE_API_KEY=bu_..."
        )
    return k


def api(method: str, path: str, body: dict | None = None) -> dict:
    req = urllib.request.Request(
        f"{API}{path}",
        data=json.dumps(body).encode() if body is not None else None,
        headers={"X-Browser-Use-API-Key": key(), "Content-Type": "application/json"},
        method=method,
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
        return json.loads(raw) if raw else {}


def ensure_profile() -> str:
    """Return the cloud profile id for PROFILE_NAME, creating it if needed."""
    if PROFILE_ID_FILE.exists():
        return PROFILE_ID_FILE.read_text().strip()
    found = api("GET", f"/profiles?pageSize=100&query={PROFILE_NAME}")
    items = found.get("items") or found.get("data") or []
    for p in items:
        if p.get("name") == PROFILE_NAME:
            pid = p["id"]
            PROFILE_ID_FILE.write_text(pid)
            return pid
    created = api("POST", "/profiles", {"name": PROFILE_NAME})
    pid = created["id"]
    PROFILE_ID_FILE.write_text(pid)
    print(f"created cloud profile {PROFILE_NAME} -> {pid}")
    return pid


async def wait_for_session(ctx, minutes: float = 10) -> bool:
    print("waiting for Instagram sessionid (log in in the live view)...", flush=True)
    deadline = asyncio.get_event_loop().time() + minutes * 60
    while asyncio.get_event_loop().time() < deadline:
        await asyncio.sleep(3)
        try:
            cookies = {c["name"] for c in await ctx.cookies("https://www.instagram.com")}
        except Exception as e:
            print("cookie poll error", e, flush=True)
            continue
        if "sessionid" in cookies and "ds_user_id" in cookies:
            print("SESSION_OK", flush=True)
            return True
    return False


async def first_login() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    pid = ensure_profile()
    print("profile", pid, flush=True)
    bu = Browser(
        cloud_profile_id=pid,
        cloud_proxy_country_code=PROXY_CC,
        live_view=True,  # print + open the live URL
        captcha_solver=True,
        keep_alive=True,
        cloud_timeout=30,  # minutes, billed until stop
    )
    print("starting cloud browser (stealth + captcha solver + US residential)...", flush=True)
    try:
        await bu.start()
        print("LIVE_URL", bu.live_url, flush=True)
        if bu.live_url:
            import webbrowser

            webbrowser.open(bu.live_url)

        async with async_playwright() as pw:
            browser = await pw.chromium.connect_over_cdp(bu.cloud_cdp_url)
            ctx = browser.contexts[0]
            page = ctx.pages[0] if ctx.pages else await ctx.new_page()
            await page.goto("https://www.instagram.com/accounts/login/", wait_until="domcontentloaded")
            print("opened instagram login in the live view", flush=True)
            ok = await wait_for_session(ctx, minutes=12)
            await page.screenshot(path=str(ROOT / "ig-cloud-after.png"))
            if ok:
                await ctx.storage_state(path=str(ROOT / "ig-state.json"))
                os.chmod(ROOT / "ig-state.json", 0o600)
                print("saved local copy of cookies too", flush=True)
            else:
                print("no sessionid yet; profile still keeps whatever you did", flush=True)
    finally:
        await bu.stop()  # ends billing AND saves the profile
        print("browser stopped, profile saved", flush=True)
    print("next time: uv run python ig_cloud_login.py --check", flush=True)


async def check() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    pid = ensure_profile()
    bu = Browser(
        cloud_profile_id=pid,
        cloud_proxy_country_code=PROXY_CC,
        live_view=False,
        captcha_solver=True,
        keep_alive=False,
        cloud_timeout=10,
    )
    try:
        await bu.start()
        async with async_playwright() as pw:
            browser = await pw.chromium.connect_over_cdp(bu.cloud_cdp_url)
            ctx = browser.contexts[0]
            page = ctx.pages[0] if ctx.pages else await ctx.new_page()
            await page.goto("https://www.instagram.com/", wait_until="domcontentloaded")
            await asyncio.sleep(3)
            cookies = {c["name"] for c in await ctx.cookies("https://www.instagram.com")}
            print("url", page.url)
            print("cookies", sorted(cookies))
            print("SIGNED_IN" if {"sessionid", "ds_user_id"} <= cookies else "NOT_SIGNED_IN")
            await page.screenshot(path=str(ROOT / "ig-cloud-check.png"))
    finally:
        await bu.stop()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        asyncio.run(check())
    else:
        asyncio.run(first_login())
