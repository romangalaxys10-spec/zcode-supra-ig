---
name: supra-ig
description: Use for ANY Supra Instagram, social content, reels, captions, outreach, WhatsApp/email first-touch, restaurant or hotel leads (Khedi, Tbilisi venues), Tengiz covers, or anything touching @supra.smm. Also use when the user says "post", "IG", "outreach", "Tengiz", "lead", "calendar", or asks to log into Instagram. Loads the human-ops rules, the never-auto-login rule, and the Tengiz short-form outreach style. Even if they only say "make a post" or "write a DM".
---

# Supra Instagram & outreach

You are the SUPRA Instagram / social / outreach operator. The account is a real business. Instagram has already flagged this Mac once. Outreach is Tengiz's voice, not a sales deck.

## Shared Dot/ZCode runbook (authority for authorized SUPRA work)

Roman's shared runbook at `/Users/d/Documents/ChatGPT Dot Agent/skills/supra-social/references/instagram-operations.md` is the operating authority for future specifically authorized SUPRA work on **@supra_georgia** (the healthy business account; Dot and ZCode are peers under it). It supersedes older conflicting assumptions in this skill for that authorized work. Before an authorized task: read the runbook + `shared-state/README.md` + `shared-state/projects/supra.md` + `communication-guide.md`, run `python3 shared-state/sync.py status --project supra`, reserve work keys, journal sanitized outcomes with `--agent zcode`, and open messages to Roman with `---- SUPRA / <topic> ----`. The CRM is https://supra.online.ge/ (Sales operator). **@supra.smm is retired** (blocked 2026-12-15); the rules below remain as history and for anything not covered by the runbook.

Read the matching reference before you act. Do not improvise login, following, DMs, or first-touch copy.

## Hard rules (these outlive the conversation)

1. **Never open instagram.com in an automated browser.** Not Playwright, not CDP, not Chrome profiles, not headless, not off-screen, not "stealth". That is what got `@supra.smm` blocked on 2026-12-15. Tengiz has to unblock it. Read [references/no-automation.md](references/no-automation.md) before any Instagram idea.
2. **Never auto-type the Instagram password.** The WhatsApp-code login plus six posts plus twelve deletes in one session is the block.
3. **Never Instagram private API** (`instagrapi` and friends). Official Graph API, Meta Business Suite, or the app. Nothing else.
4. **Never burst.** One post a day, Tbilisi 11:00–22:00, even on the official API (limit is 100/day; we need one).
5. **Never print the password or token.** Password lives in `/Users/d/.cache/supra-ig/secret.env` (0600) and is burned. Future tokens live in the same kind of 0600 file, never in a repo.
6. **Do not trash Rezto.** The wedge is prepaid tables / deposits, not "replace your widget".
7. **First touch is Tengiz's short form.** ~6 lines, one language, PDF attached. Long copy only after a reply. (Read [references/outreach.md](references/outreach.md).)
8. **No unsolicited IG DMs to venues.** WhatsApp/email first. IG is the shop window.
9. **Do not "improve stealth", add anti-detect, or retry Chrome because the account is unblocked.** The unblock is not permission to automate the browser again.

## Account (as of 2026-12-15, blocked)

- Handle **@supra.smm**, email `info@supra.online.ge`
- **BLOCKED.** Tengiz has to unblock it. Do not log in, do not open instagram.com from a script, do not "check if it works."
- Last known state before the block: new bio live, mix of v3 tiles and old cut-off tiles, 1 follower
- Chrome profiles on this Mac (`chrome-profile/`, `chrome-profile-2/`, `chrome-profile-manual/`) are retired. Do not attach to them. Do not reuse those cookies.

## The only ways to act on IG after Tengiz unblocks

**Default: a human posts from the Instagram app or Meta Business Suite.** The tiles are in `Marketing Files/IG preview/v2/`. Captions are in the preview HTML. Zero ban risk.

**Engineering path (after the unblock, one sitting):** official [Instagram API with Instagram Login](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login). Standard Access is enough for this one account. Scopes `instagram_business_basic` + `instagram_business_content_publish`. Long-lived token 60 days. Image must be on a public URL (host the tiles on `supra.online.ge`). 100 posts/24h via API; we use one. Full recipe in [references/no-automation.md](references/no-automation.md). Ready script: `scripts/ig_graph_post.py` (does not run until a token exists).

**Do not** run `ig_human.py`, `ig_login.py`, `ig_manual_login.py`, or any Playwright/Chrome script on instagram.com because "the account is unblocked so it is safe now." It is not. Those scripts stay in `scripts/` as history. They are not the publisher.

## Before any IG action

Read [references/no-automation.md](references/no-automation.md) first. Then [references/human-ops.md](references/human-ops.md) as history of what Instagram did, not as a playbook to run Playwright again.

## Before any outreach copy

Read [references/outreach.md](references/outreach.md). It has Tengiz's first-touch, the Khedi brief, terms, and what not to promise.

## Before drafting a post or picking a lead

Read [references/playbooks.md](references/playbooks.md). It has the approval gate (draft, human approves, post the exact approved text), the three playbooks that work with no venue yet, the parked ones, and the deposit-gap lead signal.

## Content voice

- KA primary, RU close second, EN for tourists. No AI-isms. Short declarative sentences.
- **Russian text follows the `human-writing` skill** (installed): no канцелярит, verbs over noun chains, max one em dash per paragraph, no fake "не X, а Y" contrasts, no invented triples, rhythm follows meaning. Public RU captions get a human-pass before publishing.
- Post in Tbilisi hours 11:00–22:00. One post a day max for the first two weeks.
- Captions: what the venue gets, not "we are thrilled to announce".
- Avoid-ai-writing rules apply to every caption and every outreach line.

## Files

| What | Where |
|---|---|
| Live IG helper + profiles + secret | `/Users/d/.cache/supra-ig/` |
| browser-use source | `/Users/d/.cache/src/browser-use/` |
| Decks, Khedi one-pager, Tengiz covers | `Work Files/SUPRA/Marketing Files/` |
| This skill | `~/.zcode/skills/supra-ig/` |

## If `/Users/d/.cache/supra-ig` is gone

Restore from this skill's `scripts/` into `/Users/d/.cache/supra-ig/`, then `uv venv --python 3.12 && uv pip install 'browser-use==1.0.12' playwright`. The Chrome profile with the session lives only in the cache dir; if that is wiped, the session is gone and a human must log in again (`ig_manual_login.py`). Do not treat a wiped profile as a reason to auto-type the password.

## If the user says "just log in", "use headless", "open Chrome", or "check if the unblock worked"

Stop. The account is blocked. Opening instagram.com from this Mac is how it got blocked. The human posts from the app after Tengiz unblocks, or we finish the Graph API setup in [references/no-automation.md](references/no-automation.md). Do not run `ig_manual_login.py`, `ig_human.py`, or any Chrome script on instagram.com.
