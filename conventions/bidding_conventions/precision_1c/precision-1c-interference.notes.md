# precision-1c-interference and precision-1c-interference-opener: notes

The general notes are in `precision-1c.notes.md` (P3, competition). This file
holds the sequences added on 2027-01-01.

## Opener's rebid after responder's game force over a two- or three-level overcall (2027-01-01)

`1C (3D) 4C (P)` with opener holding four spades, four hearts, KQ2 in their suit and two clubs gave "Pass: no rule applies" (Standard-Modern-Precision): responder's positive game force was passed below game. Added in `precision-1c-interference-opener.bid`, for responder's new suit over a two- or three-level overcall (`we.forcing = game`), for responder's 2NT over a two-level overcall, and for responder's X over a three-level overcall (game values, no primary suit; the two-level X is the semipositive double and was already covered):

- raise responder's suit with three or more cards (slam interest, forcing; sets the trump suit, so the existing keycard rules take over: the asker is whoever has the slam values; `bid rules` shows 4NT / Kickback after `1C (3D) 3H (P) 4H (P)`);
- a natural new suit, four or more in a major (hearts before spades when equal, the cheaper), five or more in a minor, never their suit;
- 3NT with their suit stopped, and no fit with responder;
- the cue bid of their suit with no stopper, no fit and no suit to bid (artificial, forcing);
- after the X: a penalty pass with a stack, the same natural suits and 3NT.

**Decision (Rick's "decide, record, list the questions"):** opener's natural major needs four cards, not five, since responder showed his suit and the fit hunt is the point; a minor needs five. The raise is not capped "below game" where responder's suit is already at the four level (`1C (3D) 4C`): the raise is then 5C, the game. Opener as captain: `we.captain` is not set by these calls; the keycard ask after an agreed suit comes from the general slam rules. **Question for Rick:** should opener with 19+ HCP and a fit raise to a cue bid / control bid below game instead of the direct raise (the engine has no opener-side cue-bid ladder after interference)?

## Their call is artificial (Suction and the like) (2027-01-01)

`art_x` (in `precision-1c-interference.bid`): their overcall is flagged artificial, or announced with a shape that cannot be natural in the suit it names (at most four cards at the two level, five at the three). Then the named suit is not theirs. Responder's 2NT and 3NT need a stopper in every suit the call shows (`stopped_shown`: a suit with a known minimum of four); X is as over a natural call; a suit they show is a cue bid (game forcing, alert, artificial); other suits are natural. Opener's 3NT likewise. The natural branches are unchanged except that they now carry `!art_x`.

With `--meanings '["", "Suction: diamonds or both majors"]'` 1C (3C) reads as both majors (engine limit, below) and 3NT needs both majors stopped; the natural "a stopper in clubs" reading is gone.

**Known limit:** the engine reads "diamonds or both majors" as `S>=4, H>=4` and loses the diamonds. The diamond side is not asked for in 3NT and 3D over 3C is read as natural, although in Suction it is the other half of their call. A card-based Suction (`defence_to_strong_openings.strong_1c=competitive_bidding/suction`, used in the test file) gives the hull of the alternatives, no suit with a known minimum, so no notrump is offered and responder doubles with values: the safer call. Fixing the either/or is engine design work.

## Sources

- Neill, Standard Modern Precision 2nd ed., Part 1, "Handling interference over 1C" (pp. 46-54, the three-level positive responses p. 49) and Part 2, "Continuations after a semipositive (6-7) double" (pp. 137-139), "Handling 2-suited or random interference over our 1C opening" (pp. 147-149). Cited by chapter and page only. The book does not give opener's rebid after responder's game force over a three-level overcall; the calls above are our reading, standard practice, not yet cited.
- Rick 2027-01-01: the gap (Constructed Competition board 95 and its Precision twin), the artificial-overcall rule (the first notrump bidder promises a stopper in THEIR bid suits only, 2026-10-16 and 2026-12-20).
- Tests: `precision-1c-interference.test`, section "Opener after responder's game force".
