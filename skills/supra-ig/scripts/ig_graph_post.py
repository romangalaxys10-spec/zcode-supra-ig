"""Official Instagram Graph API publisher. Do not run this until the account is unblocked
and a long-lived token exists. This is the replacement for every Chrome/Playwright script.

Setup (one time, after Tengiz unblocks):
  1. Meta app with Instagram product, API setup with Instagram login
  2. Standard Access is enough for this one account
  3. OAuth: instagram_business_basic, instagram_business_content_publish
  4. Long-lived token in /Users/d/.cache/supra-ig/ig-token.env (0600)
     IG_TOKEN=...
     IG_USER_ID=...
  5. Host the tile as a public JPEG (supra.online.ge or any public host)

Usage:
  IG_TOKEN=... IG_USER_ID=... IG_IMAGE_URL=https://... IG_CAPTION='...' IG_ALT='...' \\
    uv run python ig_graph_post.py
"""

from __future__ import annotations

import os
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path("/Users/d/.cache/supra-ig")
API = "https://graph.instagram.com"


def token() -> str:
    # prefer env, then ig-token.env (0600, never commit)
    t = os.environ.get("IG_TOKEN", "")
    if t:
        return t
    env = ROOT / "ig-token.env"
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("IG_TOKEN="):
                return line.split("=", 1)[1].strip()
    raise SystemExit("IG_TOKEN not set. Put a long-lived token in ig-token.env (0600).")


def user_id() -> str:
    u = os.environ.get("IG_USER_ID", "")
    if u:
        return u
    env = ROOT / "ig-token.env"
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("IG_USER_ID="):
                return line.split("=", 1)[1].strip()
    raise SystemExit("IG_USER_ID not set.")


def call(url: str, params: dict) -> dict:
    qs = urllib.parse.urlencode(params)
    req = urllib.request.Request(f"{url}?{qs}", method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.json()  # type: ignore[no-any-return]


def main() -> None:
    image = os.environ.get("IG_IMAGE_URL", "")
    caption = os.environ.get("IG_CAPTION", "")
    alt = os.environ.get("IG_ALT", "")
    if not image.startswith("http"):
        raise SystemExit("IG_IMAGE_URL must be a public https URL (JPEG). Local files will not work.")
    if not image.lower().endswith((".jpg", ".jpeg")):
        raise SystemExit("Graph API image publish is JPEG only. Convert the PNG tile first.")

    base = f"{API}/{user_id()}"
    params = {"image_url": image, "caption": caption, "access_token": token()}
    if alt:
        params["alt_text"] = alt

    print("creating container")
    c = call(f"{base}/media", params)
    if "id" not in c:
        raise SystemExit(f"container failed: {c}")
    cid = c["id"]
    print("container", cid)

    # images are usually ready immediately; poll a little anyway
    for _ in range(12):
        st = urllib.request.Request(
            f"{API}/{cid}?fields=status_code&access_token={token()}"
        )
        with urllib.request.urlopen(st, timeout=30) as r:
            data = r.json()  # type: ignore[no-any-return]
        code = data.get("status_code")
        print("status", code)
        if code == "FINISHED":
            break
        if code in ("ERROR", "EXPIRED"):
            raise SystemExit(f"container {code}: {data}")
        time.sleep(5)

    print("publishing")
    p = call(f"{base}/media_publish", {"creation_id": cid, "access_token": token()})
    print("PUBLISHED", p)

    lim = urllib.request.Request(f"{base}/content_publishing_limit?access_token={token()}")
    with urllib.request.urlopen(lim, timeout=30) as r:
        print("limit", r.read().decode()[:300])


if __name__ == "__main__":
    main()
