# Range Stayman: notes

The module was missing until now: the pack had the convention's
definition (`convention.toml`) and its card field
(`bidding_conventions/range_stayman`), but no rules. A card that switched
it on bid as if it were off. Written 2026-12-10 for ruling d (Rick
2026-12-10), as part of the 1NT invite × accept family.

## What is written

- 1NT–2♠ asks opener's range, from responder with the balanced
  invitation that would otherwise bid 2NT: invitational strength at the
  card's invitation floor (`notrump.one_nt.invite_floor`, one-nt.bid
  `nt_invites`). There is no four-card major unless the hand is 4-3-3-3,
  which Stayman does not take, and no five-card minor beyond the band.
- Opener answers 3♣ with a maximum and 2NT with a minimum, using the
  same judgment as the 2NT invitation's answer (`nt_accepts`: 17, or a
  good 16 by hand quality; `notrump.one_nt.invite_answer`).
- Responder passes 2NT and bids 3NT over 3♣.
- A double of 2♠ leaves the answers on. Over their overcall of 1NT the
  ask is off: uncontested only.

## Where it plays

2♠ must be free. That means no minor-suit transfers over 1NT, or the
2NT/3♣ transfers (`minor_suit_transfers:style = two_nt_three_c`), and
no Minor Suit Stayman over 1NT. On the other transfer styles, which use
2♠ for clubs, the module stays silent:

- 21GF-DEFAULT plays `two_s_three_c`, so turning Range Stayman on there
  changes nothing.
- Range Stayman pairs with `two_nt_three_c`, as on 21GF-MSTandMSS once
  Minor Suit Stayman is off.

Not written yet: Todd's own form, where 2♠ is both the club transfer of
four-way transfers and the size ask. A weak hand with clubs bids 3♣ over
2NT and passes 3♣; an invitational one bids 3♣ over 2NT and 3NT over
3♣; a game force with clubs bids a new suit as a worry ask. Todd also
uses the slam continuations 2NT–3NT, 3♣–6NT, 2NT–6NT and 3♣–7NT in
place of 4NT and 5NT. Writing that form means changing four_way's 2♠
answers in minor-transfers.bid.

A gap the measurement shows: on two_nt_three_c without Range Stayman,
the balanced invitation has no call at all. The natural 2NT is off
because 2NT is a transfer, and the hand passes ("No rule applies"). A
self A/B of Range Stayman on that card therefore measures the ask
against a hole, not against an invitation.

## Self A/B

To come: with the invite × accept pair the grid picks for each scoring
(one-nt.notes.md, "Hand quality"), on 21GF-DEFAULT with
`minor_suit_transfers:style=two_nt_three_c`, the ask on against off
(`compare --ns-set`).

## Sources

- Robert S. Todd, "NT Auctions: 2S Size Ask Response", Adventures in
  Bridge, https://www.advinbridge.com/this-week-in-bridge/522. This is
  the 2♠ size ask: 2NT for a minimum, 3♣ for a maximum, pass or 3NT. Our
  form leaves out the club-transfer half and the slam continuations
  (above).
- Robert S. Todd, "NT and Balancing Auctions: Range Stayman", Adventures
  in Bridge, https://www.advinbridge.com/this-week-in-bridge/560. This
  is a different convention under the name: Stayman (2♣) answered at
  the two level by a minimum and at the three level by a maximum, used
  after a balancing 1NT. It is not written.
- Rick 2026-12-10, ruling d: responder's ask and opener's answer use the
  same judgment as the 2NT invitation and its answer (one-nt.notes.md,
  "Hand quality").
