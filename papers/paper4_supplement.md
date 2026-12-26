# Supplement to "No Turing machine required"

*C. J. Tyrie, Verax Antiquity. ORCID [0009-0003-9218-1573](https://orcid.org/0009-0003-9218-1573)*

*Preprint, version 1, December 2026. Details, extra checks and full tables for part 4. Scripts and outputs are in the [vessel-machines](https://github.com/verax-antiquity/vessel-machines) repository; unless a folder is given, files named here are in `machines/review/`. "Main section" means a section of the paper.*


## S1. The target
Peak-to-peak values do not add: removing a 22 µm oval from PV001 lowers its 51 µm peak-to-peak only to 48 µm, because the peak is set by short, sharp lobes, not by the oval. The perfect-copy row shows how much of each value is the scan itself: almost all of PV001's (42 of 51 µm), but only about a third of Vase-5's (17 of 61 µm). So Vase-5 has about 40 µm of real higher-lobe out-of-round; PV001's cannot be told from its scan noise. The ladder's numbers in main section 4 contain no scan noise. The scanner-floor rows also matter. Below about 10 µm the scans cannot tell machines apart. A machine does not need to "know" π or φ in any case: it only needs to copy a curve.

**Which target features are above the scanner floor.** Paper 1 found reference balls on two scanners measure 2–8 µm oval, oval size repeats between independent captures to 10–30 µm, and broad features such as the handle dip to 1–20 µm. So the shape of the outline (fits of 12–40 µm against features many millimetres high) is well above the floor, but ovals of 11–38 µm are at the edge of capture repeatability. PV001's 22 µm oval and its direction are inside it and are not used as evidence; Vase-5's steady direction is the firmer result.

**Does the oval keep one direction?** (`oval_phase.txt`; R = 1 means the same direction at every height). Oval sizes here are peak-to-peak (twice the 2-per-turn amplitude) after a 5-step median filter, so they run about twice the values in paper 3 and are not the target numbers in main section 2. Vase-5 oval 28 µm, R 0.81, turning 29° from the lower to the upper half; Vase-1 79 µm, R 0.78; machine-made modern vessels median 57 µm, R 0.91; PV001 22 µm, R 0.07, turning about 81°. Pivot wobble copied into the work gives one direction, so it fits Vase-5 and the modern vessels but not PV001. PV001's oval is close to the noise floor (synthetic test shapes give 6 µm ovals of random direction, R 0.40), or it was re-mounted between stages. Re-framed, Vase-2 has oval 50 µm, R 0.75, turning 11°, which fits pivot wobble; Vase-3 has oval 29 µm, R 1.00, turning 15°, which also fits. (Earlier values of 0.9–1.2 mm came from the failed axis fit. Vase-3's oval depends on the axis: refined from the scan frame without the 2° tilt it reads 60 µm with a mixed direction, so the tilt-searched frame, the roundest, is used.)

## S2. The outline machines
### S2.1 All eight compared
Any of these can sit on the M4 base and be followed by the lap. Ordered low to high by the ranking rule.

| | P0 template | P2 4:1 pantograph | P3 wrapping band | P5 batten + blocks | P1 radius bars | P3b rolling bar | P6b arc knobs | P4 peg board (discs) |
|---|---|---|---|---|---|---|---|---|
| Shape stored as | full-size template | 4× template | pegs; band wraps onto them | pegs on a 4× drawing + 2–5 corner blocks | 12 + 7 bar settings | pegs + seats on one bar | 8-10 arms: pivot across, up, length | 34 peg runs |
| Consumables | template per design | 4× template per design | copper band | thin metal strip | none | none | none | none |
| Setting up | carving | carving | fitting | **pegs on the drawing** | compass on drawing | fitting | knobs set to numbers | fitting |
| Settings came from | drawing | drawing | computer fit | drawing | drawing | computer fit | knob numbers (fitted here) | computer fit |
| Analogue computation in the machine | copying | ×¼ | arc chaining | least-bending curve | arcs | arc chaining | arcs from fixed pivots | sum of cosine steps |
| Work while cutting | none | none | 9 re-hooks | none | 19 resets | none | none (height stops) | none |
| Outline fit | template | template ÷ 4 | 8 µm (PV001) | **20–40 µm, all 5** | 12 µm (PV001) | 8 µm (PV001) | 24–68 µm; 41–77 with 0.1 mm errors; 60–150 set by compass | 12–27 µm (3 vases), 38 (Vase-1) |
| Weak point | bar wobble | pin play | radius only shrinks per hook-up | strip/block joins | hand settings | unproven | tight arcs at neck/lip | hard to programme |

**Ranking rule** (for the order above). Machines that use up no parts rank higher; then less work for about the same error; then less thought to set up, as a tie-break. The rule is a judgement, so every score is given in its own column for readers to re-rank.

### S2.2 Batten with corner blocks
The batten is the boat-builder's and draughtsman's tool: a thin strip held against pegs takes the smoothest curve through them. Pegs placed on a 4× drawing of the outline, about every 4 mm, are enough. Tight bends at neck, lip and foot (radii 0.5–1 mm) are beyond any strip that can be made, so carved corner blocks — single arcs — take them, and the strip runs onto each block tangentially.

| Vessel | rms / max (µm) | Blocks |
|---|---|---|
| PV001 | 20 / 161 | 4 |
| Vase-1 | 40 / 120 | 5 |
| Vase-2 | 34 / 173 | 3 |
| Vase-3 | 23 / 121 | 3 |
| Vase-5 | 30 / 188 | 2 |

The strip must bend to a 5 mm radius at full size, which on a 4:1 pantograph means about 0.3 mm of seasoned wood or 0.12 mm of bronze. Peg placement error of 0.1 mm on the board becomes about 25 µm on the jar. The worst points sit at strip/block joins, where slope is continuous but curvature jumps. A finishing pass removes the ones that stand proud but not the hollows (next paragraph). (`machines/batten/`; Vase-2 and -3 on corrected outlines, `refit_v23_batten.txt`.)

**Finishing the batten's worst joins** (`batten_finish.txt`). A hand lap 2–20 mm long, which can only remove stone, takes Vase-5's batten outline from 29 to 20–28 µm rms; the largest error (a 150–180 µm hollow near a corner block) stays, because a lap cannot fill a hollow. So the hollow has to be put right on the board, before cutting.

**Correcting the strip on the board** (`strip_corrected.txt`). The maker compares the strip with the drawn line. At each gap of 0.3 mm or more (on the board) they add a peg, or split the corner block in two, and look again. Pegs can be no closer than 6 mm on the board and blocks no shorter than 2 mm. The scan is not used until the final score. The errors in the line are smooth over about 20 mm of board and the maker cannot see them; pegs and blocks are each set off the line at random. Median of nine builds, rms / worst point, µm on the jar:

| Board | Errors on the board | PV001 | Vase-1 | Vase-2 | Vase-3 | Vase-5 |
|---|---|---|---|---|---|---|
| 4:1 | none, first try | 24 / 161 | 43 / 121 | 36 / 173 | 27 / 121 | 34 / 188 |
| 4:1 | none, corrected | 16 / 42 | 31 / 76 | 19 / 71 | 23 / 70 | 23 / 62 |
| 4:1 | line, pegs, blocks 0.1 mm | 38 / 90 | 44 / 115 | 37 / 92 | 41 / 108 | 44 / 112 |
| 4:1 | line 0.3, pegs, blocks 0.1 mm | 81 / 195 | 85 / 222 | 81 / 189 | 80 / 216 | 84 / 212 |
| 1:1 | none, corrected | 18 / 96 | 23 / 69 | 19 / 65 | 30 / 195 | 32 / 231 |
| 1:1 | line, pegs, blocks 0.1 mm | 141 / 431 | 138 / 426 | 137 / 396 | 161 / 397 | 153 / 449 |

At 1:1 the maker is assumed to find gaps of 0.1 mm with a feeler. With 0.1 mm errors, 20–39% of the full-size strip would then be bent tighter than it can go, so those results are optimistic as well as poor. At 4:1 this is 0–3%.

**The batten without a pantograph** (`batten_full_size.txt`). Strip, pegs and blocks at full size, copied 1:1 by a follower on a slide. A strip that bends to radius R needs a thickness of about 2 × strain limit × R: with 0.8% for green wood or split cane and 0.3% for work-hardened copper, R = 15 mm needs 0.24 mm wood or 0.09 mm copper, and R = 40 mm needs 0.64 mm wood or 0.24 mm copper. Tighter bends go to corner blocks.

| Strip limit | PV001 | Vase-1 | Vase-2 | Vase-3 | Vase-5 | Corner blocks |
|---|---|---|---|---|---|---|
| R 15 mm (0.24 mm wood) | 54–68 | 29–39 | 44–60 | 42–60 | 20–47 | 4–40 |
| R 40 mm (0.64 mm wood) | 69–81 | 29–32 | 49–52 | 71–75 | 18–32 | 7–60 |

µm rms, from exact pegs to pegs set ±0.05 mm off the line; maxima are 77–394 µm, again at the joins. The loss chain hardly changes: play and stick-slip undivided give 12.2 µm left and a 0.027 mm bump, against 11.2 µm and 0.024 mm through the pantograph. So with pegs this good and a perfect line, the pantograph is not needed for four of the five vases. With errors of 0.1 mm it is (table above). PV001, whose lip and foot need tighter bends, loses most (54–68 against 20 µm), and needs either a thinner strip or many more blocks. Thin wood veneer and hammered copper sheet are both known from Old Kingdom Egypt, but strips this thin and even are not attested.

### S2.3 Cam discs
Round discs, each turned half a turn (or a full turn, "over the top") by a run of pegs in a moving board, push stacked slides whose sum sets the tool. With height tied to the board, 12 discs fit Vase-2, -3 and -5 to 12–27 µm rms (Vase-2 and -3 on the re-framed outlines), and 16 discs fit Vase-1 to 38 µm; PV001's sideways lip defeats a single pass. Tolerances of ±0.05 mm on peg starts and ±2° on the detents give about 24 µm. The catch is programming: the settings come from a fit, and a rule that needs no calculation takes 5–10 times as many discs. (`machines/cams/FINDINGS.md`.)

### S2.4 Arc knobs
The outlines are well described by 8–10 arcs. In P6b each arc is an arm on its own pivot, set by three knobs (pivot across, pivot up, arm length) on cross-slides with scales, laid out on a 4:1 board so that board errors reach the jar divided by 4. A height rod hands the tool from arm to arm. Because every arc is placed from its own pivot, setting errors stay local:

| Vessel | Arms (knobs) | Ideal | Board errors 0.1 mm | 0.2 mm |
|---|---|---|---|---|
| PV001 | 10 (30) | 68 | 77 | 97 |
| Vase-2 | 8 (24) | 47 | 58 | 83 |
| Vase-3 | 8 (24) | 64 | 73 | 93 |
| Vase-5 | 8 (24) | 24 | 41 | 70 |

(rms µm on the jar.) A first design that built the curve by adding up turning (a steered trolley, settings as steering angle and distance) failed: small errors accumulated to 0.2–1.3 mm. The lesson for any analogue curve machine is to place each piece from a fixed reference. The knobs carry design choices (bulge, shoulder, neck, lip), so no drawing is needed; a straight section is a knob turned to a very large radius. (`machines/arcknob/`, `machines/knobs/`.)

![Fig. S1](fig4/fig4_arc_knob.png)

*Fig. S1. Arc knobs: 8–10 arms on fixed pivots, each set by three number knobs (pivot across, pivot up, arm length). Height stops hand the tool from arm to arm.*

![Fig. S2](fig4/fig5b_arcs_vs_waves.png)

*Fig. S2. Fit error against number of settings for five vessels (PV001, Vase-1, Vase-5, ME2, ME4): a chain of smoothly joined arcs against a sum of cosine waves (`analog/findings_profiles.md`).*

### S2.5 Also tried
| Method | Result | Why rejected |
|---|---|---|
| Sum of sine waves | 40–240 µm | outlines are arcs, not waves |
| Conics, rolling curves, blends | worse than arcs | — |
| Stepped pivot settings | no steps found | radii continuous (weak test) |
| Four-bar linkage | 3 linkages: 90–170 µm | wrong curve family |
| Steered trolley (arc knobs by dead reckoning) | 170–1300 µm with realistic errors | errors accumulate |
| Standard-curve kit | 3–10× the free fit | no shared set |
| Lever-ratio discs | 12 discs, 14 µm | an over-elaborate template |
| Two-pass lip machine | lip 6–10 µm | extra pass for one feature |
| No-calculation disc rule | 64 discs for 37 µm | 5–10× the discs |
| Standard unit for disc sizes | no unit | — |
| Batten without blocks | strip would need to be 6–15 µm thick | not makeable |

## S3. Losses from settings to stone
The disc machine was then simulated with the losses a real machine would have (`machines/cams/loss_chain.py`):
- backlash;
- give in the frame, following the depth of cut;
- tool wear;
- stick-slip in the follower;
- heat drift;
- polishing afterwards.

Losses that are the same on every run (backlash, most frame give, the average effect of wear) are removed when the operator re-tunes after a test cut. The losses that remain decide the result.

With a realistic budget (backlash 20 µm, give 20 µm per mm of cut, wear 50 µm per job, stick-slip 5 µm, heat 10 µm), the machine leaves about 13 µm of shape error that cannot be tuned out. Its bumps round the circumference are 0.028 mm, matching PV001 (0.03 mm). A rough budget gives 0.10 mm, or 0.05 mm after polishing, and does not match.

In simulation the machine stays inside the scan only if tool wear is held below about 60–100 µm per job and stick-slip below about 8 µm (the one-at-a-time results are below). That means frequent sharpening, a hard tool, or light finishing passes. Backlash on a one-way feed does not matter, and frame give matters only above about 50 µm per mm of cut. These budgets are assumptions, not measured values for stone.

The same losses were applied to the batten and arc-knob machines (`machines/loss_chain_all.py`), together with the effects special to each:
- for the batten, the bent strip creeping during the job;
- for the arc knobs, a fresh hand-over error at each arc join on every run.

With the realistic budget, all three machines give round-the-jar bumps of 0.025-0.029 mm. Neither special effect changes the result much: the batten's creep was harmless up to 100 µm, and hand-over errors up to 50 µm add at most 7 µm of shape error.

The limit is therefore set by the cutting stage, mainly tool wear, and not by how the outline is stored. The batten is slightly better, because its 4:1 pantograph divides play and jitter by four.

**How much loss is allowed** (`loss_sensitivity.txt`, disc machine, one loss changed at a time, the others at the realistic mix). The round-the-jar bump passes PV001's measured 0.03 mm when frame give passes about 50 µm per mm of cut, tool wear about 60–100 µm per job, or stick-slip about 8 µm. It passes Vase-5's 0.05 mm at about 180 µm/mm, 120 µm and 18 µm. Backlash on a one-way feed and slow heat drift do not change the bump; they shift the whole outline and are removed by re-setting. So the claim rests on a stiff frame, a slow-wearing tool (or one corrected between jobs) and smooth slides.

**Outline and roundness in one body** (`whole_jar.txt`). The corrected 4:1 strip with 0.1 mm errors sets the outline, and the M4 errors (main section 4) act while it is cut. Body only, medians of nine runs, µm. The first row is a control: with a perfect outline, the roundness errors and the lap add only 2–3 µm to the outline.

| Case | Oval | Out-of-round | Outline rms, five vases | Outline worst point |
|---|---|---|---|---|
| Perfect outline, errors random at each stop | 33 | 40 | 2–3 | 5–9 |
| Strip outline, errors random at each stop | 33 | 40 | 32–39 | 83–98 |
| Strip outline, errors drifting over 30° | 27 | 36 | 33–39 | 81–97 |
| Strip outline, errors drifting over 120° | 27 | 36 | 33–39 | 81–97 |
| Same as 30°, tool shortening 50 µm during the job | 27 | 36 | 33–39 | 81–97 |

Drift and wear make no difference here because the lap grinds down to one fixed level and removes them. That is the main idealisation: a real lap wears and gives. The errors act on the radius in the same way at every height, so the roundness is the same for all five vases. Force, chatter and heat acting on each other are not modelled.

## S4. Do the arcs show how the outline was made?
The outlines fit well as chains of circular arcs, but so do the handmade and Petrie vessels (main section 5). A good arc fit does not on its own point to any method. We therefore scored every outline three ways:
- curvature step-likeness: whether the curvature jumps between levels, as arcs joined end to end would make it;
- ripple: the rms left after a smooth fit with knots every 4 mm;
- strength of any regular period: wavelengths 0.5 to 4 mm, measured against the median power in that band, where noise alone scores 5 to 10.

The same scores were applied to synthetic controls built on the PV001 shape (table below; `analog/fingerprint.py`).

| | Step | Ripple (µm) | Period |
|---|---|---|---|
| Smooth generator (cam discs, peg board, batten) | 0.31 | 1.9 | 7 |
| CNC straight-line moves (G01), 1 mm / 2 mm | 0.43 / 0.49 | 3.0 / 4.4 | 19 / 117 |
| CNC ball-nose cutter, 0.5 mm stepover | 0.31 | 2.8 | 255 |
| Hand facets 2-8 mm, then sanded | 0.37 | 13.2 | 78 |
| UnchartedX, clean scans (PV001, Vase-5) | 0.36-0.39 | 3.4-5.6 | 17-36 |
| Modern CNC vessels, median (n = 41) | 0.33 | 3.5 | 27 |
| Handmade (n = 36) / Petrie (n = 49), medians | 0.36 / 0.32 | 9.7 / 8.4 | 33 / 40 |

The clean UnchartedX scans are as smooth as modern machined vessels. They show neither the ripple and period of hand faceting nor those of a faceted template rounded by hand.

The CNC methods of the 1970s and 1980s cut in straight-line and arc moves (G01 and G02/G03), and their CAM software fitted curves with arc pairs (biarcs); true spline paths came only in the 1990s and 2000s. Those methods would be expected to leave a regular chord or stepover period, and none is seen. Polishing can remove such a period, so CNC is not ruled out by this test, but it is not indicated.

The measurements fit best with a smooth continuous generator, as in the disc, peg-board and batten machines, or with any method followed by polishing. The arc fits describe the shape; they are not evidence that it was made as separate arcs.

With the lip, neck and base cropped, PV001 and Vase-5 score a ripple of 2.7-2.8 µm, close to the smooth control (1.9 µm). Their bumps round the circumference are 0.03-0.05 mm (median).

Vase-2 and Vase-3 were first measured with the standard axis set-up, which fails on these two squat vases (paper 1, section 3.5) and gave false bumps of 0.5–0.7 mm. Re-measured in a correct frame (Vase-2: its own scan frame with the axis refined through the slice centres, `machines/review/reframe.py`; Vase-3: the bowl set-up's tilt search, about 2° off the scan frame), Vase-2 has ripple 6.1 µm and median bump 0.08 mm and Vase-3 ripple 8.4 µm and median bump 0.14 mm: close to the clean pair, rougher than it but smoother than Vase-1. Vase-3's worst bumps (several mm) are chips, not shape. Neither shows a regular period (24.8 and 19.1, at noise level).

Also left out:
- Vase-1, whose raised ribs repeat at a regular spacing and so give a strong period;
- Vase-2B and Vase-3B, which are not second captures but bowl set-up runs of the same scans (Vase-2B a failed one).

Scores and method: `analog/fingerprint_masked.py`.

![Fig. S3](fig4/fig5_fingerprints.png)

*Fig. S3. Method fingerprints. Synthetic controls on the PV001 shape (grey), clean UnchartedX scans with the lip and base cropped (blue), and the medians of the scan groups (dark). The shaded band marks the period strength that noise alone gives.*

## S5. Settings
**Settings found by hand** (`hand_setup.txt`). We set each machine with only a drawing, a ruler and dividers.
- Discs, rule "throw = rise of the drawing over one disc spacing": 140–390 µm rms on PV001 after one trial cut, and 0.3–4 mm on the other vessels, because small reading errors add up along the outline. Discs need computed settings.
- Arc knobs, each arm set by drawing a circle through three points of the drawing: 59–153 µm rms with 14–20 arms (max 266–853 µm), against 24–68 µm for computer-fitted arms. The limit is where the joins fall, not reading error.
- The batten, templates, radius bars and the pantograph tracer (which copies a template) are set straight from the drawing, so only they are computer-free end to end. Of these, only the batten was scored on all five vessels.

**Number of settings** (`dof_check.txt`). The disc, batten and arc-knob fits use 24–40 numbers. An evenly knotted cubic spline with the same 24–40 numbers reaches only 145–390 µm rms on the same outlines, against 12–31 µm for the machines on Vase-5. So the good fits are not just a matter of enough free numbers: arcs placed where the outline turns suit these outlines far better. None of the methods predicts a removed band of a lip or foot, so the fits describe the outlines; they do not single out a machine.

**Discs set by nudging** (`disc_trial.txt`). No jar has to be cut for each try: the machine can draw its curve with a pencil over the 4:1 drawing. The maker starts from the dividers rule, moves one setting, and draws again. They lay the 40 gaps end to end with dividers, and keep the change if the total got shorter. When nothing helps, they use smaller moves. Gaps are read to 0.1 mm on the board. Median of six runs, rms / worst point, µm on the jar:

| Discs, closer together where the line bends | Pencil lines | PV001 (below the lip) | Vase-1 | Vase-2 | Vase-3 | Vase-5 | 
|---|---|---|---|---|---|---|
| 24 | 0 | 132 / 475 | 386 / 784 | 1974 / 2785 | 1661 / 2425 | 377 / 615 |
| 24 | 300 | 94 / 384 | 295 / 832 | 359 / 2648 | 332 / 2359 | 184 / 470 |
| 24 | 10,000 | 74 / 353 | 220 / 916 | 315 / 2732 | 295 / 1565 | 135 / 401 |
| 36 | 10,000 | 76 / 293 | 154 / 858 | 257 / 1140 | 187 / 830 | 136 / 577 |

Most of the gain comes in the first 300 lines, and then it stalls 5–20 times short of the computer fits (12–38 µm with 12–16 discs). Each disc overlaps its neighbours, so a real improvement needs several settings moved together. With this method the discs are not a computer-free route to these vases. A cleverer method might do better; we tried only this one, with two ways of placing the discs at the start.

**Arc knobs: new vases from one design** (`families.txt`). Copying a given vase is the hard case. Making a new one from a design that already works is easier.
- **One pivot on its own cannot be nudged.** Its arc then misses both neighbours by the size of the nudge: 1 mm gives a 1 mm step.
- **Groups can.** Three moves keep every join exactly smooth: sliding all the pivots sideways (fatter or thinner), lifting everything above the widest point (which adds a straight band), and swinging everything above a join about that arc's own pivot (which opens or closes the top). None needs a sum. The machine would need the upper pivots on one carriage (Fig. S5).
- **Tops and bottoms can be mixed.** Every outline is upright at its widest point. Cut there, any top meets any bottom once it is slid sideways to the same width. All 25 combinations of the five vases join with no more of a corner than the vases' own two halves (median 1.1° against 1.2°, which is the reading error) and a step of at most 0.07 mm (Fig. S6). Five tops and five bottoms would give 25 designs.
- **We see no sign that the five vases were made that way.** No two share a top or a bottom at the same size; the closest pair differ by 1.1 mm rms.

![Fig. S5](fig4/figS5_nudges.png)

*Fig. S5. Vase-5's arc-knob design (blue) and five vases made from it by moving pivots in groups (drawn without handles).*

![Fig. S6](fig4/figS6_mix.png)

*Fig. S6. Five bottoms and five tops, mixed. Blue: the real vases. Brown: new combinations (drawn without handles).*

**Routes to the disc settings without a computer**, not yet tried:
- **Two machines, as with tides.** Kelvin's tide work used one machine to *analyse* records into components (the harmonic analyser, an integrator) and another to *predict* (the tide predictor, a summing machine). Here an analysing device would trace a master drawing and output disc settings, and the disc machine would then cut the jar.
- **Windowed moment analyser.** A stylus follows the master drawing; over each window a planimeter or disc-and-wheel integrator (Amsler 1856; Thomson 1876) reads the area, first moment and second moment of the change in radius. Those give each disc's throw, start and width directly. A harmonic analyser on its own would give the wrong parameters, because the discs are local steps, not sine waves.
- **Arc-first, then a table.** Find arc centres and radii on the drawing by compass (the outlines are arc chains), then pick disc settings for each arc from a pre-made table or set of standard cams.
- **Local differences.** A stylus traces the drawing and a pair of dividers reads the change in radius over each window; each reading sets one disc. This needs no maths but 5–10× the discs (S2.3).
- **Integrating devices.** Disc-and-wheel integrators (Thomson 1876) and planimeters measure areas and moments mechanically, which is enough to place a step of the right size and width.

## S6. Index plate and laps
**A hand-divided index plate** (`index_gaps.txt`). 360 holes stepped round a 150 mm plate with dividers, each step off by 0.01–0.1 mm, the closing gap then shared out evenly. The worst neighbour gap is 0.01–0.14°, which adds only 0.3–4 µm to the scallop between passes on a 60 mm jar, and the scallop is lapped off. Errors in position only turn the pattern round the jar. So the plate need not be exact.

**Lapping a jar that has handles** (`lap_handles.txt`). The M4 lap in main section 4 turns the jar in full circles, which would grind the handles off. It can still be used above and below them with a separate block for each part. For the band between the handles we simulated rocking the jar under a block, then giving it half a turn and grinding the other side to the same stop (M3 surface, handles 20° to each side of their centres, 6 runs). A block covering 90–120° brings the band to 25–41 µm out-of-round; a 60° block gives 63 µm, and a 90° block whose second side stops 50 µm off gives 57 µm. So a careful maker could have made the band nearly as true as the body. The scans show it was not done that accurately: the band is less round than this (S7), though each side is close to a clean arc of its own.

**Turning steadily instead of in steps** (`turning_sim.py`). The jar turns continuously and the guided tool takes a full turn at each height, with the same pivot, tool-reach and template errors as M1–M3. In a full turn the random errors drift smoothly instead of jumping at each stop; how fast they drift is not known, so two values are shown. Medians of nine runs, ten finishing turns, µm.

| Errors as in | Lap | Oval | Out-of-round, drift over 30° / 90° | Indexed machine, same errors: oval, out-of-round |
|---|---|---|---|---|
| M1 (wooden peg) | no | 313 | 570 / 381 | 364, 1058 |
| M2 (stone pivot) | no | 153 | 244 / 177 | 149, 378 |
| M3 (round pivot, guided slide) | no | 33 | 75 / 44 | 36, 130 |
| M3 | yes | 32 | 44 / not run | 27, 37 |

With a single finishing turn M3 gives an oval of 35–45 and out-of-round of 38–96. Tool force, chatter, and whether a hand-fed tool could cut hard stone this way are not modelled.

## S7. The handles and the wall between them
The handles are not part of the machine claim. Handle dips, rounded edges and uneven sides (papers 2, 3) point to separate work after the body was shaped. A second peg lane can reproduce the Vase-5 lug (36 µm rms, 7 blocks) as a demonstration, but we do not claim it was done that way. Vase-1's ribs sit on an axis tilted ~0.45° from the body, which also points to a separate set-up.

**The wall between the handles is less round than the body** (`machines/review/handle_band_final.py`). No tool that makes full turns against the vessel can reach the band of wall at handle height. We compared its roundness with windows of the same height, at the same angles, on the rest of the body. The axis is fitted from slices outside the band, so the handles cannot shift it, and allows for the wall's slope, which matters on the squat Vase-2 and Vase-3.

| Vase | Between the handles (µm) | Rest of body, median window (µm) | Ratio | Ratio to the worst other window |
|---|---|---|---|---|
| PV001 | 77 | 43 | 1.8 | 1.5 |
| Vase-1 | 412 | 106 | 3.9 | 3.1 |
| Vase-2 | 204 | 66 | 3.1 | 2.5 |
| Vase-3 | 334 | 47 | 7.2 | 5.3 |
| Vase-5 | 216 | 51 | 4.2 | 3.4 |

Spread of the wall round the vase, 2nd to 98th percentile, square to the wall, averaged over the window's height, smoothed over 9°, kept 10 mm clear of each handle and its fillet. These are not the out-of-round values of main section 2, which are peak-to-peak and unsmoothed. PV001 and Vase-1 have windows both above and below the handles; on the other three there is not enough plain wall above them, so the rest of the body means below.

- **It is not the handles' own shape.** The windows keep 10 mm clear of handles and fillets, and the difference runs along the whole wall between them (main Fig. 8).
- **The two sides differ in depth.** On Vase-1 one side of the band sits about 0.3 mm lower than the other, and on Vase-3 about 0.2 mm, as if each was brought down separately without a shared stop. If the band is given its own best centre, which removes this step, it is still 2–4 times less round than the body on all five.
- **The body was worked across the line of the handles.** Directly above and below each handle the wall is as smooth as elsewhere (roughness ratio 0.92–1.11) and level with it to about 25 µm on four vases (Vase-2 is about 60 µm low). A tall block rocked between the handles would have missed that strip.

- **Each side is close to a clean arc of its own** (`band_block_or_hand.txt`). If each side is given its own best arc (own centre and radius), only 11–48 µm rms is left, against 6–22 µm on the body treated the same way (1.4–4 times). Most of the band's error is therefore that the two sides sit on arcs that do not share the body's centre or radius, not that they are lumpy.

Clean arcs do not show which tool was used. We simulated a person rubbing one side with a hand-held stone (`hand_rub_sim.py`), scored the same way. The stone finds its own rest on the wall, so it takes high spots first.

| Simulated method, one side between the handles | Left after its own arc (µm, median, 5–95%) | Bow against the body (µm, median) |
|---|---|---|
| Hand rubbing, 5–40 mm stone, checked against a template (gauge error 100 µm) | 33–34 (17–56) | 60–130 |
| Same, gauge error 30 µm | 13–32 (8–44) | 20–130 |
| Hand rubbing, 60 mm stone, checked, gauge error 30 or 100 µm | 6–8 (3–14) | 370–390 |
| Hand rubbing, 5–20 mm stone, never checked | 52–87 (13–127) | 130–230 |
| Hand rubbing, 40–60 mm stone, never checked | 4–5 (2–10) | 550–600 |
| Block held by a guide, 5–20 µm play | 1–5 (1–8) | 33–38 |
| **Scans, 10 sides** | **20 (11–48, full range)** | **84 (8–105, full range)** |

Patient hand rubbing with regular checks matches the scans on both measures, if the stone is no wider than about 40 mm; a 60 mm stone bows too much. Rubbing without checks does not: it leaves either lumps or a large bow. A well-guided block would leave a cleaner arc than most sides show, even allowing about 6 µm of scan noise, so if a block was used it was loosely held or finished by rubbing. The rubbing pressure, habits and gauge errors are guesses, and taking off 1.5 mm instead of 0.5 mm doubles the hand-rubbed error (75 µm), so this shows that hand work is possible, not that it was used.

The simplest reading is that the body was worked in full turns clear of the handles, and the band between them separately and less exactly. On PV001 the effect is small enough that we would not claim it from that vase alone. It counts against one set of indexed vertical passes making the body and the band together, which should leave both equally round. It does not separate ancient from modern work, or hand from machine: any maker using full turns meets the same obstacle.

Limits: five vases, one scan each. We have only one modern handled vessel that suits the test (MR-O1, ratio 1.8), so we cannot say how common the pattern is in modern work. Most Petrie jars are too uneven overall to show a contrast (ratios 0.6–2). One, UC6192, looks similar by eye, with a very round lower body that turns uneven around the handles; it has not been studied further.

**The handles are not wedges** (`lug_sides.py`). A block that swings round the vessel's axis and stops at the handle leaves handle sides that point at the axis, so the handle would widen outwards. We sliced the handles across and measured the angle between their two sides.

| Vase | Angle between the sides, each handle | Wedge a swinging block would leave |
|---|---|---|
| PV001 | +1°, +1° | 27° |
| Vase-1 | +3°, −11° | 25°, 23° |
| Vase-3 | +3°, −3° | 35° |

Plus means widening outwards, minus narrowing. The sides are close to parallel (Fig. S4). Vase-5 looks the same but its slices scatter too much to use, and on Vase-2 the slices missed the handle sides. So a swinging block cannot be the whole story: either the handles were squared afterwards, for example with a stone rubbed up and down beside them, or they were cut square first and the block stopped short of them.

![Fig. S4](fig4/fig8_handle_sides.png)

*Fig. S4. One handle on each of four vases, sliced across and seen from above (black, scan), with the wedge a swinging block would leave (red) and parallel sides (blue dashes). Gaps in the sides are the drilled holes.*

We looked for marks of such a tool beside the handles on 12 Petrie scans and four UnchartedX vases and found none (`lug_marks.py`): no groove running the height of a handle, and no vertical lines once the rounded corner at its foot is excluded. The cuts we did find on several Petrie jars are nearly all at the height of the drilled hole. UC6226 is cut 0.1–1 mm along the lower part of all four handle sides, which we cannot explain. This is weak evidence either way, because polishing would remove fine marks and the scans resolve only about 0.2–0.3 mm.

**Earlier measurements of the same band.** We are not the first to measure it. UnchartedX published a video on the area between PV001's handles in February 2023 (we have not been able to check the figures given in it), and Qvist (February 2023) quotes M. Marčiš for deviations under 0.1 mm there, which agrees with our PV001 figure. Young and Dunn (2023) ran dial gauges round the real vessels on a rotary table, with a separate reading between the handles. Four of their six vessels match ours in size:

| Vase | Their name | Dial gauge, between handles (mm) | Dial gauge, other heights (mm) | Our scan, between handles (mm) | Our scan, other heights (mm) |
|---|---|---|---|---|---|
| PV001 | Red Granite Amphora | 0.23 | 0.01–0.13 | 0.12–0.17 | 0.06–0.15 |
| Vase-1 | V01 | 0.38 | 0.23–0.38, one "large" | 0.5–0.8* | 0.12–0.30 |
| Vase-3 | V03 | 0.13 | 0.05–0.10 | 0.25–0.50 | 0.07–0.17 |
| Vase-5 | V05 | 0.23 | 0.08–0.25 | 0.14–0.44 | 0.07–0.17 |

Here our values are maximum minus minimum at a single height, square to the wall, so they are larger than the averaged spreads above. (*Vase-1 leaves out heights where the handle fillet strays into the window; confirmed by a second code, `raw_slice_check.py`.) PV001 and Vase-5 agree to about 0.1 mm. Vase-1 is higher in our scan. **Vase-3 is two to four times higher in our scan.** Part of the gap is the step between its two sides, which a gauge swept along one side at a time would not see: without the step our reading is about 0.16–0.36 mm. The wall there also slopes 40–55°, so the direction of the gauge matters (read horizontally, our values are about 1.5 times larger). The report does not give the height, arc or direction of its between-handle reading, so the rest of the gap is unexplained.

The band is worse than every other height in their table on PV001 and, by less, on V03. On V05 their reading at 101 mm, which falls at handle height, is as large as the one between the handles (0.25 mm), and their two readings lower on the body are 0.08 and 0.11 mm; that matches our picture. Their readings also include any error in centring the vessel on the table. The report compares the vessels with modern lathe work and does not comment on the difference. We have not found the band-against-body comparison, the depth difference between the two sides, or the reading of separate finishing published elsewhere, but videos and forums are hard to search.

## S8. Vase-2 and Vase-3: correcting the frame
Outlines first cut along the failed axis differ from the corrected ones by about 0.2 mm rms (`outline_frame_check.txt`). Every fit of these two vases was repeated on the corrected outlines, and the paper's tables use those values (rms / max, µm):

| | Vase-2, corrected | Vase-2, old | Vase-3, corrected | Vase-3, old |
|---|---|---|---|---|
| Batten, 4:1, corner blocks | 34 / 173 | 22 / 120 | 23 / 121 | 27 / 125 |
| Batten, full size, exact pegs | 44 / 330 | 37 / 287 | 42 / 305 | 41 / 325 |
| 12 cam discs | 27 / 198 | 24 / 151 | 15 / 86 | 17 / 121 |
| 8 arc knobs | 47 / 208 | 48 / 170 | 64 / 488 | 58 / 259 |

The Vase-3 arc-knob worst point (488 µm) is at the lip: every point over 150 µm lies in the top 8 mm, and two of the eight arms collapse into one there. Below the lip the same fit gives 40 µm rms, 122 µm max (`locate_v3_max.txt`). With a ninth arm (27 knobs) Vase-3 gives 47 / 313 µm ideal and 59 µm rms with 0.1 mm board errors (`refit_v23_arcknob_Vase-3_9arms.txt`).

No confidence intervals are given on the fits. Differences between machines below the 10–30 µm capture repeatability should not be read as rankings.
