# Precision 1♣: notes

Plan: `rusty-bidding-bot/docs/precision-plan.md` (Standard Modern Precision,
SMP, is the default system; other Precision styles are card options).
Branch `precision` of this pack; every merge into it passes the tripwire
(`scripts/precision_tripwire.py`): the 2/1 cards bid identically to
`bottom-review`.

## Source register

Systems are not copyrightable; text and example hands are. Everything here is
written in our own words with our own hands, and cites chapter and page.
**No PDF text, extract or example deal from any source below is committed.**

| Source | Covers | Licence | Use |
|---|---|---|---|
| Daniel Neill, *Standard Modern Precision*, 2nd ed., Master Point Press (2017) | The default system: openings, 1♣ responses and continuations, competition, Kickback, Serious 3NT, Part 3 options | All rights reserved | The spec. Cite "Neill, ch. N, p. P". Rules below the openings come from the book; where a rule came from another source first, a later pass re-checks it against the book |
| Master Point Press free sample of the same book | Contents, opening table (pp. 12-15) | Same | Cite "SMP sample" |
| Chris Lambie-Hanson and Marla Slusky, *Precision Notes* (2014) | Transfer positives, NT ladder, TAB, TAB4, SAB, SCAB, CAB, interference over 1♣ | No licence stated: all rights reserved | Reference for the `transfer` responses and the asking bids; cite section numbers |
| Paul F. Dubois, *Imprecise Precision*, release 10.3 (2022) | Strength-first responses, 2♠ three-suited, heart relay, Beta control steps, TAB, CAB | No licence stated: all rights reserved | Second source; the `pass_double` interference scheme, Beta; cite section numbers |
| Andrew Rowberg, "Precision 1C Auctions and System" (Bridge-Lessons-by-Andrew-Rowberg) | Transfer positives, 1♠ balanced, 4441 by the singleton, waiting relays and their answers | Public domain (Unlicense). Credit Andrew Rowberg | May be adapted; our `.test` hands are still our own, so the tests check our reading |
| Karen McCallum and Kit Woolsey, *KK Relay* (Bridge Winners Press, 2021) | Shape relays over 1♣ positives, Control Ask, denial cue bids; ch. 20: Two-to-Go and Grammy | All rights reserved | Scope only; rules in our words, citing chapter |
| BBA `Precision.bbsa`, `Precision-14-16.bbsa` and the PBS corpus | The yardstick (1NT 13-15 and 14-16) | Black box only | `compare` against BBA's auctions; never model BBA's code (clean room) |
| Bridge Bum pages (Precision 2♦, impossible negative, Mathe, CRASH) | Short descriptions | Copyrighted web text | Cite, never copy |

## Card fields (P0)

All off or at the SMP default; nothing bids differently on a 2/1 card.

- `precision_1c` (the module switch): `responses` (`strength` default, `natural`,
  `transfer`), `min_hcp` (16), `min_hcp_balanced` (17), `impossible_negative`,
  `three_suited` (`two_s` | `by_shortness`), `passed_hand`, `rebid_ladder`
  (`smp` | `heart_relay` | `gf_relay`), `kokish`, `vs_interference`
  (`smp` | `pass_double` | `transfer`), and the asking bids `tab`, `tab4`,
  `sab`, `scab`, `cab`, `beta` (each its own switch, all off).
- `precision_2d:shapes` (`4414_4405` | `with_4315`).
- Own definitions, off: `rowberg_relay`, `kk_relay` (with `control_ask` and
  `denial_cuebids`), `grammy`, `two_to_go`.
- The `.bbsa` map (convention-card): a Precision card (`System type` 3) turns
  `precision_1c` on with the defaults. BBA has no key for any other field here.

## Open questions

Rick's plan questions 5-13 (docs/precision-plan.md, section 9) are open; the
fields exist so they can be answered by a card setting.

## Sources

Cited above: Neill (SMP), Lambie-Hanson and Slusky, Dubois, Rowberg
(public domain), McCallum and Woolsey, BBA corpus (black box), Bridge Bum.
