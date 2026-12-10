# Named doubling constants (P5) and the primitives expected to replace them

Rick, 2026-12-05: constants are "named, not removed"; 2026-12-10: each P5
site becomes a named module constant (`define`), commented with the
primitive expected to replace it. This list collects them. The 79 sites
of the P5 survey (hard-coded HCP, total-point and quick-trick values in
doubles and in the opponents' strength contexts) now read these names;
no call changed (bid test, compare --limit 50 of every scenario, the
100,000 random deals).

Primitives: **DD doubling study** (a threshold set by a double-dummy
feature study, P(set) by feature with halves: Rick 2026-12-05);
**quick tricks/defence**; **balance of power** (`power is ours|theirs|even`);
**hand quality**; **stays a constant**.

| constant | value | defined in | sites | expected primitive |
|---|---|---|---|---|
| `after_redouble_double_min` | 9 | nt-interference.bid | nt-interference.bid:80 | DD doubling study |
| `big_hand_min` | 17 | penalty-doubles.bid | vs-preempts.bid:309, penalty-doubles.bid:66 | DD doubling study |
| `double_over_2c_min` | 7 | strong-openings.bid | strong-openings.bid:180 | DD doubling study |
| `dsi_hcp_min` | 13 | after-interference.bid | after-interference.bid:553 | DD doubling study |
| `dsi_points_min` | 14 | after-interference.bid | after-interference.bid:553 | DD doubling study |
| `expert_double_hcp` | 10 | penalty-doubles.bid | penalty-doubles.bid:193, penalty-doubles.bid:204 | DD doubling study |
| `nt_doubler_partner_min` | 8 | penalty-doubles.bid | penalty-doubles.bid:457 | DD doubling study |
| `sac_values_min` | 18 | penalty-doubles.bid | penalty-doubles.bid:405 | DD doubling study |
| `their_1nt_overcall_double_points` | 10 | their-1nt-overcall.bid | their-1nt-overcall.bid:39 | DD doubling study |
| `their_2nt_double_points` | 14 | penalty-doubles.bid | penalty-doubles.bid:532 | DD doubling study |
| `values_double_min` | 15 | penalty-doubles.bid | two-suited-overcalls.bid:1010, penalty-doubles.bid:502 | DD doubling study |
| `long_trumps_double_min` | 9 | penalty-doubles.bid | penalty-doubles.bid:502 | DD doubling study, with hand quality (trump quality) |
| `stack_hcp_min` | 8 | penalty-doubles.bid | penalty-doubles.bid:299 | DD doubling study, with hand quality (trump quality) |
| `balance_known` | 21 | penalty-doubles.bid | penalty-doubles.bid:79, penalty-doubles.bid:148, penalty-doubles.bid:193, penalty-doubles.bid:273 | balance of power (`power is ours`, valuation.power_majority 21) |
| `not_strong_max` | 14 | rebids.bid | rebids.bid:1519 | balance of power (`power is theirs` not shown) |
| `sac_balance_known` | 16 | penalty-doubles.bid | penalty-doubles.bid:395 | balance of power (the cut came from a DD feature study) |
| `pen_known` | 20 | penalty-doubles.bid | penalty-doubles.bid:79, penalty-doubles.bid:158, penalty-doubles.bid:196, penalty-doubles.bid:397 | balance of power (the cut from the DD doubling study) |
| `pen_known_alone` | 22 | penalty-doubles.bid | penalty-doubles.bid:79, penalty-doubles.bid:120, penalty-doubles.bid:543 | balance of power (the cut from the DD doubling study) |
| `pen_known_good_trumps` | 17 | penalty-doubles.bid | penalty-doubles.bid:79 | balance of power (the cut from the DD doubling study) |
| `pen_known_one_level` | 19 | penalty-doubles.bid | penalty-doubles.bid:543 | balance of power (the cut from the DD doubling study) |
| `little_defence_qt` | 2 | penalty-doubles.bid | penalty-doubles.bid:364, texas-transfers.bid:215 | quick tricks/defence |
| `qt_for_double` | 2 | penalty-doubles.bid | penalty-doubles.bid:193, penalty-doubles.bid:196, penalty-doubles.bid:204, penalty-doubles.bid:273, penalty-doubles.bid:405, texas-transfers.bid:209 | quick tricks/defence |
| `sac_qt_min` | 1 | penalty-doubles.bid | penalty-doubles.bid:386 | quick tricks/defence |
| `sound_defence_qt` | 3 | penalty-doubles.bid | after-interference.bid:564, penalty-doubles.bid:402 | quick tricks/defence |
| `gambling_slam_qt` | 4 | gambling-3nt.bid | gambling-3nt.bid:44 | quick tricks/defence (here slam controls) |
| `namyats_slam_qt` | 3 | namyats.bid | namyats.bid:51, namyats.bid:58 | quick tricks/defence (here slam controls) |
| `opening_values` | 12 | penalty-doubles.bid | penalty-doubles.bid:120, penalty-doubles.bid:158, penalty-doubles.bid:397, penalty-doubles.bid:502, weak-two-responses.bid:317 | stays a constant (opening strength) |
| `mj_business_min` | 15 | modified-jacoby-2nt.bid | modified-jacoby-2nt.bid:115 | stays a constant (the agreement) |
| `nt_double_min` | 15 | penalty-doubles.bid | cappelletti.bid:46, penalty-doubles.bid:457, penalty-doubles.bid:488 | stays a constant (the agreement: a penalty double of their 1NT is 15+) |
| `their_preempt_max` | 12 | vs-preempts.bid | vs-preempts.bid:102, vs-preempts.bid:166, vs-preempts.bid:215, vs-preempts.bid:266, vs-preempts.bid:298, vs-preempts.bid:307, vs-preempts.bid:315, vs-preempts.bid:342, vs-preempts.bid:353, vs-preempts.bid:379, two-suited-overcalls.bid:1142, two-suited-overcalls.bid:1158, two-suited-overcalls.bid:1174, two-suited-overcalls.bid:1244, two-suited-overcalls.bid:1260, two-suited-overcalls.bid:1276, two-suited-overcalls.bid:1297, two-suited-overcalls.bid:1334 | stays a constant (what a preempt shows; the reading of their call) |
| `their_strong_2c_min` | 17 | vs-preempts.bid | vs-preempts.bid:79 | stays a constant (what their strong 2C shows) |
| `w2_game_known` | 21 | weak-two-responses.bid | weak-two-responses.bid:501, weak-two-responses.bid:504 | stays a constant for now (a game cut: the strength band once the weak two's floor is settled) |

75 (constant, line) pairs: the 79 survey sites, less four repeats of one constant on one line (`vs_overcall_of_preempt` tests `values_double_min` twice and `opening_values` three times; the rebids context tests `not_strong_max` twice).
