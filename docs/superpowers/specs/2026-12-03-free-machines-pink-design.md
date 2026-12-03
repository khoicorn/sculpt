# SCULPT v3.12.0: 3 free machines + Hot Pink + Lilac colours

## Intent
User (2026-12-03): 3 machines at his gym are often free: a plate-loaded hack squat, a Precor Glute Extension and a Precor Prone Leg Curl. Add them to the workout options. Also: a colour set that looks a little feminine but still sporty. He picked "A. Hot Pink + Lilac" from a 3-option preview.

## Machines (2 PTs worked alone and agreed; differences settled toward the safer option, marked **[call]**)
All 3 are alts. No new cards, so session time does not change. Swaps are saved by hk, so old swaps stay valid.

| Card | New alts list (best first) |
|---|---|
| mon_legpress | hacksq, gobletsq, anglepress |
| thu_alp | hacksq, legpress, gobletsq |
| mon_kickm | gluteext, kick, slthrust |
| thu_rdl | kstrdl, pullthrough, legcurl |

| hk | name | vn | TAGS | target | sets × reps (top) | w / step / max | rest | side | kcal |
|---|---|---|---|---|---|---|---|---|---|
| hacksq | Hack Squat · Half Range | Máy hack squat · kg = plates | Glutes / Legs / Machine | glute_max | 3 × 12 | 10 / 5 / 30 | 120 | no | BIG |
| gluteext | Glute Extension Machine | Máy đá mông Precor · Glute Extension | Glutes / – / Machine | glute_max | 3 × 12 (15) | 10 / 2.5 / – | 90 | yes | LIFT |
| legcurl | Lying Leg Curl | Máy móc đùi sau · Prone Leg Curl | Glutes / – / Machine | hams | 3 × 12 (15) | 10 / 2.5 / – | 90 | no | LIFT |

- **[call]** hacksq cap 30 kg, below the angled press (40): his body weight rides the sled and the empty sled weight is unknown. Half range, like the leg presses.
- **[call]** gluteext gets its own hk: a different lever and stack, so kg must not mix with `glutemach`.
- **[call]** legcurl is `p: Glutes` (PT B) like `rdl` (target hams), not `p: Legs` (PT A). It counts toward glute sets (more cautious for recovery) and shows in Add > Glutes > Machine.
- **[call]** Not added: reverse hack squat (facing in). Chest on the pad makes full exhales harder and the low back can round.
- **[call]** Step 2.5 on the Precor stacks, like the other machines in the app.
- Cues: see the defs in `index.html` (3 setup + 3 avoid each, 3-8 words).
- Figures: `hacksq` (back on a 65° sled rail, feet fixed on a low plate), `gluteext` (glutemach variant, flatter torso, hands on front handles), `legcurl` (face down, knees past the pad, roller at the heels).

## Colours
| Token | Old | New | Use |
|---|---|---|---|
| --acc (was --lime) | #CCFF00 | #FF4FA3 hot pink | buttons, active tab, done sets, progress |
| --acc2 (new) | – | #C3A6FF lilac | kicker labels, badges, XP bar gradient end |
| --warn (was --red) | #FF0050 | #FFB23E amber | avoid tips, cautions, Hard |
| --ink (new) | #09090B | #14070E | text on pink fills |
| neutrals | zinc greys | plum-tinted greys | bg #0D0A0E, panel #18131A, lines #2C2330 / #433848 / #5A4C60 |

- Red warnings became amber so they do not clash with pink.
- Figure greys, glass panels and JS border flashes now use the tokens (`CSSV()` reads them).
- Icons: lime S recoloured to pink S on plum black. Manifest and theme-color: #0D0A0E.

## Version
`APP_VER` 3.12.0, `sw.js` `VERSION` `sculpt-v3.12.0`.
