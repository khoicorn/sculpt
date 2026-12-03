# QA Report: SCULPT v3.12.0

**Date:** 2026-12-03
**Verdict:** PASS (light QA: new probe p15 + screenshots checked by eye)

## Change
- **3 free machines as swaps:** Hack Squat (both leg press cards), Precor Glute Extension (Glute Kickback card), Lying Leg Curl (Romanian deadlift card). No new cards; session time is the same.
- **Colours:** Hot Pink + Lilac on plum black. Warnings are amber. Icons are pink.
- Spec: `docs/superpowers/specs/2026-12-03-free-machines-pink-design.md`.

## Probe results (headless Chrome, `docs/qa/p15_machines.py`)
| Check | Result |
|---|---|
| 4 alt lists match the spec | PASS |
| 3 new moves: def, 3+3 cues of 3-8 words, TAGS, figure | PASS |
| kcal group: hacksq BIG, gluteext and legcurl LIFT | PASS |
| hacksq cap 30 kg | PASS |
| Colour tokens, body background, `CSSV` helper | PASS |
| Add sheet > Glutes lists all 3 | PASS |
| Swap sheet shows Hack Squat first | PASS |
| No "alt dropped" warnings, no console errors | PASS |
| **Total** | **31 PASS, 0 FAIL** |

Screenshots checked: Glutes A main view, leg press Swap sheet, Add sheet (Glutes), figures at 210 px (hacksq vs anglepress, gluteext vs glutemach, legcurl vs proney).

## Not tested
- Old probe suites p1-p14 were lost with a cleared temp folder. Not rerun.
- No real-device test.
