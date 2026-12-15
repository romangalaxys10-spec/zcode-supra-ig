"""Login once by hand in a normal Chrome window. I watch for the session cookie.

No Browser Use key, no password typing by the agent, no headless recaptcha fight.
The window is visible on purpose: Instagram trusts a human on a real display.

After SESSION_OK the profile is reused headless for posting.
"""

from __future__ import annotations

import asyncio
import os
import subprocess
import time
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path("/Users/d/.cache/supra-ig")
PROFILE = ROOT / "chrome-profile-manual"
STATE = ROOT / "ig-state.json"
SHOT = ROOT / "ig-manual-after.png"


def launch(profile: Path) -> int:
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    port_file = profile / "DevToolsActivePort"
    if port_file.exists():
        port_file.unlink()
    subprocess.Popen(
        [
            chrome,
            f"--user-data-dir={profile}",
            "--remote-debugging-port=0",
            "--no-first-run",
            "--no-default-browser-check",
            "--disable-sync",
            "--window-position=80,80",
            "--window-size=1100,780",
            "https://www.instagram.com/accounts/login/",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(30):
        try:
            if port_file.exists():
                parts = port_file.read_text().split()
                if len(parts) >= 2 and parts[0].isdigit():
                    return int(parts[0])
        except (FileNotFoundError, ValueError):
            pass
        time.sleep(1)
    raise RuntimeError("Chrome did not start")


async def main() -> None:
    PROFILE.mkdir(parents=True, exist_ok=True)
    port = launch(PROFILE)
    print("Chrome is open. Log into @supra.smm in that window.", flush=True)
    print(f"CDP port {port}. Waiting up to 10 minutes for sessionid...", flush=True)
    async with async_playwright() as pw:
        browser = await pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
        ctx = browser.contexts[0]
        ok = False
        for _ in range(200):  # 10 min
            await asyncio.sleep(3)
            try:
                cookies = {c["name"] for c in await ctx.cookies("https://www.instagram.com")}
            except Exception:
                continue
            if {"sessionid", "ds_user_id"} <= cookies:
                ok = True
                break
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        await page.screenshot(path=str(SHOT))
        if ok:
            await ctx.storage_state(path=str(STATE))
            os.chmod(STATE, 0o600)
            print("SESSION_OK", page.url, flush=True)
            print("saved", STATE, flush=True)
            print("profile ready for headless posting:", PROFILE, flush=True)
        else:
            print("TIMEOUT no sessionid", page.url[:80], flush=True)


if __name__ == "__main__":
    asyncio.run(main())
