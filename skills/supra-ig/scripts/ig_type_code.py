"""Type the Instagram code Tengiz reads out, then wait for the session."""

from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

from playwright.async_api import async_playwright

ROOT = Path("/Users/d/.cache/supra-ig")
port = (ROOT / "chrome-profile" / "DevToolsActivePort").read_text().split()[0]


async def main() -> None:
    if len(sys.argv) < 2:
        raise SystemExit("usage: uv run python ig_type_code.py 123456")
    code = sys.argv[1].replace(" ", "")
    async with async_playwright() as pw:
        browser = await pw.chromium.connect_over_cdp(f"http://127.0.0.1:{port}")
        ctx = browser.contexts[0]
        page = ctx.pages[0]
        print("URL", page.url, flush=True)
        loc = page.locator('input[name="code"], input[type="text"], input[type="tel"], input[inputmode="numeric"]').first
        await loc.wait_for(state="visible", timeout=15000)
        await loc.click()
        await loc.fill("")
        await loc.press_sequentially(code, delay=80)
        await asyncio.sleep(0.5)
        # Continue button or Enter
        try:
            await page.get_by_text("Continue").click(timeout=4000)
        except Exception:
            await loc.press("Enter")
        print("code submitted, waiting for session", flush=True)
        for i in range(90):
            await asyncio.sleep(2)
            try:
                cookies = {c["name"] for c in await ctx.cookies("https://www.instagram.com")}
                url = page.url
            except Exception as e:
                print("poll", e, flush=True)
                continue
            print(f"  {i:02d} {url[:80]} cookies={sorted(cookies)}", flush=True)
            if {"sessionid", "ds_user_id"} <= cookies:
                print("LOGIN_SUCCESS", url, flush=True)
                await ctx.storage_state(path=str(ROOT / "ig-state.json"))
                os.chmod(ROOT / "ig-state.json", 0o600)
                await page.screenshot(path=str(ROOT / "ig-now-in.png"))
                return
            body = (await page.locator("body").inner_text()).lower()
            if any(k in body for k in ("incorrect", "wrong code", "try again", "expired")):
                print("CODE_ERROR", body[:300], flush=True)
                await page.screenshot(path=str(ROOT / "ig-code-error.png"))
                return
        print("TIMEOUT", page.url[:80], flush=True)


if __name__ == "__main__":
    asyncio.run(main())
