# SCULPT v3.13.0: no-bench chest and shoulder moves, Dumbbell Upper day, weekly muscle floors

## Intent
User (2026-12-03): the chest bench and dumbbell area are always busy, so he cannot sit or lie on a bench. He is short on chest and shoulder work. He wants standing (or no-bench) moves with only dumbbells, a mat and a spot in front of the mirror. He also wants to see each week how many sets each muscle got, so he knows what is too low. Glutes are fine as they are.

Two PTs worked separately (A: muscle growth, B: safety for hyperthyroid). Where they differed, the safer option won.

## New moves (10)
All `nb: 1` (no bench, no machine), except `pushup` (pl Mat, also no bench).

| hk | name | p / s | light | sets x reps (top) | w / step / max | other |
|---|---|---|---|---|---|---|
| floorpress | DB Floor Press | Chest / Shoulders | | 3 x 10 (12) | 8 / 2 / 14 | pair, rest 120 |
| floorfly | DB Floor Fly | Chest | yes | 3 x 12 (15) | 4 / 1 / 8 | pair |
| svend | Standing DB Squeeze Raise | Chest / Shoulders | yes | 3 x 12 (15) | 4 / 1 / 8 | 1 dumbbell |
| lhfly | Standing Low-to-High DB Fly | Chest / Shoulders | yes | 3 x 12 (15) | 3 / 1 / 6 | pair |
| pushup | Push-Up | Chest / Shoulders | | 3 x 8 (12) | body | |
| wallpress | Wall-Seated DB Press | Shoulders | | 3 x 10 (12) | 6 / 1 / 12 | pair, rest 120 |
| hkpress | Half-Kneeling 1-Arm DB Press | Shoulders / Core | | 3 x 10 (12) | 5 / 1 / 10 | side, rest 120 |
| leanlat | Leaning 1-Arm Lateral Raise | Shoulders | yes | 3 x 12 (15) | 3 / 1 / 7 | side |
| slrear | Side-Lying Rear-Delt Raise | Shoulders / Back | yes | 3 x 12 (15) | 2 / 1 / 5 | side |
| ssrow | Split-Stance 1-Arm DB Row | Back | | 3 x 10 (12) | 10 / 2 / 18 | side |

Existing moves marked `nb: 1`: latraise, suitcase, rdl, kstrdl, dber.

**Calls:**
- Overhead: standing 2-dumbbell press stays off (hard brace, back arch, breath holding). Allowed: wall-seated (wall = back pad) and half-kneeling one arm, max 10 kg.
- Rear delts: B's side-lying raise, not A's bent-over one-arm fly (long hinge loads the low back).
- Floor moves: max 14 kg a hand (getting up with heavy dumbbells).
- Rejected: pike push-up, upright row, renegade row, unsupported bent-over 2-DB row or fly.

## Swaps (best first)
| Card | alts |
|---|---|
| tue_cpress | chestpress, floorpress, squeeze, pushup, kneepush |
| tue_pec | incfly, squeeze, cablefly_lh_l, floorfly, svend |
| tue_spress | wallpress, dbspress, arnold, hkpress |
| tue_latm | latraise, leanlat, lyinglat, cablelat |
| tue_face, fri_face, sat_fp | slrear, reardelt, incy, dber, proney |
| fri_row | ssrow, csrow, dbrow |
| fri_fly | floorfly, lhfly, aroundw, cablefly_lh_l |
| fri_lat | leanlat, lyinglat, cablelat, latmach |

## Dumbbell Upper day (`dbu`, tab DB UP, ~55 min)
`nobench: 1`: build check drops any alt that needs a bench; the Add sheet lists no-bench moves only.
Order (PT B): mat by the wall for cards 1-4, stand up once for 5-6. Push 8 sets : pull 6.
1. floorpress, Chest press, 3 sets, hp; alts pushup, kneepush
2. wallpress, Shoulder press, 3; alts hkpress
3. floorfly, Chest fly, 2; alts svend, lhfly
4. slrear, Rear delts, 3; alts dber, proney
5. ssrow, Row, 3; alts proney
6. latraise, Side delts, 3, hp; alts leanlat

Added to ORDER (after Pull), ABBR DU, LIFTNAME DB Upper, EMPH, LIFTS, FRIPICK, FRIOPT. Plan warning: DB Upper next to Push, Pull or DB Upper = "Same muscles 2 days running." Month grid has 10 columns.

## Weekly floors and caps
Weighted sets (primary 1, secondary 0.5). Week target = max(planned, floor).
- Floors: Glutes 12, Chest 8, Back 8, Shoulders 8, Core 4.
- Caps: Chest 16, Shoulders 16 (Glutes keep GL.max 28 in the quest).
- Stats > Week: "Muscle sets" moved to just under the week verdict. Row flag: `Low` when done + planned < floor; `High` when done > cap.
- Add sheet: a muscle at its cap is not recommended. Dumbbell rows that need no bench say "No bench".

## Rules sheet (Lifting)
- Dumbbells overhead: back on pad or wall.
- Or half-kneeling: one arm, light.
- Floor dumbbells: max 14 kg. Put down to stand.

## Push / pull
PUSHX + wallpress, hkpress. PULLX + slrear.

## Version
APP_VER 3.13.0, sw.js VERSION sculpt-v3.13.0. No data migration (new ids only).
