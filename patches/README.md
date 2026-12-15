# Domain gates for existing skills

One-time embeds so `/smart`, `/fable` and `/fast` hand Supra IG / outreach / Tengiz / `@supra.smm` to this skill instead of running their own loop.

Apply by pasting the named block into the target skill. Already applied on the Mac that owns `@supra.smm`.

## /smart (`~/.zcode/skills/smart/SKILL.md` and `zcode-smart-skill`)

After "State lives ONLY in ledger files.":

```markdown
## Domain gate — load before the ledger

If the task is Supra Instagram, outreach, Tengiz WhatsApp, a venue lead (Khedi or
otherwise), posting, captions, or anything touching `@supra.smm`: invoke the
`supra-ig` skill first and follow it. Do not open a GVS5H ledger for a caption,
a first-touch message, or an IG login. The ledger is for hard algorithmic /
concurrency / failed-twice engineering work. IG human-ops and Tengiz voice win
over "solve this properly" ceremony.
```

## /fable plugin (`skills/fable/SKILL.md`, Step 0)

Prepend to Step 0 — ROUTE:

```markdown
**Domain short-circuit:** if the task is Supra Instagram, outreach, Tengiz
WhatsApp, a venue lead, posting, or anything touching `@supra.smm`, invoke the
`supra-ig` skill and follow it. Do not retrieve HF sessions or open a smart
ledger for a caption or a first-touch. Never auto-type the Instagram password.
```

## /fable launcher quick reference

```markdown
- **Supra IG / outreach / Tengiz / `@supra.smm`:** invoke the `supra-ig` skill
  first and follow it. Do not retrieve HF sessions for a caption or a first-touch.
  Never auto-type the Instagram password; never headless-login that account.
  Record IG lessons with `record.js` (no password in the card).
```

## /fast

After the Escalation Clause:

```markdown
## Domain override: Supra IG / outreach
If the task is Supra Instagram, outreach, Tengiz WhatsApp, a venue lead, or `@supra.smm`:
load the `supra-ig` skill and follow it. Human-ops (never auto-type the IG password,
never headless-login, no bursts, Tengiz short form first) win over zero-ceremony.
Still be brief. Do not invent a new login script because /fast is on.
```

## AGENTS.md

```markdown
# Supra IG / outreach (auto-trigger + always-on for that domain)

- The `supra-ig` skill (`~/.zcode/skills/supra-ig/SKILL.md`, also in
  `~/Documents/Projects/Market Researches/plugins/supra-ig`) is the operator
  manual for `@supra.smm`, Tengiz outreach, venue leads (Khedi included),
  captions, and any Instagram login on this Mac.
- AUTO-INVOKE it when the task is IG, social, outreach, WhatsApp first-touch,
  Tengiz, Khedi, posting, or Instagram login. Do not auto-type the password.
  Do not headless-login `@supra.smm`. Do not burst follows/DMs.
- First touch is Tengiz short form; PDF does the selling; wedge = deposits,
  not Rezto replacement. Live session: `/Users/d/.cache/supra-ig/chrome-profile`.
- /smart and /fable route here first for that domain (domain gate at the top
  of each skill). /fast does not skip these rules.
```

And in the fast-mode exceptions:

```
and `supra-ig` takes over for Instagram / outreach / Tengiz / `@supra.smm`.
```
