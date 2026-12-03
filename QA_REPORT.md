# QA Report: SCULPT v3.13.0

**Date:** 2026-12-03
**Verdict:** PASS (light QA: new probe p16, old probe p15, screenshots checked by eye)

## Change
- **10 no-bench moves** (dumbbells + mat + wall, or standing): floor press, floor fly, push-up, standing squeeze raise, standing low-to-high fly, wall-seated press, half-kneeling 1-arm press, leaning lateral raise, side-lying rear-delt raise, split-stance row. Added as swaps on Push and Pull cards.
- **New day: Dumbbell Upper** (tab DB UP, ~55 min, 6 cards). No bench needed.
- **Weekly floors:** Chest 8, Shoulders 8, Back 8, Core 4, Glutes 12. Caps: Chest 16, Shoulders 16. Stats > Week shows Muscle sets near the top with Low / High.
- Spec: `docs/superpowers/specs/2026-12-03-no-bench-upper-design.md`.

## Probe results (headless Chrome)
| Probe | Result |
|---|---|
| `docs/qa/p16_nobench.py`: 10 moves (def, cues 3-8 words, figure, no bench, floor max 14), 10 swap lists, DB Upper cards/sets/alts/time, plan warning, push/pull lists, floors in target, Stats Low + order, Add sheet filters and "No bench" tag, rules text, kcal group, version, no dropped alts, no console errors | **90 PASS, 0 FAIL** |
| `docs/qa/p15_machines.py` (v3.12) | 30 PASS, 1 FAIL: the version check expects 3.12.0. Expected. |

Screenshots checked: DB Upper day, Stats week, Add sheet (Push > Chest), Swap sheet (Push > Shoulder press), all 10 new figures next to kneepush and dber. One fix made: low-to-high fly end pose had the dumbbells on the face.

## Not tested
- No real-device test.
- Old probes p1-p14 are lost. Not rerun.
