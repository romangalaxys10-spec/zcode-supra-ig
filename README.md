# supra-ig

ZCode skill / plugin for SUPRA Instagram (`@supra.smm`) and Tengiz outreach.

The operator manual for this account. Install it so a fresh session cannot forget the login war, the human-ops cadence, or Tengiz's first-touch.

## Install

**ZCode:** Plugin Marketplace → Add → Add Plugin Marketplace, paste this folder (or `https://github.com/romangalaxys10-spec/zcode-supra-ig`), then install `supra-ig`.

**Already on this Mac:** the live copy is `~/.zcode/skills/supra-ig/`. This repo is the published version of that skill.

## Hard rules

1. Never auto-type the Instagram password. First login is a human (or a WhatsApp code). After that, reuse the session.
2. Never headless-login `@supra.smm`. Headless Chrome = reCAPTCHA Enterprise, no session.
3. Never burst. One slow action per run. No 10 follows, no 5 posts, no DM blast.
4. Never Instagram private API. Web only, through the kept Chrome profile.
5. Never print the password. It lives in `/Users/d/.cache/supra-ig/secret.env` (0600) on the Mac that owns the account.
6. Do not trash Rezto. The wedge is prepaid tables / deposits, not "replace your widget".
7. First touch is Tengiz's short form. ~6 lines, one language, PDF attached. Long copy only after a reply.
8. No unsolicited IG DMs to venues. WhatsApp/email first. IG is the shop window.

## What's inside

| Path | What it is |
|---|---|
| `skills/supra-ig/SKILL.md` | The operator skill: when it fires, hard rules, how to attach |
| `skills/supra-ig/references/human-ops.md` | Login war, webdriver patch, cadence, stop words |
| `skills/supra-ig/references/outreach.md` | Tengiz first-touch, Khedi brief, terms, IG voice |
| `skills/supra-ig/references/playbooks.md` | Approval gate, post playbooks, deposit-gap lead signal (from studying sellbird) |
| `skills/supra-ig/scripts/ig_human.py` | The only way to act on IG: reuse profile, stealth, jitter, safety |
| `skills/supra-ig/scripts/ig_manual_login.py` | Visible Chrome, human types the login |
| `skills/supra-ig/scripts/ig_cloud_login.py` | Browser Use Cloud live-view login (needs a key) |
| `skills/supra-ig/scripts/ig_type_code.py` | Type a 6-digit code Tengiz reads out |

## Machine paths (this Mac)

Live helper, Chrome profile with the session, and `secret.env`:

```
/Users/d/.cache/supra-ig/
```

If that folder is gone, restore `scripts/` into it, `uv venv --python 3.12 && uv pip install 'browser-use==1.0.12' playwright`, then `ig_manual_login.py`. A wiped Chrome profile means a human logs in again. Do not auto-type the password because the profile is gone.

## Domain gates (already applied on this Mac)

`/smart`, `/fable` and `/fast` route Supra IG / outreach / Tengiz / `@supra.smm` into this skill before their own loop. `AGENTS.md` auto-invokes it. Installing this plugin on another Mac gives you the skill; the gates in `smart`/`fable`/`fast`/`AGENTS.md` still need the one-time embed (see `patches/`).

## Related

- [zcode-plugin-hub](https://github.com/romangalaxys10-spec/zcode-plugin-hub)
- Live account: [@supra.smm](https://www.instagram.com/supra.smm/)
- Product: [supra.online.ge](https://supra.online.ge)

## License

MIT. Do not put the Instagram password, session cookies, or `secret.env` in any commit.
