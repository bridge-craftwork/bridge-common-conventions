# pick-a-slam (`pick-a-slam.bid`): notes

Pick-a-slam 5NT (2026-10-05), gated on `slam.pick_a_slam_5nt.play`.

## What the rules do

- **The ask:** a jump to 5NT (partner's and RHO's last bids below 4NT),
  no ask pending (a stopper ask aside), 33 total points and 30 HCP on
  partner's floor, and two eight-card fits known: a real choice of
  strains. (Without the HCP floor a 10-count with an eight-card suit
  asked opposite a strong raise: Michaels_and_Unusual 21.)
- **The answer:** six of the suit with the most cards between us (spades
  first on a tie), or 6NT with no known eight-card fit. The asker
  passes.

## Gaps and open questions

- Our system rarely shows two fits before the five level (1♠-2♣-3♣-3♠ is
  a stopper ask here, not Todd's preference), so the ask is rare.
- Not built: 5NT pick-a-slam after their preempt (1♥-(4♠)-5NT) or over a
  1NT opening (where 5NT is the invitation to seven).
- The answerer sees the asker's fits only as far as the knowledge
  derives them: the asker's `shows` is a disjunction of fit pairs, and
  since 2026-10-15 (suit lengths shaved through the deck, engine
  `knowledge::shave`) a pair the auction rules out no longer hides the
  rest. After 1♠-2♦-3♦-5NT hearts and clubs cannot fit, so the asker
  holds three spades: opener with six spades and four diamonds now
  knows nine spades and eight diamonds and bids 6♠ (the `.test` case
  expected 6♦, "nine or more diamonds", which nothing in the auction
  showed: the rule's "most cards between us" picks spades).

## GIB gap scan, 2026-12-14

Rick, 2026-12-14 (low priority): 5NT after 1NT-3NT is quantitative on the GIB card (GIB: 1N-P-3N-P 5N "Quantitative invite to 7NT"), not written; the scan reads our 5NT there as the pick-a-slam. Left on the gap list.

## 6M instead of 6NT since v0.26.0 (release check, 2026-12-15)

On 21GF-GIB and the Brill cards the answer to `1NT 2C 2M 5NT` became
six of the major where v0.25.0 bid 6NT (Ned_3-Level_Resp_to_1N 11: 6S,
Optimistic_Minimum 18: 6H). Not a rule change: with the rules of 43 the
current engine answers 6M too. Engine #176 (or-branch narrowing) lets
the answerer resolve the asker's `pas_two_fits` disjunction, so the
answerer now sees the eight-card fit the asker promised and picks it as
the answer rule says ("six of the suit with the most cards between us,
or 6NT with no known eight-card fit"). Before, the fits went unseen and
the 6NT fallback fired. At double dummy both boards take the same tricks
in the major and in notrump (13 and 12), so 6M costs 10 points at
matchpoints and nothing at IMPs. Kept as written; question for Rick: at
matchpoints should a balanced answerer with only a 4-4 fit prefer 6NT?

**Ruling (Rick, 2026-12-15): keep 6M.** With a 4-4 major fit the answer is six of
the major, not 6NT, at matchpoints as at IMPs, even though the two make alike
at double dummy and notrump can score a little better at matchpoints. No rule
change was needed: the suit answers (priority 5) already outrank 6NT
(priority 4) once the answerer sees the fit. Locked by three `.test` cases on
21GF-GIB (`scoring MP`: Ned_3-Level_Resp_to_1N 11 gives 6S and
Optimistic_Minimum 18 gives 6H; the heart board again at IMPs). The
jacoby-transfers 4NT answers keep their own matchpoint preference for 6NT
(`jacoby-transfers.test`); this ruling is about the 5NT choice of slams only.

## Sources

- **The convention:** Robert S. Todd, "Slam Bidding: 5NT Choice of
  Slams", Adventures in Bridge #535 (a jump to 5NT, not a keycard
  follow-up, asks partner to choose; six of his preferred suit or 6NT).
  Convention-card `bidding_conventions/pick_a_slam_5nt.toml` (Kantar, *25
  More Bridge Conventions You Should Know*, ch. 23).
- **Where we differ:** we require two eight-card fits before asking.
- **Matchpoint choice of 6M over 6NT:** Rick's ruling, 2026-12-15 (above).
