# nt-splinter (`nt-splinter.bid`): notes

Splinters over 1NT: 1NT–3♦ with `notrump.three_d_response = splinter`
(BBA "1N-3D splinter"), 1NT–3♥/3♠ with `notrump.three_major_splinter`
("1N-3M splinter"); both on for 21GF-GIB. Cases: `nt-splinter.test`.

## What is played (2026-10-05)

The splinter suit is a singleton or void, the other three suits are
four or more each with no five-card major (4-4-4-1, 4-4-5-0, ...), and
game values. It outranks Stayman. Opener bids four of a major he holds
four of (spades first over 3♦), else 3NT. Nothing is written for slam:
responder passes the game (slam/ may add a try later).

**Not with a singleton A, K or Q.** The PBS NT_Splinter text says GIB
splinters with one; BBA does not (it bids 2♣ Stayman: 20 boards in 100),
and the standard advice is the same (an honour singleton is a stopper
for notrump, not shortness to show). We follow BBA.

## Scenario check (2026-10-05)

`compare NT_Splinter --limit 100`, responder's call over 1NT and
opener's answer: **24 → 162 of 166**.

## Call-grid holes (2026-12-02)

With `vs_2c`, the splinters stand over their 2C overcall. GIB's tree at 1N-2C: 3D/3H/3S splinters, 4-4-4-1 shape, 12+; Brill: SplinterOver1N. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## Sources

- PBS `btn/NT_Splinter.btn` chat text (shape and strength: a stiff or
  void, four in each other suit, 12+ total points).
- BBA's own auctions in `bba/NT_Splinter.pbn` (black box): the
  singleton honour exception and opener's answers.
- Standard practice for the stiff-honour exception, not yet cited.
