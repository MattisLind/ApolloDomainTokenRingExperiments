# ApolloDomainTokenRingExperiments
A repo with some experiments around Apollo Domain Token Ring.

## Analog interface • first survey

Open [components.svg](components.svg) for a standalone component photo or
[map.html](map.html) in a browser with both original JPGs beside it. Flip side
keeps the BNCs on the left and the crystals at the top. The rear overlay gives
approximate body positions. Check individual pads against IMG_7839.JPG.
W7 and W8 mark rear wiring areas only.

Fill in the last three columns of [parts.csv](parts.csv). Keep the references
even when correcting the proposed device class. X1–X16 are 100 nF glass capacitors and W1–W6 are zero-ohm jumpers.
Q1, Q2, Q5 and Q6 retain their original references as MV2101 varactors.
C6 is the vacant pair above L4, opposite C3 above L3.

[Review the resistor bands](resistors.html) alongside the photo estimates.
R means ohms and k means kilohms. Three-band readings omit the apparent
gold tolerance band. Five-band readings include the proposed tolerance band.
A question mark in KiCad indicates an estimate. Confirm before using these
values in calculations or repairs.

## First copper trace

Open [Apollo.kicad_sch](Apollo.kicad_sch) in KiCad or zoom into the
[PDF](Apollo.pdf). The upper half covers both VCXOs, part of U2 and the
electrolytic bank. The lower inventory includes text placeholders, which
do not appear in the electrical BOM. The relay and coax paths, line circuitry,
supply identities and several oscillator connections remain open.
P1 is unused. The board photos contain GPS metadata. The SVG omits it.

[traces.csv](traces.csv) lists the 40 groups of two or more pins exported
from KiCad. Each group is a photographic hypothesis. An open pin means
unknown unless explicitly stated. No continuity measurements have been made.
Keep [parts.csv](parts.csv) as the inventory. The other files are snapshots.
The original inventory.py only seeds the initial survey.

### Pad key

Use the component photo with BNCs at left. The map flips the rear vertically.
J3.F1 through F10 count front contacts from top to bottom. B denotes the back
at matching heights. These temporary names are independent of factory numbering.
U2 assumes pin 1 at lower right and pin 14 at upper left. Q3/Q4/Q7/Q8 use
T, M and B by vertical position, with the offset lead in the middle.
MV2101 pin 1 is drawn at the upper pad on all four parts as a placeholder.
Confirm polarity before interpreting the bias circuit. R, W, L, X, Y and
ceramic C pin 1 is the upper or left pad in the traced sections.
For C7–C10 pin 1 is positive. CAP_COMMON has no assumed chassis connection.

### First continuity checks

With the card disconnected and capacitors discharged, record resistance
between each pair in [checks.csv](checks.csv). Low-resistance inductors and
jumpers can also trigger a continuity buzzer. A reading alone may not
distinguish them from a copper track. No need to remove components.
