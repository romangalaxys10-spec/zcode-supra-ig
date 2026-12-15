"""The only way this Mac should touch @supra.smm going forward.

Rules baked in:
- Reuse chrome-profile. Never log in again.
- navigator.webdriver stays undefined.
- One slow, human-sized action per run. No bursts.
- Stop on any Instagram block text.
- Posting hours are Tbilisi time. Do not post at 04:00 unless asked.

Usage (later, when there is something to post):
    from ig_human import session
    async with session() as ig:
        page = ig.page
        await ig.goto_human("https://www.instagram.com/supra.smm/")
        await ig.safety()
"""

from __future__ import annotations

import asyncio
import contextlib
import os
import random
import subprocess
import time
from pathlib import Path

from playwright.async_api import BrowserContext, Page, async_playwright

ROOT = Path("/Users/d/.cache/supra-ig")
PROFILE = ROOT / "chrome-profile"
STATE = ROOT / "ig-state.json"

STEALTH = """
Object.defineProperty(navigator, 'webdriver', {get: () => undefined, configurable: true});
Object.defineProperty(navigator, 'languages', {get: () => ['en-US', 'en', 'ka'], configurable: true});
if (!window.chrome) window.chrome = {runtime: {}};
"""

BLOCK_WORDS = (
    "action blocked",
    "we limited",
    "try again later",
    "suspicious",
    "unusual",
    "temporarily blocked",
    "confirm your account",
    "checkpoint",
    "your account has been",
)


def _launch_headed_offscreen(profile: Path) -> int:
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
            "--window-position=-32000,-32000",
            "--window-size=1280,860",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    for _ in range(20):
        try:
            if port_file.exists():
                parts = port_file.read_text().split()
                if len(parts) >= 2 and parts[0].isdigit():
                    return int(parts[0])
        except (FileNotFoundError, ValueError):
            pass
        time.sleep(0.5)
    raise RuntimeError("Chrome did not start")


class HumanIG:
    def __init__(self, page: Page, ctx: BrowserContext):
        self.page = page
        self.ctx = ctx

    async def jitter(self, a=0.8, b=2.4):
        await asyncio.sleep(random.uniform(a, b))

    async def attach_stealth(self) -> None:
        await self.ctx.add_init_script(STEALTH)
        await self.page.evaluate(STEALTH)
        cdp = await self.page.context.new_cdp_session(self.page)
        await cdp.send("Page.addScriptToEvaluateOnNewDocument", {"source": STEALTH})
        wd = await self.page.evaluate("navigator.webdriver")
        if wd is not None:
            raise RuntimeError(f"navigator.webdriver is still {wd!r}")

    async def goto_human(self, url: str) -> None:
        await self.page.goto(url, wait_until="domcontentloaded")
        try:
            await self.page.wait_for_load_state("networkidle", timeout=8000)
        except Exception:
            pass
        await self.jitter(1.5, 3.0)

    async def scroll(self, px=350):
        await self.page.mouse.move(random.randint(300, 700), random.randint(300, 600))
        await self.page.mouse.wheel(0, px)
        await self.jitter(1.0, 2.2)

    async def type_human(self, locator, text: str):
        await locator.click()
        await locator.fill("")
        await self.jitter(0.3, 0.8)
        await locator.press_sequentially(text, delay=random.randint(70, 160))

    async def safety(self) -> None:
        body = (await self.page.locator("body").inner_text()).lower()
        hits = [w for w in BLOCK_WORDS if w in body]
        if hits:
            await self.page.screenshot(path=str(ROOT / "ig-BLOCKED.png"))
            raise RuntimeError(f"Instagram block text: {hits}. Screenshot ig-BLOCKED.png. STOP.")
        cookies = {c["name"] for c in await self.ctx.cookies("https://www.instagram.com")}
        if "sessionid" not in cookies:
            raise RuntimeError("lost sessionid; do not re-login from a script. Ask the human.")


@contextlib.asynccontextmanager
async def session():
    """Attach to the running Chrome, or start it from the kept profile."""
    port_file = PROFILE / "DevToolsActivePort"
    port = None
    if port_file.exists():
        try:
            port = port_file.read_text().split()[0]
        except Exception:
            port = None
    async with async_playwright() as pw:
        if port:
            try:
                browser = await pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
            except Exception:
                browser = None
        else:
            browser = None
        if browser is None:
            _launch_headed_offscreen(PROFILE)
            port = port_file.read_text().split()[0]
            browser = await pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
        ctx = browser.contexts[0]
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()
        ig = HumanIG(page, ctx)
        await ig.attach_stealth()
        cookies = {c["name"] for c in await ctx.cookies("https://www.instagram.com")}
        if "sessionid" not in cookies:
            raise RuntimeError("profile is not signed in. Use ig_manual_login.py as a human. Do not auto-login.")
        yield ig
        # keep cookies fresh on disk; leave Chrome running (off-screen, no disturb)
        with contextlib.suppress(Exception):
            await ctx.storage_state(path=str(STATE))
            os.chmod(STATE, 0o600)
