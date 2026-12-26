# No Turing machine required: a simulated analogue workflow for the most precise ancient Egyptian-style stone vases

*C. J. Tyrie, Verax Antiquity. ORCID [0009-0003-9218-1573](https://orcid.org/0009-0003-9218-1573)*

*Preprint, version 1, December 2026. Part 4; builds on papers 1–3 ([1](https://doi.org/10.5281/zenodo.25420446), [2](https://doi.org/10.5281/zenodo.25420454), [3](https://doi.org/10.5281/zenodo.25420457)). Details and full tables are in the supplement (sections S1–S8).*

## Abstract
Mark Qvist (2023) argued that one of the most precise Egyptian-style stone vases in public 3D scans could not have been designed or made without "a turing machine", that is, a computer. This paper tests that claim, and only that claim. To answer it we do not need to know how the vases were made. We need one workable method that has no computer in it.

We simulated such methods and compared them with scans of five vases (the privately held "UnchartedX" set, of unrecorded find history). Analogue mechanisms are allowed. Nothing was built, so this tests whether the shapes and motions are possible without a computer, not a whole manufacturing process.

**Roundness.** A pivot whose repeating wobble is under about 40 µm, a guide that fixes the tool's distance from the axis, and an abrasive lap give a simulated oval of 27 µm. The vases read 11–38 µm, close to the limit of the scanners. Turning the jar steadily works about as well as turning it in 360 steps.

**Outline.** A thin strip is bent round pegs on a drawing, with carved blocks for tight corners, and traced through a 4:1 pantograph. Checked by eye against the drawing and corrected, it follows all five outlines to 37–44 µm rms, with worst points of 90–115 µm, when the drawn line, pegs and blocks are each about 0.1 mm out on the board. This route has no computer in the cutting or the setting, once a drawing exists. Cam-disc and dial-set machines need no computer while cutting, but we used one to find their settings.

**Handles.** On four of the five vases the wall between the handles is 3–7 times less round than the body, which suggests it was finished separately. This rests on one scan per vase, and an earlier dial-gauge survey found a smaller difference on one of them. The roundness result is for the body only.

So the measured shape does not by itself require a computer. This is a result about sufficiency, in simulation. It does not show that these machines would work in hard stone, or who made the vases, when, or how.

## 1. The question
**The claim being tested.** In "Abstractions Set In Granite" (2023), Qvist analysed the vase PV001 and concluded that only one kind of thing can take a mathematical design and produce the motions that would make it: "The kind of thing, that we refer to as a turing machine." He continued: "no plausible way of representing, operating on, or manufacturing the design of this artefact exists, without having access to one such." His summary was more cautious: a Turing machine "would most likely have been employed". He also argued that scaling the features of the design on "any kind of analogue medium, would introduce errors immediately", which would add up from one step to the next, and that the machine must have been guided by an automated control system that reads the design as input.

In a 2025 preface he withdrew one part of the analysis, a pattern of repeated scaling he had seen in the design (the scaling remark above was about that pattern), and gave his opinion that the vase in its present form is not 5,000 years old. The preface does not discuss the Turing-machine argument. The present author discussed that argument with him at the time, and pointed to analogue computers: Kelvin's tide predictor (1872; Thomson 1881) and the Michelson–Stratton harmonic analyser (1898) compute curves with no program at all.

**What would answer it.** The claim is that no plausible way exists. One counterexample is enough. It does not have to be the method actually used, or be ancient, or be the best method. "Plausible" here means that it could work, not that it is plausible for ancient Egypt; section 8.3 takes that up separately. That is why this paper does not try to identify the maker, and why a computer-controlled machine that could also do the job is no objection.

**What we count as a Turing machine.** Qvist's words are: "A device capable of taking input, holding state, performing operations on held states, according to pre-determined principles, and producing output." He adds that it can be mechanical, and "We call this class of device a computer". So being made of wood and stone is not enough to escape it. We answer this at two levels.
- **By his own wording.** The strip route holds no state that it operates on. The strip has one shape, which does not change while it is used, and nothing in the machine depends on what happened a step earlier. The person turning the jar keeps count of the steps, or does not need to if the jar turns steadily.
- **If the wording is read more widely**, so that a bent strip "computes" its curve or a pantograph "computes" a scaling, then a ruler, a lathe template and a potter's rib are computers too. The claim would then be true of almost any tool, and would say nothing special about these vases.

Some of the other machines here are closer to the line: cam discs add their pushes together, for example. None has a stored program, a memory that decides later steps, or branching. The answer to the claim rests on the strip.

**Two places a computer could hide.** One is while cutting. The other is earlier, in working out the settings. We report them separately, because a machine can pass the first and fail the second.

**Two further points.** His argument also covers the design: he sees π and the golden ratio in it. A ratio is not evidence of a computer, since compass and ruler can set out close approximations of both, and our own test on 42 jars found no such ratios beyond chance, though it cannot rule them out for one vase (paper 3). And we began with the idea that the jars were cut by vertical passes and turned a step between passes (paper 2). The scans turned out to favour full turns for the body (section 7), so section 4 tests both.

## 2. The target

| Feature | UnchartedX set | Source |
|---|---|---|
| Oval (2 per turn), all five vases | 11–38 µm, median 14 (upper limits) | paper 3 |
| Out-of-round, peak to peak, includes oval and scan noise | PV001 51, Vase-5 61, Vase-2 105, Vase-3 111, Vase-1 146 µm | this paper (S1) |
| Same, on a perfect copy with the scan's own gaps and noise | PV001 42, Vase-5 17 µm | same |
| Bore centred on the outside | 0.02–0.16 mm (3 vases) | paper 3 |
| Outline | smooth curve | papers 2, 3 |
| Lowest oval the scanners can show at this size | about 6–15 µm | paper 1 |

The scans set the limits of the test. Oval size repeats between separate captures only to 10–30 µm (paper 1), so ovals of 11–38 µm are at the edge of what can be seen, and almost all of PV001's out-of-round could be scan noise. "Reaches the UnchartedX numbers" therefore means "is consistent with them". The set is also the most precise subset scanned so far, not a sample. The outline is on firmer ground: its features are many millimetres high. More in S1.

![Fig. 1](fig4/fig0_target.png)

*Fig. 1. The target: PV001's outline, and its oval along the body, with its median oval drawn exaggerated. The 22 µm here is for PV001 alone, peak to peak over heights; the table's median of 14 µm is over the five vases, with paper 3's measure, which reads about half as large (S1).*

## 3. Methods
**Data.** Outlines (radius against height) of PV001, Vase-1, Vase-2, Vase-3 and Vase-5, from paper 3's pipeline. Vase-2 and Vase-3 are measured in a corrected frame, because the standard axis set-up fails on these two squat vases (S8).

**Roundness.** Each simulated machine cuts a blank with errors in the pivot, the tool's reach, the index stops and the template, and may then lap it. The result is measured the same way as the scans. The error sizes are assumptions. Values are medians of nine runs, with ranges.

**Outline.** Each machine is written as a model with its physical settings. The settings are either fitted to the scan by least squares or, for the strip, read from the outline as if from a drawing. The score is the distance from the scan, square to the curve (rms and worst point).

Script and result files named in the paper are in the [vessel-machines](https://github.com/verax-antiquity/vessel-machines) repository, mostly in `machines/review/`.

## 4. Roundness

| | M1 | M2 | M3 | M4 | M5 |
|---|---|---|---|---|---|
| Pivot | wooden peg | worn-in stone | rounder stone | same as M3 | same or better |
| Stops per turn | 36 | 120 | 360-hole plate | 360 | 360 |
| Tool guide | hand template | template on a guide | guided slide | guided slide | slide, 1:5 pantograph |
| Finishing | none | none | none | lap, 20 µm grit | lap, 5 µm grit |
| Oval (µm) | 364 (230–413) | 149 (100–181) | 36 (29–49) | **27** (26–39) | 9–29 |
| Out-of-round (µm) | 1058 (925–1145) | 378 (347–453) | 130 (115–150) | **37** (33–46) | 20–37 |
| **Turned steadily, same errors, no lap:** oval | 313 | 153 | 33 | – | – |
| out-of-round | 381–570 | 177–244 | 44–75 | – | – |
| Comparable to | rough Petrie jars | typical Petrie jars | between | **UnchartedX** | finer than the scans can check |

M4's 37 µm contains no scan noise; the cleanest scans' 51–61 µm do.

![Fig. 2](fig4/fig1_roundness_ladder.png)

*Fig. 2. Roundness of the stepped machines (simulated). The blue band is the UnchartedX oval range; the grey band is the out-of-round of the two cleanest scans, which includes scan noise (a perfect copy reads 42 µm on PV001's scan and 17 µm on Vase-5's). The dashed line is the median oval of the excavated Petrie jars.*

**The pivot matters most.** Random looseness averages out over many strokes. Wobble that repeats every turn does not, because the work turns on the same pivot and copies it: 30 µm in gives 27 µm out, and lapping does not remove it (Fig. 3). To stay inside 38 µm the repeating wobble must be under about 40 µm. A wooden peg (300 µm assumed) leaves an oval near 300 µm however long the jar is lapped (`wooden_peg.txt`). Stone worn in stone is a simple way to get a round pivot, but not the only one.

**Steady turning works as well as steps.** With the same errors, a tool that takes a full turn at each height leaves the same oval, because the pivot sets it, and a lower out-of-round than stepping, because nothing jumps between stops (`turning_sim.txt`, S6). After lapping, the two cannot be told apart (44 against 37 µm, with overlapping ranges). So the index plate is not essential. We have not modelled tool force or chatter, or whether a hand-fed tool could turn hard stone this way.

**The lap** removes the ridges and the random errors. It turns in full circles, so on a jar with handles it can only be used above and below them.

**What this does not explain.** Pivot wobble should give an oval that points the same way all the way up. Vase-1, Vase-2, Vase-3 and Vase-5 fit that. PV001's oval turns by about 80°, but at 22 µm it is too close to the noise to use as evidence (S1).

![Fig. 3](fig4/fig1b_wobble_oval.png)

*Fig. 3. Pivot wobble becomes the jar's oval (simulated M4). Bars show the range over 3 runs. Below about 10 µm, other errors set a floor of about 7 µm.*

## 5. Outline
A chain of about 15 smoothly joined circular arcs fits every outline we tried to 5–20 µm, whether modern, Petrie or UnchartedX. A sum of sine waves does much worse (40–240 µm). So machines that bend a strip or join arcs suit the job, and wave-adding machines do not. It does not mean the vases were made as arcs: scored for ripple and regular tool spacing, the clean scans look like a smooth generator, or any method followed by polishing (S4).

We modelled eight ways to store the outline (S2). Four matter here:

| | Strip and blocks, 4:1 pantograph | Strip and blocks, full size | Cam discs | Arc knobs |
|---|---|---|---|---|
| Shape stored as | pegs on a drawing, 2–5 carved corner blocks | same, 4–40 blocks | 12–16 discs turned by pegs in a moving board | 8–10 arms, 3 dials each |
| PV001 | 20 | 54–68 | fails at the lip | 68 |
| Vase-1 | 40 | 29–39 | 38 | – |
| Vase-2 | 34 | 44–60 | 27 | 47 |
| Vase-3 | 23 | 42–60 | 15 | 64 |
| Vase-5 | 30 | 20–47 | 12 | 24 |
| Worst point | 120–190 (42–76 corrected, below) | 77–330 | 86–198 on Vase-2 and -3 | 208 and 488 on Vase-2 and -3 |
| Settings came from | **the drawing** | **the drawing** | computer fit | computer fit |

µm rms, for a perfect drawing. Both strip columns are before any correction. The full-size range runs from exact pegs to pegs set ±0.05 mm off the line.

**The strip** is the boat-builder's batten: held against pegs, it takes the smoothest curve through them (Fig. 4). Corners tighter than the strip can bend go to carved blocks. It is the only machine scored on all five vases that needs no computer at any stage, if a drawing already exists. Our drawing was made from the scan by software, so the test is of copying a drawing, not of making one. In the workshop the drawing would be a curve drawn by hand, which needs no computer; the maker only has to like it, not match a scan.

**Setting it up, step by step.** No number is worked out at any point.
1. Draw the outline on a board, with the jar's axis as a straight line beside it.
2. Push pegs in along the drawn line, about every 4 mm on the jar (16 mm on a 4:1 board).
3. Where the line turns too tightly for the strip, carve a block to match the drawing and fix it there.
4. Bend the strip against the pegs so that it runs smoothly onto each block.
5. Look along the strip for gaps between it and the drawn line. Where one shows, add a peg, or split the block into two that fit better. Repeat until none shows.
6. Line up the follower with the drawn axis, then trace the strip. Cut a test piece, compare it with the drawing, and re-set the tool's reach.

We used a computer to simulate this and to measure the result. The maker would not need one.

This also answers the point about analogue scaling. Scaling down divides errors: a peg 0.1 mm out on a 4:1 board is about 25 µm out on the jar, and the board is about half a metre tall, not several metres. Errors do pile up if each piece of the curve is set from the end of the last, and one of our designs failed for that reason (S2). Placing every piece from a fixed board avoids it.

**What step 5 does.** The table above is a first try, before any correction. Its worst points, 120–190 µm, are hollows where the strip meets a block, and lapping cannot fill a hollow. But on the 4:1 board the same gap is 0.5–0.8 mm wide, so it can be seen and put right before any stone is cut. We simulated a maker who corrects every gap of 0.3 mm or more (`strip_corrected.py`, S2):

| 4:1 board, rms / worst point (µm on the jar) | PV001 | Vase-1 | Vase-2 | Vase-3 | Vase-5 |
|---|---|---|---|---|---|
| Perfect line and pegs, first try | 24 / 161 | 43 / 121 | 36 / 173 | 27 / 121 | 34 / 188 |
| Perfect line and pegs, corrected | 16 / 42 | 31 / 76 | 19 / 71 | 23 / 70 | 23 / 62 |
| Line, pegs and blocks each 0.1 mm out, corrected | 38 / 90 | 44 / 115 | 37 / 92 | 41 / 108 | 44 / 112 |
| Line 0.3 mm out, pegs and blocks 0.1 mm, corrected | 81 / 195 | 85 / 222 | 81 / 189 | 80 / 216 | 84 / 212 |

It takes 2–8 blocks and about 30–60 pegs. (These blocks start slightly longer than those in the table above, so the first tries differ by a few µm.) No step uses the scan: the maker only compares the strip with the line. After correction, the limit is how well the line is drawn. A drawing error is also not a fault in the jar, only a difference from the scan, because someone designing a jar has no scan to match.

**Without the pantograph.** The pantograph is a 17th-century device. The same strip can be used at full size, but then it must be thin (0.24 mm of wood or cane, or 0.09 mm of hammered copper) and nothing divides the errors. With pegs set to 0.05 mm on a perfect line, four of the five vases come within 60 µm rms. With line, pegs and blocks each 0.1 mm out, all five are 137–161 µm off, with worst points of about 0.4 mm. So the pantograph is not essential in principle, but the closest results depend on it.

![Fig. 4](fig4/fig2_batten.png)

*Fig. 4. The strip and blocks: a batten sprung through pegs on a 4× drawing, with corner blocks for the tight bends, driving the tool through a 4:1 pantograph.*

![Fig. 5](fig4/fig2b_fits.png)

*Fig. 5. Three machines against the Vase-5 scan (body, handles excluded). Left: outlines, which overlap at this scale. Right: machine minus scan. P4 is the cam discs (12), P5 the strip on its first try, before correction (34 pegs, 2 blocks), P6b the arc knobs (8 arms). The shaded band is the scanner floor.*

**Cam discs** make an automatic machine (Fig. 6): pegs on a board turn each disc, each disc pushes a rod, and levers add the pushes. Moving the pegs changes the vase. The catch is finding the peg positions. We used a computer. Simple rules worked from a drawing gave 140–390 µm on PV001 and far worse on the others, or needed 5–10 times as many discs.

**Arc knobs** turn the outline into numbers on dials, so no drawing is needed. With setting errors of 0.1 mm on the 4:1 board they reach 41–77 µm. Set by compass from a drawing, they reach only 60–150 µm.

![Fig. 6](fig4/fig3_peg_board.png)

*Fig. 6. The cam-disc machine: each disc adds one smooth step to the tool's reach, timed by the board as it moves with the tool's height.*

**Is it just a matter of enough settings?** No. An ordinary spline with the same 24–40 numbers misses by 145–390 µm. But the disc and knob machines were scored on the same outlines they were fitted to, so this shows they can make these shapes, not that the vases point to them (S5).

## 6. Losses between the settings and the stone
We then added the losses of a real machine: backlash, give in the frame, tool wear, sticking slides and heat. Losses that repeat on every run are removed by re-setting after a test cut. The assumed sizes are:

| Loss | Realistic | Rough |
|---|---|---|
| Backlash (µm) | 20 | 50 |
| Give in the frame (µm per mm of cut) | 20 | 50 |
| Tool wear (µm per job) | 50 | 200 |
| Sticking slides (µm) | 5 | 10 |
| Heat drift (µm) | 10 | 20 |

With the realistic budget the disc, strip and knob machines all leave bumps of 0.025–0.029 mm round the jar, about the same as PV001's 0.03 mm (Fig. 7).

In this model the way the shape is stored hardly matters; the cutting does. Changing one loss at a time, the bumps pass PV001's 0.03 mm when tool wear passes about 60–100 µm per job, frame give about 50 µm per mm, or sticking about 8 µm. Backlash and slow heat drift do not change them. Tool wear is the tightest limit, which means a hard tool, dressed often, and light finishing passes. These budgets are our assumptions, not measurements on stone (S3). In hard stone the force, heat and wear would also act on each other, which adding them up does not capture.

**Outline and roundness together.** We also put the corrected strip (0.1 mm errors) and the M4 roundness errors into one simulated body (`whole_jar.py`, S3). The outline stays at 32–39 µm rms with worst points of 81–98 µm, and the body has an oval of 27–33 µm and is 36–40 µm out-of-round. Letting the errors drift together over 30° or 120° of turn, instead of being random at every stop, does not make it worse, because the lap removes them. The lap is idealised: it holds its position and does not wear.

![Fig. 7](fig4/fig6_loss_chain.png)

*Fig. 7. Bumps round the jar with realistic and rough losses, for three machines, against the PV001 scan (0.03 mm).*

## 7. The handles, and what they say about the body
No tool that makes full turns against the jar can reach the wall between the handles. We compared that band with equal windows on the rest of the body (S7).

| Vase | Between the handles (µm) | Rest of body (µm) | Ratio |
|---|---|---|---|
| PV001 | 77 | 43 | 1.8 |
| Vase-1 | 412 | 106 | 3.9 |
| Vase-2 | 204 | 66 | 3.1 |
| Vase-3 | 334 | 47 | 7.2 |
| Vase-5 | 216 | 51 | 4.2 |

Spread of the wall round the vase, averaged over the height of the band, kept 10 mm clear of the handles. This is a different measure from section 2.

![Fig. 8](fig4/fig7_handle_band.png)

*Fig. 8. Radius round each UnchartedX vase, averaged over the band between the handles (red), just below it (blue) and, where there is room, just above it (green). Flat is perfectly round. Gaps are the handles.*

**The simplest reading**, which is a hypothesis, is that the body was worked in full turns clear of the handles, and the band between them separately and less exactly. That counts against our own starting idea of vertical passes making the body and the band together, which should leave both equally round. On PV001 the effect is too small to claim from that vase alone. Later repair, uneven polishing, or worse scan coverage beside the handles could also contribute, and one scan per vase cannot rule them out.

Qvist argued from the same region that simple rotation would not be enough, and that a tool with five axes of freedom was needed. We agree that rotation alone cannot reach it. But a separate, less exact step explains it without one.

**How the band was finished is open.** Each side is close to a clean arc of its own (11–48 µm rms), but the two sides do not share the body's centre. In simulation, patient hand rubbing checked against a template can leave this, and so can a loosely held block; a well-guided block would do better than most sides show.

**The handles' sides are close to parallel**, not wedges, so a block swung round the axis cannot be the whole story. We found no tool marks beside them.

None of this separates ancient from modern work: anyone using full turns meets the same obstacle. It rests on five vases, with one scan each, and one modern comparison. Young and Dunn (2023) measured four of the same vases with dial gauges. PV001 and Vase-5 agree with ours to about 0.1 mm, but our Vase-3 reading is two to four times higher than theirs. A gauge swept along one side at a time would miss the step between the two sides, which explains part of it; the rest is unexplained, because their report does not say where or in what direction the gauge was set (S7). Their own figures put the band 1.3–2.6 times worse than the body on Vase-3, not 7. So the Vase-3 ratio should not be relied on; Vase-1, Vase-2 and Vase-5 carry the pattern.

## 8. Discussion
### 8.1 Does the claim stand?
The claim was that no plausible way exists to represent, operate on or make the design without a Turing machine. Taking its three parts in turn, with his further point about automated control:

| Part of the claim | What we found |
|---|---|
| Representing the design | A drawn curve, pegs beside it and a bent strip hold the outline to 37–44 µm rms at 4:1 with 0.1 mm errors on the board. |
| Operating on it | A pantograph scales it down, and divides the errors rather than adding to them. |
| An automated control that reads the design and produces the motions | The bent strip is the design at full size or larger, and the follower reads it by touch. Nothing interprets it. |
| Making it | In simulation, a round pivot, a guided tool and a lap reach the measured roundness of the body, and realistic losses leave bumps about the size of PV001's. |

Qvist estimated that the makers held tolerances of about 30 µm, and less than 10 µm in many places. Differences below 10 µm are at or under what the scans can show at this size (section 2). On PV001 the corrected strip is 16 µm rms from the scan, 42 µm at its worst, if the drawing is perfect, and 38 and 90 µm if the line, pegs and blocks are each 0.1 mm out. So it comes near his figure on average, but does not meet it everywhere.

None of these steps stores a program. So the argument from precision to a computer does not hold: precision here comes from stiffness, a round pivot and abrasive wear.

**Such machines have been built, for other jobs.** Copying lathes follow a master shape with a tracer and repeat it with a cutter. One made by Andrey Nartov in 1721 is in the Hermitage Museum; such machines made medals from a larger model. Thomas Blanchard's lathe, patented in 1819, cut gunstocks, which are not even round, from an iron master. James Watt (from 1807) and Benjamin Cheverton (1826) built machines that carved reduced copies of sculptures. All of them turned a stored shape into cutting motions, with no computer. They worked in softer materials than granite, and we have no figures for their accuracy, so they answer the general claim and not the precision of these vases.

What is left open is practical. We have not shown that the machine would survive contact with granite, or hold its settings while it cuts. Those are questions about tools and stone. If they turned out badly, the missing part would be a better tool, not a computer.

None of this says a computer was not used. A CNC machine, a modern lathe with grinding, and the machines here would all fit most of these measurements.

**Related work.** Lapshin (2024) proposes a hand-worked 3D pantograph for a different puzzle, the fitted stone walls of Peru. His method has steps in common with ours: the model and the stone stand on two turntables, which are turned a small step between vertical passes, and he notes that no dimensioned drawing is needed. He does not simulate errors or discuss vases. We cite the method only; his argument that the walls date from the 17th or 18th century is a separate matter and nothing here depends on it.

### 8.2 Finding the settings
**"You have only moved the computer to the design stage."** We think this is the strongest reply to this paper. Our answer has three parts.
- **The strip's settings are places, not numbers.** They are found by putting pegs on a line.
- **The line can be drawn with a compass.** About 15 joined arcs fit these outlines to 5–20 µm. When 8–10 arcs are placed from fixed centres with errors of 0.1 mm on a 4:1 board, the outline moves 41–77 µm from the scan (the arc knobs, section 5). Someone designing a jar chooses the arcs by eye. Only someone copying an existing jar has to find them. The golden ratio can be constructed exactly with compass and ruler. π cannot, but a cord wrapped round a disc gives it closely.
- **A person doing sums is not the device in question.** If working out a proportion by hand counted as having a Turing machine, then every draughtsman would have one, and the claim would no longer tell us anything about who could have made the vase.

What we have not shown is how closely a jar designed this way would keep a chosen set of ratios. Qvist and ArcSci report ratios on PV001 that hold to a fraction of a percent. Whether those were intended is a separate question from whether a computer was needed.

**The other machines.** The cam discs and arc knobs are not counterexamples at this stage: they cut without a computer, but our settings came from computer fitting. We simulated setting the discs by nudging one peg run at a time and comparing the traced line with the drawing. It stalled at 74–315 µm rms with 24 discs, even after 10,000 tries. A mechanical route, such as an integrator of the kind used for tide prediction, may exist, but we have not shown one (S5).

The arc knobs do better at making new designs than at copying old ones. Moving the pivots in groups makes a vase fatter, taller or more open at the top with every join still smooth, and any top can be joined to any bottom at the widest point (S5, Figs. S5 and S6). None of that needs a sum.

### 8.3 Could the parts be ancient?

| Part | Hand tools enough? | Known from antiquity? |
|---|---|---|
| stone pivot worn in; lap with abrasive | yes | the principle: drills, querns, bead-making |
| index plate, 360 stops (not essential) | yes, with dividers and trial | none this fine known in Egypt |
| guided slide, templates | yes | templates and setting-out lines |
| bent strip through pegs | yes | shipwrights' battens, date uncertain; strips this thin not attested |
| pantograph (needed for the closest fits) | yes | no: 17th century AD |
| cam discs, peg board | yes | cams: Hellenistic; no peg-board machine known |
| arc knobs | yes | no direct analogue |

This does not bear on the claim, which was not about date. We include it because readers will ask.

**If the vases were ancient**, which is not established, this route would need three things together that are not attested for Egypt at that date, as far as we know: a turning support round to about 40 µm, a guide that holds the tool's distance from the axis, and a true lap used on the same axis. None needs a new material. But the potter's wheel is thought to have reached Egypt only in the 4th Dynasty, about 2600 BC (Doherty 2013), although basalt wheel bearings are known in the Levant from about 3000 BC. The excavated Petrie vessels do not show the combination: their median oval is roughly ten to twenty times larger. An early date would need an unrecorded machine, though not a computer. A modern origin would explain the same measurements.

### 8.4 Limits
- **Nothing was built.** We do not plan to build any of these machines. The scripts, settings and drawings are open for anyone who wants to try. The error sizes, losses and tool behaviour are assumptions until someone does.
- **Five vases**, privately held, with no recorded find history, picked for their precision.
- **No search of the archaeological record.** Each machine should leave its own traces, such as facets at a regular angle under the polish. We have not compared them with workshop debris, unfinished vessels or known Egyptian methods (Stocks 2003).
- **The whole-jar simulation is simple.** It covers the body only, adds the errors together, and leaves out cutting force, chatter and the lap's own wear.
- **Copying is not designing.** The disc and knob settings were fitted to the same scans they were scored on, and the drawings for the strip came from the scans too. That shows the machines can hold these shapes. It does not show how anyone chose them.

### 8.5 What would prove this wrong
- A real machine of this kind, with a dressed tool, that cannot get below 0.03 mm bumps round the jar.
- A feature on the vases that none of these machines could make.
- Better scans showing errors smaller than a lap can leave, or a regular tool spacing that points to CNC.

## 9. Conclusion
The claim was that these shapes could not be represented, handled or made without a Turing machine. In simulation, a round pivot, a guided tool and a lap reach the roundness of the body, within what the scanners can show, and a thin strip bent round pegs on a drawing gives the outlines to about 0.04 mm on average and 0.1 mm at worst. Neither uses a computer, while cutting or while setting up. Whether such a machine works in hard stone is untested, but that is a question about tools, not about computation. "Too precise to make without a computer" is not, on its own, a sound argument about these vases.

## Use of AI tools
Claude (Anthropic) was used to write the analysis and simulation code, make the figures and draft the text, under the author's direction. DeepSeek was used to criticise drafts, and some of the checks in the supplement were added in response. The paper has not been peer reviewed. The author is responsible for its content.

## Data and code
All machine scripts and results: [vessel-machines](https://github.com/verax-antiquity/vessel-machines), all versions [doi:10.5281/zenodo.25481208](https://doi.org/10.5281/zenodo.25481208). The measurements it builds on: [stone-vessel-metrology](https://github.com/verax-antiquity/stone-vessel-metrology), [doi:10.5281/zenodo.25421296](https://doi.org/10.5281/zenodo.25421296).

## References

**This series**
- Tyrie, C. J. (2026). What can public 3D scans of ancient stone vessels measure? Scanner limits, artefacts and tests. Preprint, part 1. Zenodo. https://doi.org/10.5281/zenodo.25420446
- Tyrie, C. J. (2026). Vertical working on Egyptian predynastic stone jars: shape evidence from 3D scans of the Petrie Museum collection. Preprint, part 2. Zenodo. https://doi.org/10.5281/zenodo.25420454
- Tyrie, C. J. (2026). A shape comparison of excavated Egyptian predynastic jars (Petrie Museum) and privately held "UnchartedX" stone vases. Preprint, part 3. Zenodo. https://doi.org/10.5281/zenodo.25420457

**Precision and analogue computation**
- Moore, W. R. (1970). *Foundations of Mechanical Accuracy*. Moore Special Tool Company.
- Evans, C. (1989). *Precision Engineering: An Evolutionary View*. Cranfield Press.
- Amsler, J. (1856). Über die mechanische Bestimmung des Flächeninhaltes, der statischen Momente und der Trägheitsmomente ebener Figuren. *Vierteljahrsschrift der Naturforschenden Gesellschaft in Zürich*; reprinted by A. Beck, Schaffhausen. (Supplement S5.)
- Thomson, J. (1876). An integrating machine having a new kinematic principle. *Proceedings of the Royal Society of London* 24, 262–265. (Supplement S5.)
- Thomson, W. (1881). The tide gauge, tidal harmonic analyser, and tide predicter. *Minutes of Proceedings of the Institution of Civil Engineers* 65, 2–25.
- Michelson, A. A. & Stratton, S. W. (1898). A new harmonic analyzer. *American Journal of Science* 5, 1–13.
- Lapshin, R. V. (2024). Fabrication methods of the polygonal masonry of large tightly-fitted stone blocks with curved surface interfaces in megalithic structures of Peru. Preprints.org, version 10, not peer reviewed. https://doi.org/10.20944/preprints202108.0087.v10 (also the source here for the medal lathe and the Watt and Cheverton machines, its section 3.4)
- Linda Hall Library (27 April 2026). Scientist of the Day: Andrey Nartov. https://www.lindahall.org/about/news/scientist-of-the-day/andrey-nartov/
- National Park Service, Springfield Armory. Thomas Blanchard and his lathe. https://www.nps.gov/spar/learn/historyculture/thomas-blanchard-and-his-lathe.htm

**Egyptian stone vessels**
- Doherty, S. K. (2013). *The Origins and Use of the Potter's Wheel in Ancient Egypt*. PhD thesis, Cardiff University. https://orca.cardiff.ac.uk/45612
- Stocks, D. A. (2003). *Experiments in Egyptian Archaeology: Stoneworking Technology in Ancient Egypt*. Routledge.
- Qvist, M. (2023, preface added 2025). Abstractions Set In Granite. Quotations are from the original 2023 text; accessed 25 December 2026. https://unsigned.io/granite-artefact/
- Qvist, M. (24 February 2023). Initial geometric analysis of the pre-dynastic vase. https://unsigned.io/log/2023_02_24_Initial_Geometric_Analysis_of_the_Pre_Dynastic_Vase.html
- Young, A. & Dunn, A. (1 October 2023). Granite vessel analysis: plate layout inspection. Danville Metal Stamping. https://unchartedx.com/site/wp-content/uploads/2023/10/Danville-Summary-Results-2023-10-01.pdf
- UnchartedX (19 February 2023). Updates to the vase scan, responses, and the STL file (video on the area between the handles). https://unchartedx.com/site/2023/02/19/new-video-updates-to-the-vase-scan-responses-and-the-stl-file/

**Data (CC BY 4.0 unless stated)**
- ScanCivilization (2026). Petrie-0525: 3D scans of ancient Egyptian stone vessels from the Petrie Museum (Keyence VL-500). Zenodo. https://doi.org/10.5281/zenodo.24487860
- ScanCivilization (2026). Modern Reference: 3D scans of handmade, machined and replica vessels. Zenodo. https://doi.org/10.5281/zenodo.24487885
- ScanCivilization (2026). Maximus Energy: 3D scans of ancient Egyptian stone vessels. Zenodo. https://doi.org/10.5281/zenodo.24487877
- "UnchartedX" vase scans (PV001/Vase, Vase-1, -2, -3, -5): made public through UnchartedX (Ben van Kerkwyk), https://www.youtube.com/@UnchartedX; scanned by the Artifact Foundation. Offered open for research use when downloaded; not redistributed.

**Code**
- Tyrie, C. J. (2026). *vessel-machines*. Verax Antiquity. https://github.com/verax-antiquity/vessel-machines (MIT licence). Figures: `papers/fig4/make_figs.py`.
- Tyrie, C. J. (2026). *stone-vessel-metrology*. Verax Antiquity. https://doi.org/10.5281/zenodo.25421296 (MIT licence).
