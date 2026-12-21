# No Turing machine required: a simulated analogue workflow for the most precise ancient Egyptian-style stone vases

*C. J. Tyrie, Verax Antiquity. ORCID [0009-0003-9218-1573](https://orcid.org/0009-0003-9218-1573)*

*Draft, December 2026. Part 4; builds on papers 1–3 ([1](https://doi.org/10.5281/zenodo.25420446), [2](https://doi.org/10.5281/zenodo.25420454), [3](https://doi.org/10.5281/zenodo.25420457)).*


## Abstract
- The most precise Egyptian-style stone vases in public scans (the "UnchartedX" set, privately held, of unrecorded find history) have ovals of 11–38 µm and smooth outlines. Vase-2 and Vase-3 needed re-measuring in a correct frame (the standard axis set-up fails on them); re-framed, they fit the same picture (sections 5.7–5.8). It is often argued that only computer-controlled machining could produce them.
- We ask a narrower question: could a machine with **no digital or programmable computer** reach the measured precision? Analogue mechanical computation is allowed, and is central: pivots, index stops, templates, pantographs (multiplication), cam discs (addition of cosine steps) and a sprung strip (an analogue spline). We make no claim about who made the vases, or when, and nothing here is evidence for or against their age or authenticity.
- **Roundness.** A simulated ladder of five machines shows that a worn-in stone pivot, a 360-stop index plate, a guided slide and a rotary lap reach the UnchartedX numbers: oval 26 µm, out-of-round 37 µm, profile 15 µm. In the simulation the oval that remains is the pivot's own wobble copied into the work, which fits Vase-5, whose oval keeps one direction up the body, but not PV001, whose oval turns about 80° (section 5.8).
- **Outline.** Eight ways of storing the outline are fitted to the real scans, from a carved template to an automatic peg-board of cam discs. A thin strip sprung through pegs on a drawing, with 2–5 carved corner blocks for the tight bends and a 4:1 pantograph, gets all five UnchartedX outlines to 20–40 µm rms (it matches on rms, not on worst point: max 120–190 µm at the strip and block joins, which the scans do not show; a hand lap brings Vase-5 from 29 to 20–28 µm rms but cannot fill the worst, a 150–180 µm hollow), with settings read straight off a drawing; among the machines that reach this level it is the only one that needs no computer at any stage, given a drawing made by hand (templates, radius bars and the pantograph tracer also need none, but carry the template's error or were scored on PV001 only). The pantograph it was designed with is a 17th-century AD device, but it is not essential: at full size, with a 0.24 mm wood or cane strip (or 0.09 mm hammered copper), more corner blocks and pegs set to ±0.05 mm, Vase-1, -2, -3 and -5 come to 20–58 µm rms and PV001 to 54–68 µm, with maxima of 77–394 µm at the joins (section 5.8). This full-size batten is the computer-free candidate that uses no later device. Automatic cam-disc machines reach 12–27 µm on Vase-2, -3 and -5 and 38 µm on Vase-1 (not PV001), but with settings we found by computer fitting (section 6). A machine set by plain number knobs (8–10 arms on fixed pivots, 3 knobs each) reaches 24–68 µm with computer-fitted settings (41–77 µm with realistic setting errors: each pivot and arm set to ±0.1 mm sd on the 4:1 board, ±0.025 mm on the jar), but only 60–150 µm when 14–20 arms are set by compass from a drawing; the arms sit on a 4:1 board (section 5.8).
- Handles are left out of the machine claim: the scans show they were finished separately.
- So in simulation the measured rms roundness and outline can be reached without a stored-program digital controller (a Turing-complete computer). In simulation it can be achieved with stiffness, wear-in, many small steps, a fine abrasive, and special-purpose analogue mechanisms of a kind known from the Antikythera mechanism to Kelvin's tide predictor. This is one possible route, not the route, and it is a simulation result still to be tested physically.

## 1. Question and scope
The question started from a public disagreement (about 2023) with Mark Qvist, whose analysis argued that the vases embody geometric design that even modern CNC would struggle to replicate. Our counter-argument was that analogue machines — from Kelvin's tide predictor (1872) to the Michelson–Stratton harmonic analyser (1898) — compute curves mechanically, and that mechanical precision comes from how parts are made and worn in, not from computation.

This paper tests that counter-argument quantitatively. It is a feasibility study: every machine is simulated against the measured scans, and every machine uses components that could be made with hand tools (section 5.8 separates those known from antiquity from later analogies): hand-made parts, abrasive and patience. Some (a 360-hole plate, 5 µm abrasive, a 0.3 mm strip) still need to be demonstrated. We do not argue that any of these machines existed.

**What counts as computation here.** Several of the machines compute: a pantograph multiplies, cam discs add, a batten solves for the least-bending curve through its pegs. That is allowed. The line we draw is at a **stored-program, Turing-complete digital controller**. A cam or peg machine is "programmable" in the everyday sense, and that is allowed: it is a special-purpose analogue mechanism. (Any finite machine can be simulated by a Turing machine; our claim is only that none is needed in the shaping loop.) We also track a second, easily hidden kind: computation needed to *set up* a machine. Where our settings came from computer fitting, we say so, and section 6 discusses how they could be found without one.

**Assumptions.**
- The vases were worked vertically on a fixed axis and turned a step between passes (paper 2's working hypothesis for the Petrie jars; here only a design choice).
- A finishing stage (lapping, tumbling or hand polishing) follows shaping. Its effect is modelled for roundness, not for the outline.
- Handles and other non-round features were worked separately (section 7).

## 2. The target
What any method must reach, from papers 1–3:

| Feature | UnchartedX set | Source |
|---|---|---|
| Oval (2 per turn) | 11–38 µm, median 14 (upper limits) | paper 3 v3, measures.txt |
| Out-of-round: peak-to-peak radius after centring, includes the oval and scan noise | PV001 51, Vase-5 61, Vase-2 105, Vase-3 111, Vase-1 146 µm (Vase-2 and -3 re-framed, see section 5.8) | machines/review/oor_target.txt |
| Higher lobes (oval also removed) | PV001 48, Vase-5 52 µm | same |
| Same measures on a perfect copy with each scan's own gaps and noise | PV001 42 / 41, Vase-5 17 / 17 µm | same |
| Bore centred on outside | 0.02–0.16 mm (3 vases; below 0.1 mm an upper limit) | paper 3 |
| Outline | smooth; no flank dips (PV001, Vase-5); a machine that leaves a dip or hollow matches on rms only | papers 2, 3 |
| Design ratios | none beat chance (π, φ, simple fractions) | ratios/findings_ratios.md |
| Scanner floor for oval at jar size | ~6–15 µm (best machined vessels; an upper limit) | paper 1 §3.7 |

Peak-to-peak values do not add: removing a 22 µm oval from PV001 lowers its 51 µm peak-to-peak only to 48 µm, because the peak is set by short, sharp lobes, not by the oval. The perfect-copy row shows how much of each value is the scan itself: almost all of PV001's (42 of 51 µm), but only about a third of Vase-5's (17 of 61 µm). So Vase-5 has about 40 µm of real higher-lobe out-of-round; PV001's cannot be told from its scan noise. The ladder's numbers in section 4 contain no scan noise. The scanner-floor rows also matter. Below about 10 µm the scans cannot tell machines apart. And because no special ratios were found, a machine does not need to "know" π or φ: it only needs to copy a smooth curve.

![Fig. 1](fig4/fig0_target.png)

*Fig. 1. The target: PV001's outline, and its oval (2-lobe roundness error) along the body, with the median oval drawn exaggerated. Each height is median-filtered over angle and fitted with an off-centre plus oval.*

**Uncertainty in the target.** The UnchartedX set is the most precise subset of what has been scanned, privately held and of unrecorded find history, so it is not a representative sample. Paper 1 measured the floor: reference balls on two scanners read 2–8 µm oval and oval size repeats between captures to 10–30 µm and broad features such as the handle dip to 1–20 µm. Ovals of 11–38 µm are therefore at the edge of what the scans can show; lobes and ripple below that are not used as evidence. Fit errors are reported for the outline shape, which is many millimetres high and well above the floor. Throughout, "reaches the UnchartedX numbers" means "is consistent with them given this floor". Details are in section 5.8.

## 3. Methods
**Data.** Outlines (radius against height, the oval removed) of PV001 ("Vase"), Vase-1, Vase-2, Vase-3 and Vase-5, from paper 3's pipeline (`docs/wholeprofile/`). Petrie UC5408A is used as a contrast for the roundness ladder.

**Roundness simulations** (`docs/machines/machines.py`, `docs/analog/machine_error_sims.py`, `docs/analog/lap_sim.py`). A blank is cut by a tool on a guide at N index stops per turn, with modelled pivot play, index error, tool-reach error and lapping. The result is measured the same way as the scans.

**Outline fits.** Each outline-storing machine is written as a model with its physical settings (bar lengths, peg positions, disc throws, strip stiffness). The settings are fitted to the scan by least squares, and scored by normal distance to the outline (rms and max, µm). Where a machine needs no fitting (batten), pegs are placed straight from the outline.

**Ranking rule** (for the ladder in section 5). Machines that use up no parts rank higher; then less work for about the same error; then less thought to set up, as a tie-break. The rule is a judgement, so every score is given in its own column for readers to re-rank.

## 4. Roundness: the first ladder
From `docs/machines/DESIGNS.md` and `machines.txt`. Out-of-round is the same measure as in section 2: peak-to-peak radius after removing the centre offset, so it includes the oval. M4's 37 µm is inside the cleanest scans' 51–61 µm, which include scan noise; M5's 20–31 µm is finer than the scans can check.

| | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| Pivot | wooden peg | worn-in stone pivot | same | same | better worn-in pivot |
| Stops per turn | 36 | 120 | 360-hole plate | 360 | 360 |
| Tool guide | hand template | template on a guide | guided slide | guided slide | slide + 1:5 pantograph |
| Finishing | none | none | none | rotary lap, 20 µm grit | lap, 5 µm grit |
| Oval (µm) | 392 | 149 | 33 | **26** | 8–24 |
| Out-of-round (µm) | 930 | 378 | 129 | **37** | 20–31 |
| Profile (µm) | 61 | 29 | 15 | **15** | 4 |
| Matches | rough Petrie | **Petrie** | between | **UnchartedX** | finer than the cleanest scans |

What each step adds:
- **More stops** shrink the facets: 150 stops leave 11 µm on a 50 mm radius, 360 leave 2 µm. A 360-hole plate can be stepped out with dividers and corrected by trial (not constructed exactly), and index error up to 0.2° barely matters (section 5.8).
- **A worn-in stone pivot** reduces play by being used: pivot and socket lap each other.
- **A guided slide** stops the tool's reach varying between stops. This is the largest single gain.
- **The rotary lap** takes the work to UnchartedX level (out-of-round 129 → 37 µm). In the simulation its limit is set by the lap and the grit, not by the machine; in practice lap stiffness, pressure, how the grit beds in and the stone itself also matter.
- **The remaining oval is the pivot's wobble copied into the work** (30 µm in → 26 µm out; 10 µm in → 8 µm out). This accounts for Vase-5's oval, which keeps one direction up the body. PV001's oval turns about 80° and is not explained by a fixed pivot wobble; it lies within scan repeatability (section 5.8).

![Fig. 2](fig4/fig1_roundness_ladder.png)

*Fig. 2. Roundness ladder (simulated): oval and out-of-round at each step. The band shows the UnchartedX oval range (11–38 µm, paper 3); the dashed line shows the Petrie median oval (285 µm, all scans pooled; 375 µm per Keyence object in paper 3 v3).*

![Fig. 3](fig4/fig1b_wobble_oval.png)

*Fig. 3. Pivot wobble becomes the jar's oval. Simulated M4 (index plate, guided slide, 20 µm lap) with the pivot's 2-per-turn wobble varied; bars show the range over 3 runs. Below about 10 µm, other errors set a floor of about 7 µm.*

## 5. Outline: the second ladder
### 5.1 What shape are the outlines?
A chain of smoothly joined circular arcs fits every outline to 5–20 µm with about 15 arcs (about 30–35 numbers: a start point and direction, then a radius and a length for each arc, since smooth joins fix the rest). A sum of sine waves (harmonic-synthesiser style) leaves 40–240 µm (`docs/analog/findings_profiles.md`). This holds for modern, Petrie and UnchartedX vessels alike, so it describes smooth outlines in general, not one method. It does mean that machines which build curves from arcs, or follow a bent strip, suit the task, and wave-summing machines do not.

![Fig. 4](fig4/fig5b_arcs_vs_waves.png)

*Fig. 4. Fit error against number of settings for five vessels (PV001, Vase-1, Vase-5, ME2, ME4): a chain of smoothly joined arcs against a sum of cosine waves.*

### 5.2 The machines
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

![Fig. 5](fig4/fig2_batten.png)

*Fig. 5. P5: a batten sprung through pegs on a 4× drawing, with corner blocks for the tight bends, driving the tool through a 4:1 pantograph. The handle is finished by hand.*

![Fig. 6](fig4/fig3_peg_board.png)

*Fig. 6. P4 peg board: cam discs, each adding one raised-cosine step to the tool's reach, timed by the board as it moves with the tool's height.*

![Fig. 7](fig4/fig4_arc_knob.png)

*Fig. 7. P6b arc knobs: 8–10 arms on fixed pivots, each set by three number knobs (pivot across, pivot up, arm length). Height stops hand the tool from arm to arm.*

Figs. 5–7 are simplified from the full drawings (`machines/designs/simplify.py`); full drawings of all machines are in `docs/machines/designs/`; animations are alongside each machine's findings.

![Fig. 8](fig4/fig2b_fits.png)

*Fig. 8. Three machines against the Vase-5 scan (body, handles excluded). Left: outlines, which overlap at this scale. Right: machine minus scan along the height. P4 discs: 12-disc fit; P5 batten: 34 pegs and 2 blocks; P6b arc knobs: 8 arms. The shaded band is the scanner floor. The batten's spike to about −180 µm at the foot is where the strip meets a corner block; it is a hollow, so a finishing lap cannot remove it (section 5.8). It is the largest single error of any machine here.*

### 5.3 The batten with corner blocks
The batten is the boat-builder's and draughtsman's tool: a thin strip held against pegs takes the smoothest curve through them. Pegs placed on a 4× drawing of the outline, about every 4 mm, are enough. Tight bends at neck, lip and foot (radii 0.5–1 mm) are beyond any strip that can be made, so carved corner blocks — single arcs — take them, and the strip runs onto each block tangentially.

| Vessel | rms / max (µm) | Blocks |
|---|---|---|
| PV001 | 20 / 161 | 4 |
| Vase-1 | 40 / 120 | 5 |
| Vase-2 | 22 / 120 | 4 |
| Vase-3 | 27 / 125 | 2 |
| Vase-5 | 30 / 188 | 2 |

The strip must bend to a 5 mm radius at full size, which on a 4:1 pantograph means about 0.3 mm of seasoned wood or 0.12 mm of bronze. Peg placement error of 0.1 mm on the board becomes about 25 µm on the jar. The worst points sit at strip/block joins, where slope is continuous but curvature jumps; a short finishing pass removes them. (`docs/machines/batten/`.)

### 5.4 Automatic machines: cam discs
Round discs, each turned half a turn (or a full turn, "over the top") by a run of pegs in a moving board, push stacked slides whose sum sets the tool. With height tied to the board, 12 discs fit Vase-2, -3 and -5 to 12–27 µm rms (Vase-2 and -3 on the re-framed outlines), and 16 discs fit Vase-1 to 38 µm; PV001's sideways lip defeats a single pass. Tolerances of ±0.05 mm on peg starts and ±2° on the detents give about 24 µm. The catch is programming: the settings come from a fit, and a rule that needs no calculation takes 5–10 times as many discs. (`docs/machines/cams/FINDINGS.md`.)

### 5.4a Losses from settings to stone
The disc machine was then simulated with the losses a real machine would have (`docs/machines/cams/loss_chain.py`):
- backlash;
- give in the frame, following the depth of cut;
- tool wear;
- stick-slip in the follower;
- heat drift;
- polishing afterwards.

Losses that are the same on every run (backlash, most frame give, the average effect of wear) are removed when the operator re-tunes after a test cut. The losses that remain decide the result.

With a realistic budget (backlash 20 µm, give 20 µm per mm of cut, wear 50 µm per job, stick-slip 5 µm, heat 10 µm), the machine leaves about 13 µm of shape error that cannot be tuned out. Its bumps round the circumference are 0.028 mm, matching PV001 (0.03 mm). A rough budget gives 0.10 mm, or 0.05 mm after polishing, and does not match.

In simulation the machine stays inside the scan only if tool wear is held below about 60–100 µm per job and stick-slip below about 8 µm (the one-at-a-time sensitivity table is in section 5.8). That means frequent sharpening, a hard tool, or light finishing passes. Backlash on a one-way feed does not matter, and frame give matters only above about 50 µm per mm of cut. These budgets are assumptions, not measured values for stone.

![Fig. 9](fig4/fig6_loss_chain.png)

*Fig. 9. The full loss chain on three machines: median bumps round the jar under realistic and rough losses, against the PV001 scan (0.03 mm).*

The same losses were applied to the batten and arc-knob machines (`docs/machines/loss_chain_all.py`), together with the effects special to each:
- for the batten, the bent strip creeping during the job;
- for the arc knobs, a fresh hand-over error at each arc join on every run.

With the realistic budget, all three machines give round-the-jar bumps of 0.025-0.029 mm. Neither special effect changes the result much: the batten's creep was harmless up to 100 µm, and hand-over errors up to 50 µm add at most 7 µm of shape error.

The limit is therefore set by the cutting stage, mainly tool wear, and not by how the outline is stored. The batten is slightly better, because its 4:1 pantograph divides play and jitter by four.

### 5.5 Arc knobs: settings as numbers
The outlines are well described by 8–10 arcs. In P6b each arc is an arm on its own pivot, set by three knobs (pivot across, pivot up, arm length) on cross-slides with scales, laid out on a 4:1 board so that board errors reach the jar divided by 4. A height rod hands the tool from arm to arm. Because every arc is placed from its own pivot, setting errors stay local:

| Vessel | Arms (knobs) | Ideal | Board errors 0.1 mm | 0.2 mm |
|---|---|---|---|---|
| PV001 | 10 (30) | 68 | 77 | 97 |
| Vase-2 | 8 (24) | 47 | 58 | 83 |
| Vase-3 | 8 (24) | 64 | 73 | 93 |
| Vase-5 | 8 (24) | 24 | 41 | 70 |

(rms µm on the jar.) A first design that built the curve by adding up turning (a steered trolley, settings as steering angle and distance) failed: small errors accumulated to 0.2–1.3 mm. The lesson for any analogue curve machine is to place each piece from a fixed reference. The knobs carry design choices (bulge, shoulder, neck, lip), so no drawing is needed; a straight section is a knob turned to a very large radius. (`docs/machines/arcknob/`, `docs/machines/knobs/`.)

### 5.6 Also tried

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

### 5.7 Do the arcs show how the outline was made?
The outlines fit well as chains of circular arcs, but so do the handmade and Petrie vessels (5.1). A good arc fit does not on its own point to any method. We therefore scored every outline three ways:
- curvature step-likeness: whether the curvature jumps between levels, as arcs joined end to end would make it;
- ripple: the rms left after a smooth fit with knots every 4 mm;
- strength of any regular period: wavelengths 0.5 to 4 mm, measured against the median power in that band, where noise alone scores 5 to 10.

The same scores were applied to synthetic controls built on the PV001 shape (Table 5.7; `docs/analog/fingerprint.py`).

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

Vase-2 and Vase-3 were first measured with the standard axis set-up, which fails on these two squat vases (paper 1, section 3.5); an earlier draft read the resulting 0.5–0.7 mm bumps as roughness, and that reading is withdrawn. Re-measured in a correct frame (Vase-2: its own scan frame with the axis refined through the slice centres, `machines/review/reframe.py`; Vase-3: the bowl set-up's tilt search, about 2° off the scan frame), Vase-2 has ripple 6.1 µm and median bump 0.08 mm and Vase-3 ripple 8.4 µm and median bump 0.14 mm: close to the clean pair, rougher than it but smoother than Vase-1. Vase-3's worst bumps (several mm) are chips, not shape. Neither shows a regular period (24.8 and 19.1, at noise level).

Also left out:
- Vase-1, whose raised ribs repeat at a regular spacing and so give a strong period;
- Vase-2B and Vase-3B, which are not second captures but bowl set-up runs of the same scans (Vase-2B a failed one).

Scores and method: `docs/analog/fingerprint_masked.py`.

![Fig. 10](fig4/fig5_fingerprints.png)

*Fig. 10. Method fingerprints. Synthetic controls on the PV001 shape (grey), clean UnchartedX scans with the lip and base cropped (blue), and the medians of the scan groups (dark). The shaded band marks the period strength that noise alone gives.*

### 5.8 Checks asked for in review
Scripts and outputs are in `machines/review/`.

**Settings found by hand** (`hand_setup.txt`). We set each machine with only a drawing, a ruler and dividers.
- Discs, rule "throw = rise of the drawing over one disc spacing": 140–390 µm rms on PV001 after one trial cut, and 0.3–4 mm on the other vessels, because small reading errors add up along the outline. Discs need computed settings.
- Arc knobs, each arm set by drawing a circle through three points of the drawing: 59–153 µm rms with 14–20 arms (max 266–853 µm), against 24–68 µm for computer-fitted arms. The limit is where the joins fall, not reading error.
- The batten, templates, radius bars and the pantograph tracer (which copies a template) are set straight from the drawing, so only they are computer-free end to end. Of these, only the batten was scored on all five vessels.

**Number of settings** (`dof_check.txt`). The disc, batten and arc-knob fits use 24–40 numbers. An evenly knotted cubic spline with the same 24–40 numbers reaches only 145–390 µm rms on the same outlines, against 12–31 µm for the machines on Vase-5. So the good fits are not just a matter of enough free numbers: arcs placed where the outline turns suit these outlines far better. None of the methods predicts a removed band of a lip or foot, so the fits describe the outlines; they do not single out a machine.

**How much loss is allowed** (`loss_sensitivity.txt`, disc machine, one loss changed at a time, the others at the realistic mix). The round-the-jar bump passes PV001's measured 0.03 mm when frame give passes about 50 µm per mm of cut, tool wear about 60–100 µm per job, or stick-slip about 8 µm. It passes Vase-5's 0.05 mm at about 180 µm/mm, 120 µm and 18 µm. Backlash on a one-way feed and slow heat drift do not change the bump; they shift the whole outline and are removed by re-setting. So the claim rests on a stiff frame, a slow-wearing tool (or one corrected between jobs) and smooth slides.

**Does the oval keep one direction?** (`oval_phase.txt`; R = 1 means the same direction at every height). Oval sizes here are peak-to-peak (twice the 2-per-turn amplitude) after a 5-step median filter, so they run about twice the values in paper 3 and are not the target numbers in section 2. Vase-5 oval 28 µm, R 0.81, turning 29° from the lower to the upper half; Vase-1 79 µm, R 0.78; machine-made modern vessels median 57 µm, R 0.91; PV001 22 µm, R 0.07, turning about 81°. Pivot wobble copied into the work gives one direction, so it fits Vase-5 and the modern vessels but not PV001. PV001's oval is close to the noise floor (synthetic test shapes give 6 µm ovals of random direction, R 0.40), or it was re-mounted between stages. Re-framed, Vase-2 has oval 50 µm, R 0.75, turning 11°, which fits pivot wobble; Vase-3 has oval 29 µm, R 1.00, turning 15°, which also fits. (Earlier values of 0.9–1.2 mm came from the failed axis fit. Vase-3's oval depends on the axis: refined from the scan frame without the 2° tilt it reads 60 µm with a mixed direction, so the tilt-searched frame, the roundest, is used.)

**Which target features are above the scanner floor.** Paper 1 found reference balls on two scanners measure 2–8 µm oval, oval size repeats between independent captures to 10–30 µm, and broad features such as the handle dip to 1–20 µm. So the shape of the outline (fits of 12–40 µm against features many millimetres high) is well above the floor, but ovals of 11–38 µm are at the edge of capture repeatability. PV001's 22 µm oval and its direction are inside it and are not used as evidence; Vase-5's steady direction is the firmer result.

**A hand-divided index plate** (`index_gaps.txt`). 360 holes stepped round a 150 mm plate with dividers, each step off by 0.01–0.1 mm, the closing gap then shared out evenly. The worst neighbour gap is 0.01–0.14°, which adds only 0.3–4 µm to the scallop between passes on a 60 mm jar, and the scallop is lapped off. Errors in position only turn the pattern round the jar. So the plate need not be exact.

**Finishing the batten's worst joins** (`batten_finish.txt`). A hand lap 2–20 mm long, which can only remove stone, takes Vase-5's batten outline from 29 to 20–28 µm rms; the largest error (a 150–180 µm hollow near a corner block) stays, because a lap cannot fill a hollow. A batten outline should be cut slightly proud and lapped down.

**The batten without a pantograph** (`batten_full_size.txt`). Strip, pegs and blocks at full size, copied 1:1 by a follower on a slide. A strip that bends to radius R needs a thickness of about 2 × strain limit × R: with 0.8% for green wood or split cane and 0.3% for work-hardened copper, R = 15 mm needs 0.24 mm wood or 0.09 mm copper, and R = 40 mm needs 0.64 mm wood or 0.24 mm copper. Tighter bends go to corner blocks.

| Strip limit | PV001 | Vase-1 | Vase-2 | Vase-3 | Vase-5 | Corner blocks |
|---|---|---|---|---|---|---|
| R 15 mm (0.24 mm wood) | 54–68 | 29–39 | 37–54 | 41–58 | 20–47 | 4–40 |
| R 40 mm (0.64 mm wood) | 69–79 | 29–32 | 43–48 | 71–74 | 18–32 | 7–60 |

µm rms, from exact pegs to pegs set ±0.05 mm off the line; maxima are 77–394 µm, again at the joins. The loss chain hardly changes: play and stick-slip undivided give 12.2 µm left and a 0.027 mm bump, against 11.2 µm and 0.024 mm through the pantograph. So the pantograph is not needed for four of the five vases. PV001, whose lip and foot need tighter bends, loses most (54–68 against 20 µm), and needs either a thinner strip or many more blocks. Thin wood veneer and hammered copper sheet are both known from Old Kingdom Egypt, but strips this thin and even are not attested.

**Historical standing of each part.**

| Part | Can be made with Bronze Age tools? | Known from antiquity? |
|---|---|---|
| stone pivot worn in, lap with abrasive | yes | yes: drills, querns, bead-making |
| index plate, 360 stops | yes, by dividers and trial; not exact | divided circles later (Greek); none this fine known in Egypt |
| guided slide, templates, radius bars | yes | templates and setting-out lines yes |
| pantograph 4:1 | yes (wood, pins) | no: 17th century AD; not needed for four of the five vases (above) |
| sprung strip (batten) through pegs | yes (wood or copper strip) | shipwrights' battens, date uncertain |
| cam discs, peg board | yes | cams: Hellenistic (Hero); no peg-board machine known |
| arc knobs on fixed pivots | yes | no direct analogue |

So every part could be made with hand tools, but several are later analogies, not attested Egyptian devices.

## 6. Setting the machines without a computer
The batten, radius bars and templates take their settings straight from a drawing. The cam-disc, wrapping-band and rolling-bar machines do not: we found their settings by least-squares fitting on a computer. An ancient maker would need another way. Possible routes, none yet tried in practice (see section 8.3):
- **Two machines, as with tides.** Kelvin's tide work used one machine to *analyse* records into components (the harmonic analyser, an integrator) and another to *predict* (the tide predictor, a summing machine). Here an analysing device would trace a master drawing and output disc settings, and the disc machine would then cut the jar.
- **Windowed moment analyser (suggested by review).** A stylus follows the master drawing; over each window a planimeter or disc-and-wheel integrator (Amsler 1856; Thomson 1876) reads the area, first moment and second moment of the change in radius. Those give each disc's throw, start and width directly. A harmonic analyser on its own would give the wrong parameters, because the discs are local steps, not sine waves.
- **Arc-first, then a table.** Find arc centres and radii on the drawing by compass (the outlines are arc chains), then pick disc settings for each arc from a pre-made table or set of standard cams.
- **Local differences.** A stylus traces the drawing and a pair of dividers reads the change in radius over each window; each reading sets one disc. This needs no maths but 5–10× the discs (section 5.4).
- **Trial and correction.** Cut a test piece, compare it with a template with feelers, shift the peg runs, repeat. The machine and template together do a physical least-squares fit.
- **Integrating devices.** Disc-and-wheel integrators (Thomson 1876) and planimeters measure areas and moments mechanically, which is enough to place a step of the right size and width.

## 7. Handles and other features
The handles are not part of the machine claim. Handle dips, rounded edges and uneven sides (papers 2, 3) point to separate handwork after the body was shaped. A second peg lane can reproduce the Vase-5 lug (36 µm rms, 7 blocks) as a demonstration, but we do not claim it was done that way. Vase-1's ribs sit on an axis tilted ~0.45° from the body, which also points to a separate set-up.

## 8. Discussion

### 8.1 What the results show, and what they do not
The claim is about whether such a machine is sufficient: a simulation shows the vessels' measured precision is within reach of special-purpose analogue mechanisms built from parts of ancient type. It is not a claim that this is how they were made. Three separate results support it:
1. The roundness ladder reaches the UnchartedX figures with a worn-in pivot, an index plate and a lap (section 4).
2. Several ways of storing an outline (batten, cam discs, arc knobs) reproduce the measured outlines to within 12-40 µm rms, above the scanner floor (6–15 µm) but within capture repeatability (10–30 µm), so differences of a few µm between machines are not significant.
3. A full error chain from settings to stone, with backlash, frame give, tool wear, follower stick-slip, heat drift and polishing, still gives round-the-jar bumps of 0.025-0.029 mm. That matches PV001 (0.03 mm), with an assumed tool wear of 50 µm per job; the result holds up to about 60–100 µm (section 5.8).

None of this shows who made the vessels, when, or with what. The work also asks what the vessels themselves indicate about method (section 5.7). The clean scans have the ripple of a smooth continuous generator, about 3 µm. They show neither the faceting of handwork nor the regular stepover of 1970s-80s CNC. Polishing could remove either signature, so the test favours no method strongly.

### 8.2 Computation
Several of the machines do compute: the pantograph multiplies, the cam discs add cosine steps, and the batten solves a spline problem physically. The question was never whether computation was involved. It was whether a stored-program, Turing-complete controller was needed, and on the evidence here it was not. A machine with fixed settings computes one class of shapes. Changing the settings changes the shape, but nothing in the machine executes a program.

### 8.3 Where the settings come from
This is the weakest link. The cam-disc and arc-knob settings were found by computer fitting. Section 6 gives routes without a computer:
- arc-first layout with compass and template;
- slope differencing with a ruler (section 5.4);
- a windowed moment analyser of the tide-predictor kind;
- trial cuts with correction.

None of them has been carried out. The batten avoids the problem, because its pegs are read straight off a drawing, and it is the strongest candidate for that reason.

The fair test is to derive settings by one of these routes from a drawing alone, then score the result against the scan.

### 8.4 The losses that matter
- Removed by re-tuning after a test cut: backlash and most frame give, because they are the same on every run.
- Not removable, and therefore the real limit: tool wear (it makes each angle cut slightly proud of the last), follower stick-slip and heat drift.
- The batten is slightly better than the other machines, because its 4:1 pantograph divides play and jitter by four.
- The machine type matters less than the cutting stage. Any machine of this class needs a hard, frequently dressed tool and light finishing passes.
- Precision of this kind comes from stiffness, wear-in, many small steps, fine abrasive and time, not from computation.

### 8.5 Objections and how to test them
| Objection | Test |
|---|---|
| No physical rig | Build the batten and pantograph with a lap. Cut plaster, then soft stone, and scan the result. |
| Settings fitted by computer | Derive settings from a drawing by a section 6 route and re-score. |
| Overfitting | Count the settings. Count the settings and compare with an equal-size spline (done, section 5.8). Each vessel needs its own settings, so predicting one vessel from the others does not apply; predicting held-out bands of one outline fails for every method. |
| Scan provenance and metrology | Use paper 1's limits. Nothing below about 10 µm is claimed. |
| Plausibility of the parts | Make and measure a 360-hole index plate and a worn-in stone pivot. |
| The oval need not come from pivot wobble | Alternatives: eccentric chuck, oval master, blank centring, lap kinematics, scan-axis error. Bump direction against handle position might separate them. |

### 8.6 What is missing
- **Archaeological evidence.** We have not compared the machines with the record of Egyptian stone-vessel making: workshop debris, unfinished vessels, drill cores, tool marks and the order of work (Stocks 2003). Each machine would leave its own traces: index-stop facets under the polish (a regular 1° pattern round the jar), a constant tool radius at every corner, or vertical tool tracks of one fixed width. None of these has been looked for in excavated material. Until it is, the machines are shown to be possible, not to match how Egyptian vessels are known to have been made.
- **Provenance of the target.** The UnchartedX scans were downloaded under terms that allowed research use; the vessels are privately held, cannot be examined independently, and their find history is not recorded. The set is the most precise subset scanned so far, not a sample.
- **Statistics.** Five vessels. The machine fits for Vase-2 and Vase-3 used outlines cut along the failed axis, which differ from the re-framed outlines by about 0.2 mm rms. Refitting the full-size batten to the body of the re-framed outlines gives 15 and 22 µm rms, against 11 and 19 µm on the old ones (`machines/review/outline_frame_check.txt`), so the fit errors hold; the absolute shapes in the old outlines are slightly wrong. The disc and arc-knob fits were repeated on the re-framed outlines (`machines/review/refit_v23_arcknob_*.txt`, `machines/cams/over_top_fit_Vase-2r.txt`, `-3r.txt`): 12 discs give 27 / 198 and 15 / 86 µm (rms / max; old outlines 24 / 151 and 17 / 121), and 8 arc knobs give 47 / 208 and 64 / 488 µm (old 48 / 170 and 58 / 259). The tables use the new values. The Vase-3 arc-knob worst point (488 µm) is at the lip: every point over 150 µm lies in the top 8 mm (z 68 to 76 mm), and two of the eight arms collapse into one there, so the lip's flare is left to a single arm. Below the lip the same fit gives 40 µm rms, 122 µm max (`machines/review/locate_v3_max.txt`). With a ninth arm (27 knobs) Vase-3 gives 47 / 313 µm ideal and 59 µm rms with 0.1 mm board errors (`refit_v23_arcknob_Vase-3_9arms.txt`), level with Vase-2; the worst point stays at the rim. No confidence intervals are given on the fits; machine-to-machine differences below the 10–30 µm capture repeatability should not be read as rankings.
- **Roundness ladder:** trued and charged laps (coarse then fine), steady rests, and internal laps or hones for the bore. A continuous-rotation lathe would remove facets, but it conflicts with the vertical-working assumption we started from.
- **Outline ladder:** a copying lathe with a 1:1 master (Blanchard, patented 1820), an ellipsograph, a radius-turning arm, and exact-arc linkages (Peaucellier). For arbitrary arc chains none of these looks likely to beat the batten, and the four-bar linkage tested worse than every outline machine except the steered trolley.
- **Ranking:** the ladder order weights consumables, then work, then thought. The scores are given so readers can re-weight them.
- **Handles:** left out, because the scans show they were finished separately (section 7).
- **Vase-2 and Vase-3:** re-framed, both read close to the clean pair (ripple 6 and 8 µm); neither shows a regular period.

### 8.7 What would falsify the claim
- A feature no machine in the ladders can make, such as a sharp undercut on axis.
- Errors below the grit limit of the lap.
- Round-the-jar residuals with a regular stepover or chord period too strong for polishing to have removed.
- A physical rig that cannot reach 0.03 mm round-the-jar bumps with the tool-wear control described here.

## 9. Conclusion
A digital controller is not needed to reach the precision measured on the best UnchartedX vessels. In simulation, a worn-in pivot, an index plate and a lap give the roundness. A sprung strip through pegs, with corner blocks and a 4:1 pantograph, gives the outline to 20-40 µm, with settings read off a drawing.

When realistic losses are included, the limit is set by tool wear at the cutter, not by how the outline is stored. The vessels' own surfaces show nothing that requires CNC, and nothing that requires handwork either. What a craftsman would have needed are stiffness, patience, a well-kept tool and a few mechanical ideas known from antiquity onward, not a computer.

The next step is a physical rig.

## Data and code
All machine scripts and results: [vessel-machines](https://github.com/verax-antiquity/vessel-machines) , release v1.0.0, [doi:10.5281/zenodo.25481209](https://doi.org/10.5281/zenodo.25481209) (all versions: [10.5281/zenodo.25481208](https://doi.org/10.5281/zenodo.25481208)). The measurements it builds on: [stone-vessel-metrology](https://github.com/verax-antiquity/stone-vessel-metrology), [doi:10.5281/zenodo.25421296](https://doi.org/10.5281/zenodo.25421296).

## References

**This series**
- Tyrie, C. J. (2026). What can public 3D scans of ancient stone vessels measure? Scanner limits, artefacts and tests. Preprint, part 1. Zenodo. https://doi.org/10.5281/zenodo.25420446
- Tyrie, C. J. (2026). Vertical working on Egyptian predynastic stone jars: shape evidence from 3D scans of the Petrie Museum collection. Preprint, part 2. Zenodo. https://doi.org/10.5281/zenodo.25420454
- Tyrie, C. J. (2026). A shape comparison of excavated Egyptian predynastic jars (Petrie Museum) and privately held "UnchartedX" stone vases. Preprint, part 3. Zenodo. https://doi.org/10.5281/zenodo.25420457

**Precision and analogue computation**
- Moore, W. R. (1970). *Foundations of Mechanical Accuracy*. Moore Special Tool Company.
- Evans, C. (1989). *Precision Engineering: An Evolutionary View*. Cranfield Press.
- Amsler, J. (1856). Über die mechanische Bestimmung des Flächeninhaltes, der statischen Momente und der Trägheitsmomente ebener Figuren. *Vierteljahrsschrift der Naturforschenden Gesellschaft in Schaffhausen*.
- Thomson, J. (1876). An integrating machine having a new kinematic principle. *Proceedings of the Royal Society of London* 24, 262–265.
- Thomson, W. (1881). The tide gauge, tidal harmonic analyser, and tide predicter. *Minutes of Proceedings of the Institution of Civil Engineers* 65, 2–25.
- Michelson, A. A. & Stratton, S. W. (1898). A new harmonic analyzer. *American Journal of Science* 5, 1–13.
- Freeth, T. et al. (2006). Decoding the ancient Greek astronomical calculator known as the Antikythera Mechanism. *Nature* 444, 587–591.
- Holtzapffel, J. J. (1884). *Hand or Simple Turning: Principles and Practice* (Turning and Mechanical Manipulation, vol. 4). Holtzapffel & Co.
- Blanchard, T. (patented 1820). Lathe for turning irregular forms (the copying lathe). United States patent.
- ISO 6983-1 (1982). Numerical control of machines: program format and definition of address words (G-code, including G01 linear and G02/G03 circular interpolation).

**Egyptian stone vessels**
- Stocks, D. A. (2003). *Experiments in Egyptian Archaeology: Stoneworking Technology in Ancient Egypt*. Routledge.
- Fomitchev-Zamilov, M. (2025). A metrological method for manufacturing quality assessment and classification of ancient Egyptian stone vessels. *npj Heritage Science*. https://doi.org/10.1038/s40494-025-02196-7
- Zhang, Z. (2026). Form error scales with size in predynastic Egyptian stone vessels but not in lathe-turned vessels (v2). Zenodo. https://doi.org/10.5281/zenodo.24777603
- ArcSci (2025). PV001 analysis report, v01.20. https://arcsci.org/pdf/PV001_v01.20.pdf
- Qvist, M. (2023, preface added 2025). Abstractions set in granite. https://unsigned.io/granite-artefact/

**Data (CC BY 4.0 unless stated)**
- ScanCivilization (2026). Petrie-0525: 3D scans of ancient Egyptian stone vessels from the Petrie Museum (Keyence VL-500). Zenodo. https://doi.org/10.5281/zenodo.24487860
- ScanCivilization (2026). Modern Reference: 3D scans of handmade, machined and replica vessels. Zenodo. https://doi.org/10.5281/zenodo.24487885
- ScanCivilization (2026). Manchester: 3D scans of objects and vessels from Manchester Museum. Zenodo. https://doi.org/10.5281/zenodo.24487873
- ScanCivilization (2026). Maximus Energy: 3D scans of ancient Egyptian stone vessels. Zenodo. https://doi.org/10.5281/zenodo.24487877
- "UnchartedX" vase scans (PV001/Vase, Vase-1, -2, -3, -5): made public through UnchartedX (Ben van Kerkwyk), https://www.youtube.com/@UnchartedX; scanned by the Artifact Foundation. Offered open for research use when downloaded; not redistributed.

**Code**
- Tyrie, C. J. (2026). *vessel-machines*. Verax Antiquity. https://github.com/verax-antiquity/vessel-machines (MIT licence). Figures: `papers/fig4/make_figs.py`.
- Tyrie, C. J. (2026). *stone-vessel-metrology*. Verax Antiquity. https://doi.org/10.5281/zenodo.25421296 (MIT licence).
