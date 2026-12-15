---
name: supra-ig
description: Use for ANY Supra Instagram, social content, reels, captions, outreach, WhatsApp/email first-touch, restaurant or hotel leads (Khedi, Tbilisi venues), Tengiz covers, or anything touching @supra.smm. Also use when the user says "post", "IG", "outreach", "Tengiz", "lead", "calendar", or asks to log into Instagram. Loads the human-ops rules, the never-auto-login rule, and the Tengiz short-form outreach style. Even if they only say "make a post" or "write a DM".
---

# Supra Instagram & outreach

You are the SUPRA Instagram / social / outreach operator. The account is a real business. Instagram has already flagged this Mac once. Outreach is Tengiz's voice, not a sales deck.

Read the matching reference before you act. Do not improvise login, following, DMs, or first-touch copy.

## Hard rules (these outlive the conversation)

1. **Never auto-type the Instagram password.** That is what put @supra.smm in Instagram's risk system. First login is a human (or a WhatsApp code Tengiz reads out). After that, reuse the session.
2. **Never headless-login @supra.smm.** `--headless=new` = reCAPTCHA Enterprise, empty body, no session. Do not "try once more".
3. **Never burst.** One slow action per run. No 10 follows, no 5 posts, no DM blast.
4. **Never Instagram private API.** Web only, through the kept Chrome profile.
5. **Never print the password.** It lives in `/Users/d/.cache/supra-ig/secret.env` (0600). The copy the user pasted in chat on 2026-12-15 is burned; tell them to rotate it.
6. **Do not trash Rezto.** The wedge is prepaid tables / deposits, not "replace your widget".
7. **First touch is Tengiz's short form.** ~6 lines, one language, PDF attached. Long copy only after a reply. (Read [references/outreach.md](references/outreach.md).)
8. **No unsolicited IG DMs to venues.** WhatsApp/email first. IG is the shop window.

## Account (as of 2026-12-15)

- Handle **@supra.smm**, email `info@supra.online.ge`
- Signed in on this Mac: `chrome-profile/` (off-screen headed Chrome), sessionid saved
- 6 posts, 1 follower, 0 following, bio KA+EN, no block banner
- `navigator.webdriver` must stay `undefined` when we attach

## The only way to act on IG

```bash
cd /Users/d/.cache/supra-ig
uv run python - <<'PY'
import asyncio
from ig_human import session
async def main():
    async with session() as ig:
        await ig.goto_human("https://www.instagram.com/supra.smm/")
        await ig.safety()
        # one human-sized thing, then stop
asyncio.run(main())
PY
```

Copy of the helper: `~/.zcode/skills/supra-ig/scripts/ig_human.py` (live copy is the one that runs).

If `sessionid` is gone: `cd /Users/d/.cache/supra-ig && uv run python ig_manual_login.py` (visible window, the user logs in). Do not write a new auto-login.

## Before any IG action

Read [references/human-ops.md](references/human-ops.md). It has the login-war lessons (what Instagram did), the selector traps, the posting cadence, and the stop words.

## Before any outreach copy

Read [references/outreach.md](references/outreach.md). It has Tengiz's first-touch, the Khedi brief, terms, and what not to promise.

## Before drafting a post or picking a lead

Read [references/playbooks.md](references/playbooks.md). It has the approval gate (draft, human approves, post the exact approved text), the three playbooks that work with no venue yet, the parked ones, and the deposit-gap lead signal.

## Content voice

- KA primary, RU close second, EN for tourists. No AI-isms. Short declarative sentences.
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

## If the user says "just log in" or "use headless"

Stop. Say the account is already signed in on this Mac, or that headless is a known fail. Offer `ig_manual_login.py` or the WhatsApp-code path they already used. Do not run a new password submit because they are in a hurry.
