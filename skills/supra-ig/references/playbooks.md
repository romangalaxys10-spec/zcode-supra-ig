# Post playbooks and lead signals

Distilled from reading sellbird (github.com/ethanplusai/sellbird, commit b9787e4, 2026-12-11) on 2026-12-15. Written in our own words. Sellbird is AGPL-3.0: read it for ideas, do not vendor its files into our repos.

Sellbird itself is a cold-email machine (mailbox, warmup, email verifier). That part does not apply: Supra's first touch is WhatsApp in Tengiz's voice. Do not install or run it for outreach.

## The approval gate (applies to every post)

1. A post comes from a playbook that is switched on. No playbook, no post.
2. I draft one post and say what I drafted. I do not queue a week unasked.
3. A human approves, edits, or skips.
4. I post the approved text exactly: same words, same line breaks. If it needs a change, it is a new draft.
5. I never invent a venue, a customer, a quote, a number, or an event. If I do not have a real one, I ask and draft nothing.
6. I do not like, follow, comment, or message as the user unless asked for that one action.
7. Not every post ends with the same call to action. A "write us" ask once in three posts is plenty.

## A playbook

A markdown file that starts with four header lines: `name`, `platforms`, `cadence`, `summary`. Then what it needs from the user, the shape, the length per platform, and what not to do. Instagram limit is 2,200 characters; aim far below.

### Playbooks that work today (no venue needed)

**Customer questions** (Instagram, one a week)
Take one question venue owners actually ask and answer it so well they could act without calling us.
- Source, in order: Tengiz's real WhatsApp replies, then questions in lead conversations, then what the user tells me. Never a question nobody asked.
- Shape: the question in their words. The short answer. The one thing people get wrong and what to check. One line on when to call.
- Instagram: the short answer and the one check, three or four lines, KA.
- Examples of real themes to confirm with Tengiz first: what happens to the deposit when the guest cancels; whether guests accept prepay; who sets the deposit size.
- Do not state a price, a rule, or a statistic unless the user gave it.

**Local and seasonal** (Instagram, when something happens)
Something is happening where Tbilisi venues are. Say the one useful thing about it.
- Shape: what is happening. The one thing to check this week. What we can do about it, one line.
- Instagram: two or three lines and a photo the user took.
- A week late is too late. No manufactured urgency, no prices or discounts, nothing pleased-sounding after a hard event.
- First candidate: New Year. 31 December is the night an empty booked table hurts most. Useful check: is there a phone number and a deposit on every 31 Dec table. Window roughly 18 to 29 December 2026; after that it is late.

**How it works** (Instagram, ours)
The three steps: the venue's page, date and time, deposit. Deposit credits to the bill.

### Parked until there is a real venue

- **Finished work**: a before and after of a job done, with one detail only we would know. Needs a real venue, their neighbourhood, and their ok for photos.
- **In their words**: a customer's exact words, with their permission and the naming they agreed to.
- The user said on 2026-12-15: no real venue yet, skip naming venues. Keep these parked.

## Voice check before any post or message

Read the user's approved posts and Tengiz's covers first. No hashtag walls (three to five local tags). No emoji the user would not type. Banned shapes: dashes between words, "excited to announce", "I'd love to", "just following up", "wanted to", "imagine if", "game-changer", more than one exclamation mark.

## Lead signal for outreach (the deposit gap)

Sellbird's `NO_ONLINE_BOOKING` idea, turned for Supra. A good lead has a reason behind it that we can state in one line.

A Supra lead is best when all three hold:
1. They already believe in online booking: a public booking widget (rezto.app and similar) or bookings through Instagram.
2. The public page takes no deposit or prepay.
3. The table is worth holding: open past 23:00, a rooftop or terrace, or a destination dinner. Khedi is the pattern.

Phone-only venues are a weaker lead: they have to be sold on online booking first.

Rules for using a signal:
- One signal per message. Two stacked reads as surveillance.
- Say only what the signal proves. "Saw a booking page with no deposit on it" is fine. Guessing their no-show rate is not.
- A wrong specific is worse than a right generic.
- Public venue WhatsApp or info@ only. Never a personal number.

## Venue discovery

Sellbird finds venues on OpenStreetMap with `amenity=restaurant` around a point, then reads each website (three requests, no model). The same query shape can build a Tbilisi list: centre on a point, radius in metres, pull `name`, `website`, `contact:phone`, `opening_hours`, `cuisine`.

Status: unverified for Tbilisi. On 2026-12-15 every public Overpass mirror answered 502 or an error page on three tries. Retry on another day, or use a paid listings source. Never treat a throttled run as "no venues here".

## Follow-up bump (after first touch, no reply)

One bump after four to seven days. One or two sentences. New information, never a re-pitch. Then stop. A short bump is the follow-up that works; a long one reads as pressure.

## A call to action to test

Tengiz's form asks for 15 minutes on the phone. Sellbird's docs claim an ask that gives something either way (a mock guest page of their venue) beats a meeting ask. That is their claim, not something we measured. If Tengiz agrees, try "want us to send a mock page of your venue as a guest sees it?" on one batch and compare replies. Do not change his approved copy without his yes.
