# No browser automation on Instagram. Ever.

2026-12-15: the `@supra.smm` account was blocked after a single session that logged in, cleared recaptcha, posted six tiles, and deleted twelve old posts through Playwright/CDP. Tengiz has to unblock it. This file is the research that explains why, and the only paths that are allowed after the unblock.

Written from Meta's own docs and a study of sellbird / GitHub publishing tools on 2026-12-15. Do not use this as a recipe to make automation "more human." The browser path is retired.

## What we actually did (the block is earned)

A single afternoon:

- Headless login → reCAPTCHA Enterprise
- Off-screen headed login → two-device prompt → WhatsApp code
- Then, through Playwright over CDP: 6 posts published, 12 old posts deleted, all in about half an hour
- `navigator.webdriver` was patched, typing was jittered, the profile was "warmed"

Instagram treated that as a bot festival, correctly. The account is now waiting on Tengiz to unblock it.

Every one of those signals is in Meta's own detection story: WebDriver / CDP, login storms, mass deletes, posting velocity, a cold account that suddenly publishes a grid. Patching `navigator.webdriver` does not save you. Jitter does not save you. A residential Mac does not save you after that volume.

**Do not write a "more human" Playwright script. Do not add anti-detect. Do not try residential proxies. Do not open Chrome on instagram.com from this Mac again.**

## Why browser automation is the wrong tool, not a tuning problem

Instagram's Terms of Use forbid automated access without the official API. Meta's 2025–2026 stack is built to catch exactly what we did: CDP attach, automation flags, device attestation, posting velocity, login storms, mass deletes.

Anti-detect browsers (Multilogin, GoLogin, Dolphin) and fingerprint patches are a cat-and-mouse that this business does not need to play. We lost. The account is the proof.

Private APIs (`instagrapi` and friends) are the same violation with more ban risk. Do not install them for this account.

## The three paths that are allowed after the unblock

### Path A — Human posts from the Instagram app (default)

The tiles are already designed and sitting in `Marketing Files/IG preview/v2/`. Tengiz or Roman opens the app, uploads the tile, pastes the caption, adds alt text. Zero ban risk. This is the path until a Graph API token exists.

Use Meta Business Suite or the Instagram app's built-in scheduler for the next posts. That is Meta's own tool, not automation we wrote.

### Path B — Official Instagram API with Instagram Login (the engineering path)

For when we want the agent to publish without touching a browser. This is Meta's supported product for a professional account, no Facebook Page required.

Account is already professional (the profile has a professional dashboard).

Setup, one time, after the unblock:

1. [Create a Meta app](https://developers.facebook.com/apps). Add the **Instagram** product. Use **API setup with Instagram login**.
2. Note the Instagram App ID and App Secret. Add an OAuth redirect URI (for example `https://supra.online.ge/ig/oauth`).
3. Access level: **Standard Access is enough** for accounts you own. No App Review for a single owned business account. Advanced Access is only for serving other people's accounts.
4. Send the owner to:
   ```
   https://www.instagram.com/oauth/authorize
     ?client_id=<APP_ID>
     &redirect_uri=<URI>
     &response_type=code
     &scope=instagram_business_basic,instagram_business_content_publish
   ```
   Old scopes (`business_basic`, `business_content_publish`) died on 2025-01-27. Use the `instagram_business_*` names.
5. Exchange the `code` (strip a trailing `#_`) for a short-lived token:
   `POST https://api.instagram.com/oauth/access_token` with `client_id`, `client_secret`, `grant_type=authorization_code`, `redirect_uri`, `code`.
6. Exchange for a long-lived token (60 days):
   `GET https://graph.instagram.com/access_token?grant_type=ig_exchange_token&client_secret=<SECRET>&access_token=<SHORT>`
7. Refresh before day 60:
   `GET https://graph.instagram.com/refresh_access_token?grant_type=ig_refresh_token&access_token=<LONG>`
   Token must be at least 24 hours old. If it expires, you start over at the OAuth screen.

Publish (Instagram Login host is `graph.instagram.com`):

```
POST https://graph.instagram.com/v<VERSION>/<IG_USER_ID>/media
  image_url=<PUBLIC_JPEG_URL>
  caption=<KA caption>
  alt_text=<KA alt>
Authorization: Bearer <LONG_TOKEN>

POST https://graph.instagram.com/v<VERSION>/<IG_USER_ID>/media_publish
  creation_id=<CONTAINER_ID>
```

Poll `GET /<CONTAINER_ID>?fields=status_code` for videos (`FINISHED` before publish). Images can publish when the container is ready.

**Rate limit: 100 API-published posts per 24 hours.** Check `GET /<IG_USER_ID>/content_publishing_limit`. We need one a day. The limit is not the problem. The browser was the problem.

Image rules: JPEG only (no MPO/JPS), must be on a **public URL** Meta can fetch, no local file on the standard image path. Host the tiles on `supra.online.ge` (or any public host) before calling the API. `alt_text` exists for image posts (since 2025-03-24). Reels and stories do not take `alt_text` the same way.

**Secrets:** App Secret and long-lived token live in the local secret store next to `secret.env`, 0600, never in the repo, never in a lesson card.

### Path C — A Meta-approved scheduler

Buffer, Later, Hootsuite, Meta Business Suite. They use Meta's API under the hood. For a small business that does not want to build an app, Meta Business Suite or the app scheduler is the same result as Path A with a calendar.

Do not connect a third-party scheduler that asks for the Instagram password. That is the same ToS problem.

## What we will not do

- Playwright / CDP / Chrome profiles on instagram.com
- Headless or off-screen or "stealth" browsers
- Anti-detect engines (Obscura, Multilogin, GoLogin, Dolphin, undetected-chromedriver)
- `instagrapi`, `instagram-private-api`, unofficial GraphQL
- Fingerprint patches, residential proxies for IG
- Mass posting, mass deletes, mass follows, mass DMs
- Login storms
- "Just this once, it's our own account"
- "The account is unblocked, so Chrome is safe now"

The own-account argument is how we got here. Own account, official API or the app. Nothing else.

## Why six posts in ten minutes was the trigger

A professional account that is days old, one follower, then: login from a CDP browser, recaptcha, WhatsApp code, six publishes, twelve deletes. That is not a small-business afternoon. That is a automation run. Meta's anomaly detection does not need a neural net to flag it.

Even on the official API, 100/day is a ceiling, not a target. Our cadence stays **one post a day**, Tbilisi 11:00–22:00, even after the API works.

## After Tengiz unblocks

1. Do not open instagram.com in any automated browser.
2. Roman or Tengiz posts the next tile from the app, or we finish Path B in one sitting (Meta app + OAuth + long-lived token + public image URL).
3. First API post: one tile, then wait a day. Do not rebuild the grid in an hour.
4. If Instagram shows a limit or checkpoint again, stop, wait for the human, do not script a retry.

## Hosting the tiles for Path B

The API fetches `image_url`. Options, first is best:

1. Upload the six 1080×1440 JPEG/PNG tiles to `supra.online.ge` (the product site already exists).
2. Any public host the user controls.
3. A public image host (Imgur and friends) — works, but the brand should own the URL.

Convert PNG tiles to JPEG before publishing (the API is JPEG-only for images).

## Sources

- [Instagram Platform content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing)
- [Instagram API with Instagram Login](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login)
- [Business login for that API](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/business-login)
- Sellbird study (2026-12-15): their product is cold email, not IG. Their lesson for us was the approval gate, not their send engine.

## One-line rule for the next session

If the plan is "open Chrome and post to Instagram," stop. The plan is the app, Meta Business Suite, or the Graph API. Tengiz unblocks the account. We do not earn the unblock back by automating Chrome harder.
