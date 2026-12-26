# The wall between the handles (23 Dec 2026)
Code: `handle_side.py`, `handle_band_final.py` (needs `handle_band.py` run first), `axis_check.py`, `raw_slice_check.py`; figure `handle_band.png`. Question: does the wall show where a lap could not reach?

**1. In line with the handles, above and below them: little or no difference.** On the UnchartedX vases this strip is as smooth as the rest
(roughness ratio 0.92-1.11) and level with it to about 1-25 um on four of them; on Vase-2 it sits about 60 um low. So a full-height block rocked between the handles, as in `lap_handles.py`
and paper 4 section 5.8, is **not** what the scans show: it would have missed this strip. Above and below the handles the body was worked all the way round.

**2. At handle height, between the handles: less round, clearly on four vases, slightly on PV001** (`handle_band_final.txt`).
Spread um, band / median other window / ratio: PV001 77 / 43 / 1.8; Vase-1 412 / 106 / 3.9; Vase-2 204 / 66 / 3.1; Vase-3 334 / 47 / 7.2; Vase-5 216 / 51 / 4.2.

**CORRECTION (23 Dec 2026).** The first version said 4-10 times on all five. Its "above and below" line was the median over several windows, which smooths
bumps out, so it was too small (PV001 22 instead of 43 um). Its axis was a straight line through slice centres, wrong on squat vases if any tilt is left (`axis_model.py`;
effect small here: Vase-3 515 to 501 um), and it read radially on a 40-55 deg shoulder (Vase-3 501 radial = 334 square to the wall).
Vase-3 against the dial gauge: 0.25-0.50 mm against 0.13 mm; part is the step between the sides, the rest unexplained.

**3. Block or freehand?** (`band_block_or_hand.py`; author's idea, a separate block between the handles.) Each side given its own arc leaves 11-48 um rms (body 6-22). So
each side is a fairly clean arc off the body's centre: fits a guided block or tool used one side at a time without a shared stop. "By hand" was an assumption, not shown.
**But hand rubbing passes the same test** (`hand_rub_sim.py`): with a template check after every ~30 um it leaves 13-34 um and bows 20-130 um; the scans have 20 (11-48) and 84 (8-105).
Unchecked rubbing fails (52-87 um left, or a bow of 0.5 mm). A well-guided block leaves 1-5 um, cleaner than most sides. So the test cannot pick block or hand; it does say the work was checked or guided.

**Reading.** The body looks worked in full turns above and below, and the band between the handles by a different, less exact method. Weighs against
one vertical-pass operation making body and band together at the same accuracy. Fits a turned or full-turn-lapped body with the
band finished separately. Says nothing about date: ancient and modern makers face the same obstacle.

**Limits.** Five vases, one scan each (vase-5-WM is the same scan). Petrie bodies are too uneven for a contrast (ratios 0.6-2, from the older `handle_band.py`), except UC6192-lo
(band 1264, rest 158) and UC15658-lo, both not yet checked by eye. Only one modern handled vessel passed the filters (MR-O1, 1.8), so there is no good modern
comparison. The Vase-2 grid must be `Vase-2_aligned` (0.2 deg from the scan frame); `Vase-2_tilt` is a failed 10 deg tilt search. Prior work: Young & Dunn 2023 measured it with dial gauges (`prior_work_check.md`); Vase-3 disagrees with theirs.

## Handle sides: wedge or squared? (author's idea, 23 Dec 2026; `lug_sides.py`, `lug_sides.txt`, `lug_sides.png`)
A block swinging round the jar axis leaves handle sides that point at the axis, so the handle widens outwards (wedge) by its own angular width.
Scans: PV001 +1 and +1 deg (wedge would be 27), Vase-1 +3 and -11 (25, 23), Vase-3 +3 and -3 (35). Vase-5 +2 and -11 (20, 21) but scattered. So the sides are close to parallel, not wedges.
If the block route was used, the handles were squared afterwards, or they were cut square before and the block stopped short. Author's proposal: a vertical hand tool. Petrie jars have hollows running up
the body to just under the handles (findings_out_of_round.md, "Does the dip line up with the handle heights?"), which fits vertical rubbing stopped by the handle, but those hollows are broad and mostly below,
not a narrow groove beside the handle, so they are not direct marks of squaring.

### Tool marks beside the handles: none found (23 Dec 2026; `lug_marks.py`, `lug_marks.txt`, `lug_marks_fifths.txt`, `lug_relief.py`)
- **Vertical groove at the foot of the handle sides:** none runs the height of a handle on any of 12 Petrie or 4 UnchartedX scans (Vase-2 did not measure). Cuts of 0.3-2.7 mm exist on several Petrie jars
  but nearly all are at the height of the drilled hole: the hole biting into the wall. UC6226 is cut 0.1-1 mm along the lower two fifths of all four sides; hole or tool not settled.
- **Overrun above or below the handle:** no consistent narrow groove.
- **Fine vertical lines:** the first signal (PV001, UC4356, UC4978, and modern MR jars) was the rounded corner at the foot. From 4 mm out it is gone (0.44-0.54 against 0.41-0.47 on open wall for PV001); Vase-5 one side stays
  at 0.65-0.67 out to 6 mm, but that scan has mesh rings, so not used.
- **The corner is rounded:** UC4978 keeps an even 0.1-0.55 mm fillet up nearly the whole of each side, PV001 up to 0.3 mm. A sharp-edged tool did not finish there; a rounded one, or later polishing, could have.
So parallel handle sides stand, but no mark says how they were made. Absence is weak evidence: polishing and scan detail (about 0.2-0.3 mm) would hide fine scratches.
