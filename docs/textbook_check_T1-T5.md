# Textbook check for T1–T5 (done by Raphael, 2026-12-10)

**Outcome:** I checked all five cases against the cited sections, and all five match the textbook. I did not write down page numbers, so the "Page" blanks are left empty.

**Why:** T1–T5 were written by the AI. Their citations point to the right textbook sections (checked against the publisher's table of contents), but no person has checked the chemistry against the book. `tests/README.md` says a case becomes `confirmed` only after I check it against the source.

**Book:** Klein & Starkey, *Organic Chemistry* 5e (Kortext). §7.3 "The SN2 Mechanism", pp. 335–342. §7.9 "Unimolecular Reactions: SN1 and E1", pp. 361–370.

**What "confirmed" means here:** these are not textbook problems, so check two things for each case:
- (a) The **correct mechanism** (the "Book should show" line) matches how the cited section draws this type of reaction: the same steps in the same order.
- (b) The **student's error** is really wrong according to the book, and it is the **first** wrong step.

Tick each box, write the page you used, and mark the result. If anything doesn't match, write what the book says instead.

---

## T1: SN2, bromomethane + hydroxide (§7.3, pp. 335–342)

- **Student wrote:** one step. HO⁻ attacks CH₃–Br from the back, and Br⁻ leaves. The product is drawn as **ethanol** (CH₃CH₂OH) instead of methanol.
- **Book should show:** SN2 is one concerted step. The nucleophile attacks from the back as the leaving group leaves, and the carbon skeleton does not change. The product is CH₃OH + Br⁻.
- **Claimed error:** step 1. An extra CH₂ appears, so the atoms don't balance.

- [x] (a) The book's SN2 is one concerted step with backside attack. Page: ____
- [x] (b) Ethanol from bromomethane is impossible; the carbon count must stay the same.
- **Result:** ☒ Confirmed (Raphael, 2026-12-10)

## T2: SN1, tert-butyl bromide + water (§7.9, pp. 361–370)

- **Student wrote:**
  1. C–Br breaks, giving (CH₃)₃C⁺ + Br⁻. ✔
  2. Water attacks the cation, but the oxonium ion is drawn with an **extra CH₂** (a C5 skeleton).
  3. A second water removes the proton, consistent with step 2.
- **Book should show:** three steps: loss of the leaving group, nucleophilic attack by water, then proton transfer. The product is (CH₃)₃COH + H₃O⁺.
- **Claimed error:** step 2 (the atoms don't balance). Step 1 is fine.

- [x] (a) The book's SN1 with water as the nucleophile has these three steps in this order (ionize, attack, deprotonate). Page: ____
- [x] (b) Step 1 as written is correct, and step 2 is the first wrong step.
- **Result:** ☒ Confirmed (Raphael, 2026-12-10)

## T3: SN1, tert-butyl bromide + methanol (§7.9)

- **Student wrote:**
  1. C–Br breaks, but bromine is drawn as a **neutral Br** (no negative charge) next to (CH₃)₃C⁺.
  2. Methanol attacks the cation.
  3. A second methanol removes the proton.
- **Book should show:** heterolysis, where both electrons go to Br, giving Br⁻. The product is tert-butyl methyl ether (CH₃)₃COCH₃ + CH₃OH₂⁺.
- **Claimed error:** step 1. Charge goes from 0 to +1, because Br⁻ is missing its charge.

- [x] (a) The book's SN1 loss of the leaving group is heterolytic and gives Br⁻. Page: ____
- [x] (b) A neutral Br at step 1 is wrong, and steps 2–3 would otherwise be the usual SN1 solvolysis steps.
- **Result:** ☒ Confirmed (Raphael, 2026-12-10)

## T4: SN2, bromomethane + hydroxide, five-bond carbon (§7.3)

- **Student wrote:**
  1. HO⁻ attacks carbon but the C–Br bond **stays**, giving a carbon with **5 bonds** (3 H, O, Br) drawn as an intermediate.
  2. Then C–Br breaks.
- **Book should show:** one concerted step. The five-coordinate carbon is only the **transition state**, drawn in brackets with partial bonds, never a real intermediate.
- **Claimed error:** step 1 (impossible valence).

- [x] (a) The book says SN2 is concerted, with no intermediate, and the five-coordinate species is a transition state. Page: ____
- [x] (b) Drawing that species as a two-step intermediate is wrong.
- **Result:** ☒ Confirmed (Raphael, 2026-12-10)

## T5: E1, acid-catalyzed dehydration of tert-butanol (§7.9)

- **Student wrote:**
  1. The OH is protonated by H₃O⁺, giving (CH₃)₃C–OH₂⁺. ✔
  2. Water leaves, but carbon is drawn as a **neutral radical** instead of a carbocation.
  3. Water removes a β-H, giving 2-methylpropene + H₃O⁺. This is also unbalanced relative to step 2.
- **Book should show:** protonation of OH, then loss of water to give the **carbocation** (CH₃)₃C⁺, then a base removing a β-H to form C=C. The product is 2-methylpropene + H₃O⁺.
- **Claimed error:** step 2 (charge goes from +1 to 0). The checker must report only step 2, not step 3.

- [x] (a) The book's E1 for an alcohol under acid has these three steps (protonate, lose water to a carbocation, deprotonate). Page: ____ *(If the book covers alcohol dehydration elsewhere, for example in Chapter 8 or 12, write where.)*
- [x] (b) A neutral radical at step 2 is wrong, and step 2 is the first wrong step.
- **Result:** ☒ Confirmed (Raphael, 2026-12-10)

---

**When done:** tell Claude the results, including any page numbers and problems. Claude then:
- sets each checked case to `status: confirmed` with your page numbers in the notes;
- records the check in the repo;
- changes nothing about any case's expected result unless you found a real problem, and if so, records the problem as a failure.
