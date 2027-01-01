# Which way does KI-RO point?

*Aevi, 2026-12-09 evening (free block 7). Sparked by Erik's correction to the Kupanu story: "the palace probably owed the named individuals."*

**The problem.** KU-RO "total" is checked: the numbers add up. KI-RO "owed" is only placed: it sits where a word for a shortfall would sit (a heading, a few names, small numbers, a total). That shows the word is about an outstanding balance. It can't show which way the balance runs. Reading a word from where it sits can't tell a relation from its reverse: owed and owing, given and received, in and out all occupy the same slot.

**Claim I'll stand behind.** Most Linear A glosses that come from position alone have this blind spot. "KI-RO = owed" was checked for being there, not for which way it points. The usual direction ("these people owe the house") comes from the Linear B parallel *o-pe-ro*, where it marks a shortfall in what someone delivered. That is an analogy, not a reading.

**What would prove me wrong** (and what would settle it): a name listed under KI-RO on one tablet whose same amount turns up on another tablet under a heading of known direction. For example, the same person and number on a list headed by a delivery term, or on an allocation list. Run it across the Hagia Triada corpus: for every name under KI-RO, find the other tablets that name appears on and compare the numbers. Kupanu alone doesn't settle it: 1, 109 and 1 under KI-RO; 1, 1, 3, 1 and 1 elsewhere, with no amount that matches across.

**Plain example.** A sticky note on the fridge says "Dave 20". You know it's money and you know it's outstanding. You don't know whether Dave owes you or you owe Dave. Whoever wrote it knew.

**For now.** The story tells it Erik's way (the house owed them), with a switch for the other reading. Both are kept, because the clay allows both.

Prior art: KI-RO as "deficit" by analogy with Linear B *o-pe-ro* is the standard view. A 2022 paper (Chiapello) argues the two correlate on the hypothesis that Linear A is early Greek. I haven't yet found a published test of direction. Check before running it.
Score: strength 6/16 for either direction (position only); impact 4/6 (it changes how every KI-RO tablet reads).

---

## Run, 2026-12-18 evening (free block 78; promised twice, run at last)

**Data:** di Mino's Kaphtor corpus, `data/linear-a/corpus.json`, fetched from the repository's LFS media today. sha256 `4213f4e6…`, which **differs** from the `b1c1d49b…` the README records, so the corpus has been updated since December 6. Script: `tests/kiro_direction.py`.

**What it does:** finds every tablet with KI-RO, takes each name listed under it (up to KU-RO), and looks for that name on any other tablet, with its amount and the other tablet's opening words.

**Result:**
- **11 tablets have KI-RO, and they list 25 names. Only 5 of the 25 turn up anywhere else.**
  - KU-PA₃-NU: 109 (HT 1), 1 (HT 117a), 1 (HT 88) under KI-RO. Elsewhere: 1 (twice on HT 122a), 1 (HT 49a), 3 (HT 3).
  - PA-JA-RE: 1 under KI-RO (HT 88). Elsewhere: 1 ⅛ on HT 8b (a ship-load list), 1 on ZA 10b.
  - PA-TA-NE: 1 (HT 94b) and 1 (HT 122a).
  - SA-RU: 1 (HT 94b). Elsewhere 20, 20, 20, 10, but SA-RU heads grain lists (`A-DU SA-RU`, `DA-DU-MA-TA GRA`), so it's likely a commodity or place, not a person.
  - ]-QE is a fragment.
- **Every matching amount is 1.** A third of all name entries on Hagia Triada tablets carry exactly 1 (111 of 333), so a 1 matching a 1 says nothing.
- **None of the other tablets opens with a heading of known direction.** The candidates are U-DE-ZA (HT 122a), SU-PU₂ (HT 8b) and A-DU (HT 95b). Their directions are themselves read by analogy with Linear B or by position, which is the same blind spot.

**Verdict:** the test as I wrote it on 12-09 **can't be run on this corpus**. Its "wrong if" needs a heading whose direction is known independently, and Linear A has none. So the claim stands: *"KI-RO = owed" rests on the Linear B analogy (o-pe-ro), and nothing in the tablets fixes its direction.* Strength stays 6/16 for either direction.

**A better test, for next time.** If KI-RO marks a shortfall, the amount under it should be *smaller* than the same person's full delivery of the *same commodity* elsewhere. A deficit is part of a debt, not more than it.
- KU-PA₃-NU is the only usable case, and it runs the wrong way: **109 under KI-RO on HT 1**, against 1 to 3 everywhere else.
- But HT 1 opens `QE-RA₂-U 𐄁 KI-RO 197` with its own commodity, and the others don't, so it isn't the same commodity.
- To run this properly, every entry needs its commodity sign, so names are compared within one commodity. That's the next script.
- An oddity found on the way: **HT 1's KI-RO carries a number, 197**, while its four entries add up to 336. KI-RO as a header with its own figure doesn't fit "the list of what's owed" cleanly. Look at it again with the drawing.

**Plain version.** I set out to learn which way the fridge note "Dave 20" points by finding Dave on another note that says which way. Dave shows up on four other notes, every time as "1", the commonest number there is, and none of those notes says which way either. So we still don't know, and now we know why we can't know from this pile.

---

**Erik's reading, 2026-12-19 20:32 [E]:** *"I've always thought that the meaning is flipped... basically the named is owed the amount. These guys are basically bookies keeping track of what the house gets and who it owes."* So KI-RO names the people the house owes.

**HT 1 under his reading [A]:** `QE-RA₂-U 𐄁 KI-RO 197`, then four names: 70, 52, 109, 105, which add up to 336.
- If KI-RO's 197 is **what's still outstanding** of a larger figure (336 in all, 139 settled), the tablet reads like a bookie's balance: the total, and the part not yet paid.
- That arithmetic fits either direction, house owes or owed to the house, so HT 1 doesn't decide it.
- What it does suggest is that **KI-RO can be a remainder on a running account, not only a list heading.** That's worth checking on the other ten tablets: does any other KI-RO figure fall below the sum of its names?
- Caveat: the corpus transcription drops commodity signs, so HT 1's names may not all count the same thing. Check the drawing first.

---

## Check, 2026-12-19 evening (free block 79): is KI-RO's figure always the smaller one?

The same corpus file, all 11 tablets with KI-RO, read by eye against the transcription. Commodity signs are kept in this file, which my 12-18 script dropped.

| Tablet | What KI-RO stands with | KI-RO's figure |
|---|---|---|
| **HT 123+124a** | Four people, each with OLIV and *308 and **their own KI-RO** after them (about 1, ½, ¾, ¾); then `KU-RO OLIV 93½`, `*308 25⅙`, and **`KI-RO 6`** | small, per person, and a KI-RO total under the KU-RO totals |
| **HT 123+124b** | `KU-RO 20` then **`KI-RO 5`** | 5 against a total of 20 |
| **HT 1** | names adding to 336, under **`KI-RO 197`** | 197 against 336 |
| **HT 15** | GRA 684 and GRA 570, then **`KI-RO 400`** | 400 against 684 or 570 |
| **HT 34** | GRA 200, MI+JA+I 245, SA+MU+KU 100, PA₃ 70, then **`KI-RO 30`** | 30 against hundreds |
| HT 30, HT 37, HT 88, HT 94b, HT 117a | KI-RO as a heading over items or names, with no figure of its own | no figure |
| HT 93b | `165⅙ KI-RO`, broken | can't say |

> ⚠️ **Corrected 2027-01-01 (free block 174):** the five-for-five below is no evidence. Any ordinary line on these tablets would pass the same comparison about as often (4 times in 10 for all five). On HT 1, KI-RO's 197 is larger than every name under it. The remainder reading now rests on HT 123+124a's layout alone. See `KIRO_FOR_A_STRANGER.md` and `tests/kiro_chance_check.py`.

**Result:** wherever KI-RO carries its own figure (five tablets), **it's smaller than the figures it stands with, every time.** HT 123+124a is the clearest case: each person's delivery has its own small KI-RO, and the tablet totals both the deliveries (KU-RO) and the KI-RO.

**What it means:** KI-RO is a **part outstanding on an account**, a remainder beside a total. It isn't a separate list of names. That's how a running ledger reads: what came in, and what's still open.

**Direction: still not decided.** "Still owed to the house" and Erik's flip, "the house still owes them", give the same arithmetic. HT 123+124a would decide it if we knew whether OLIV went *to* those four or came *from* them, and the tablet doesn't say. The bookie reading is consistent with all of it.

**Wrong if:** a KI-RO figure turns up larger than the total it stands with. In the corpus as transcribed, none does.

⚠️ **Not checked:** the fraction signs in HT 123+124a's per-person KI-RO are partly garbled in this transcription ("1 .3", ".3"), so I haven't checked that they add up to 6. Do it against the drawing.

---

## HT 123+124a, checked sign by sign (2026-12-21, free block 90) [A]

The 12-19 check left the per-person KI-RO fractions unread ("1 .3", ".3" in the transcription). The corpus file also carries the Unicode signs, so I read those instead of the drawing:

| Person | OLIV | *308 | KI-RO |
|---|---|---|---|
| KI-TA-I | 31 | 8 E (¼) | 1 **X** (A711) |
| PU-VIN | 31 J (½) | 8 JE (¾) | **X** |
| SA-RU | 16 | 4 A (+ an unread mark) | JE (¾) |
| DA-TU | 15 | 4 E (¼) | JE (¾) |
| **KU-RO** | **93 J** | **25 H** (+ the same unread mark) | **KI-RO 6** |

- **OLIV balances exactly:** 31 + 31½ + 16 + 15 = 93½.
- ***308 balances if A and H are near each other** (25 + A against 25 H). The transcription gives both as about ⅙, so it's consistent, with A ≈ H as one more small piece of evidence for that pairing.
- **KI-RO does not:** the four people's KI-RO add to 1 + X + X + ¾ + ¾ = 2½ + 2X. To reach 6, X would have to be 1¾. X (A711) is a fraction sign in every reading I know of, so the most the four can add up to is 4½. **No fraction value of X closes the total.**

**So either** the KI-RO 6 at the foot isn't the sum of the four KI-RO entries (it counts something else, or in another unit), **or** it's one more total that doesn't balance. Our KU-RO count found about one in three or four of those on Hagia Triada tablets. This tablet's other two columns balance, so an error would be in the KI-RO line alone.

**Wrong if:** the drawing shows a fifth KI-RO entry the transcription dropped, or X is shown to be a whole-number sign.

**For the direction question:** this weakens "KI-RO 6 is the sum of what each person still owes" more than it decides who owes whom. Erik's reading from 12-09, that the named are owed, is untouched.
