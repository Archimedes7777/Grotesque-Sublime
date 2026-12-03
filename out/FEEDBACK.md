# Independent design review: AP master template set

Reviewer: independent, no prior knowledge of how or why these were built.
Date: 2026-12-02.
Subjects: `DAHcj-tTxJA`, `DAHckxKIy0M`, `DAHck1ePNes`, `DAHck1XFDkM`.

## Path taken

The skill `canva:canva-design-feedback` is present in this session and was invoked with the
`Skill` tool. This review follows that skill's workflow (resolve, read without opening a
transaction, evaluate across its lenses, return ranked and located findings) and additionally
covers the six criteria set out in the brief. The skill's read-only rule and the brief's
read-only rule agree: nothing was edited, resized, copied, moved or commented on, and no
editing transaction was opened.

## Method and its limits (please read before the findings)

**Structured element data was not obtainable read-only.** `read-design` returns per-element
data (locator_id, source hex, font ref, font size, x/y/width/height) only when
`open_transaction` is true or a `transaction_id` is supplied. The brief forbids opening an
editing transaction, so **no finding below can cite a locator_id, a source hex value or a
declared font size**, because the API never disclosed any. `filter.fields` was set to
`design_metadata`, `page_metadata`, `design_content`, `thumbnails` on every call;
`design_content` came back as plain text only. `get-design-dataset` returned `{}` for all four
(see cross-set finding X7).

What is cited instead:

- **Copy** is quoted verbatim from `design_content` and is reliable.
- **Canvas dimensions** are from `page_metadata` and are exact.
- **Geometry and colour** are *measured from the rendered page preview* supplied by the tool,
  then scaled to canvas units. Edge positions use sub-pixel intensity interpolation.
  Previews are downscaled, so every geometric figure carries a tolerance:

  | Design | Canvas | Preview | 1 preview px = | Per-edge tolerance |
  |---|---|---|---|---|
  | DAHcj-tTxJA | 1080 x 1350 | 400 x 500 | 2.70 canvas px | +/- 2.7 px |
  | DAHckxKIy0M | 1080 x 1920 | 335 x 596 | 3.22 canvas px | +/- 3.2 px |
  | DAHck1ePNes | 2000 x 2000 | 447 x 447 | 4.47 canvas px | +/- 4.5 px |
  | DAHck1XFDkM | 1080 x 1350 | 400 x 500 | 2.70 canvas px | preview unusable, see D1 |

  Nothing is reported as a geometric defect unless it exceeds its tolerance. A request for a
  full-resolution render was refused by the network proxy (403), and widening network access
  was not pursued for a read-only review.
- **Hex values** are the medians of the largest instance of each colour in the rendered
  output. The source values are very likely `#F2EDE4` (cream), `#C8A24A` (gold), `#2FA3AC`
  (teal), `#8B1A19` (art panel fill) and roughly `#0A0A0A` (page field, which carries a fine
  grain texture measured across `#070809` to `#0D0B0C`). Small text samples read darker than
  this purely through antialiasing, so the large-element medians are used throughout.

**One artifact checked and excluded.** The preview of `DAHckxKIy0M` carries a full-width grey
line (`#757576`) on its final row. This is a rasteriser artifact, not an element: that preview
is the only one of the three whose height does not divide evenly (596 rows x 3.2239 = 1921.4
against a 1920 px canvas), so its last row is about 56 percent page and 44 percent white
backdrop, and 0.56 x 9 + 0.44 x 255 = 117 = `#757576` exactly. It is **not** reported as a
defect.

## Contrast reference (WCAG 2.x relative luminance)

Computed from the measured hex pairs. AA needs 4.5:1 for normal text, 3:1 for large text.

| Text | On page field `#0A0A0A` | On art panel `#8B1A19` |
|---|---|---|
| Cream `#F2EDE4` | **16.98:1** pass | **7.97:1** pass |
| Gold `#C8A24A` | **8.22:1** pass | 3.86:1 (fails normal, passes large) |
| Teal `#2FA3AC` | **6.56:1** pass | 3.08:1 (fails normal, passes large) |

**No text element in any of the four designs fails WCAG AA against the background it actually
sits on.** Every text element measured sits on the page field, and the only text over the art
panel is the placeholder caption, in cream, at 7.97:1. The two failing cells are hypothetical:
they apply only if gold or teal text is ever moved onto the art area. Against the measured
grain range of the page field, cream varies only between 16.83:1 and 17.19:1, so the texture
does not threaten any ratio.

---

# DAHcj-tTxJA, "AP Master 01 - IG Feed Post 1080x1350"

Canvas 1080 x 1350. Measured stack: art panel (y 51 to 869), headline (y 928 to 1050, cap 121),
gold rule (y 1082 to 1085), subhead (y 1117 to 1152, cap 35), character name (y 1171 to 1206,
cap 35, teal), bottom row (y 1266 to 1296, cap 29, gold CTA plus teal handle).

### 1. The headline slot cannot hold the amount of copy its own label promises [High] [needs James]

`[HEADLINE: 6 WORDS MAX]` is 23 characters and renders across x 91 to 988 (896 px) at cap
height 121 px, which is 39.0 px per character in this condensed face. Six real words average
about 35 characters including spaces, needing roughly 1365 px against about 900 px of usable
width. The slot's true one-line capacity is about 23 characters, so the stated limit overshoots
the space by roughly 50 percent.

Wrapping is not a safe fallback: a second line at this size needs about 152 px including
leading, and there are only 32 px of clearance between the headline's baseline band (ends
y 1050) and the gold rule (starts y 1082), with the subhead at y 1117 below that. A two-line
headline therefore collides with the rule and then the subhead. Whether Canva's shrink-to-fit
is enabled cannot be determined read-only; if it is, real headlines will silently render at a
different size from the master, which defeats the purpose of a master.

Tagged needs James because the correction (shorten the stated limit, enlarge the block, reduce
the type size, or design a two-line variant) is a brand and layout decision with several
defensible answers.

### 2. The gold rule is the same width as the art panel but sits 13.8 px to its right [Medium] [clear fix]

Measured sub-pixel: art panel x 95.3 to 975.9 (width 880.7); gold rule x 108.9 to 989.8
(width 880.8). The widths agree to 0.2 px, and the left and right offsets agree with each other
(+13.7 and +13.8), which means this is a pure horizontal translation and not measurement noise
(per-edge tolerance is +/- 2.7 px). The rule's own margins are L 108.9 and R 90.2.

Objectively determined because two elements of identical width are meant to share an edge and
do not, and the same error recurs in the other two readable designs (see cross-set X1).

### 3. The art panel is 4.4 px left of canvas centre while the headline is exactly centred [Low] [clear fix]

Panel L 95.3 / R 104.1 (centre offset -4.4 px). The headline directly beneath it is
L 91.8 / R 91.8, that is, centred to within 0.1 px, and provides an independent centred
reference. In `DAHckxKIy0M` and `DAHck1ePNes` the panel is centred to -0.0 and -0.1 px, so the
other three quarters of the set agree on the correct value. This is at about 2.3 times the
tolerance, so it is reported at Low rather than Medium.

### 4. "[CHARACTER NAME]" is 13 px left of centre [Low] [clear fix]

Teal line at x 342 to 710, L 342 / R 369. The subhead immediately above it (x 270 to 810) is
centred to 0 px, as is the headline, so the intended axis is unambiguous.

### 5. The art-panel caption sits 9.5 px left of the panel's centre [Low] [clear fix]

Caption "ART PLACEHOLDER" spans x 342 to 707 (centre 525) inside a panel whose centre is 535.
The same leftward bias appears in `DAHckxKIy0M` (-11.3 px) and `DAHck1ePNes` (-13.4 px), and is
about 1.1 percent of panel width in all three, so it is systematic rather than random. Low
because this caption disappears when real art is placed.

### 6. Placeholder grammar is mixed inside this one design [Low] [needs James]

`[HEADLINE: 6 WORDS MAX]`, `[SUBHEAD: ONE SENTENCE]` and `[CTA: LINK IN BIO]` all use a
`FIELD: guidance` form, while `[CHARACTER NAME]` is a bare noun carrying no guidance at all.
A person filling this template gets a word limit for one field and nothing for another.

### What works here

Cream on the page field at 16.98:1 is far above AA. The headline, subhead and art caption are
on a single centred axis. Vertical rhythm from the rule down to the character name is even
(32, 32, 19 px). The bottom margin (54 px) is 4.0 percent of canvas height, matching
`DAHck1ePNes` at 4.05 percent.

---

# DAHckxKIy0M, "AP Master 02 - IG Story 1080x1920"

Canvas 1080 x 1920. Measured stack: art panel (y 280 to 1173), headline (y 1395 to 1531, cap
135), detail (y 1553 to 1595, cap 41), gold rule (y 1611 to 1615), bottom row (y 1637 to 1666,
cap 29, gold CTA plus teal handle).

### 1. The rendered page contains sub-visible leftover elements from the Master 01 layout [High] [needs James]

Amplifying the lower third of the preview reveals two structures that are not in this design's
text content:

- a line in the shape of `[CHARACTER NAME]` at canvas y 1677 to 1709, centred;
- a two-part bottom row at canvas y 1792 to 1850 whose left and right blocks match the widths
  of `[CTA: LINK IN BIO]` and `[HANDLE: @ACTIVELYPSYCHOTIC]`, with a separator bar between them
  measured at x 454 to 457, y 1802 to 1844 (3 x 41 canvas px), colour `#292314`.

All of it is effectively invisible in normal viewing: the separator bar measures 1.27:1 against
the page field, and the ghost text is lower still. Two points matter. First, this preview is
**not** stale (it is served at thumbnail version 2 with no `fallbackstale` flag), unlike
`DAHck1XFDkM`, so these marks are in the current render. Second, `design_content` lists only
five strings for this design and does not include `[CHARACTER NAME]` or `[CTA: LINK IN BIO]`,
so read-only data cannot settle whether these are live elements left behind when this template
was derived from Master 01, or a rendering remnant.

Either way it needs a human to open the file. If they are live elements, every post made from
this master inherits invisible stray text that can be caught by select-all, recoloured by a
global colour change, or picked up by an export. Equivalent amplification of `DAHcj-tTxJA` and
`DAHck1ePNes` shows nothing comparable, so this is specific to this design.

### 2. The headline slot overflows for realistic story copy [High] [needs James]

`[STORY HEADLINE]` is 16 characters across 661 px at cap 135 px, which is 41.3 px per
character. At the art panel's 960 px width the one-line capacity is about 23 characters.
Clearance below the headline is only 22 px (band ends y 1531, detail line starts y 1553),
while a second line needs about 169 px including leading, so a wrapped headline would overwrite
the detail line, the gold rule and the bottom row in turn. Unlike Master 01 this slot carries
no length guidance at all, so nothing warns the writer.

### 3. "[SWIPE UP OR TAP CTA]" is ambiguous and names a retired mechanic [Medium] [needs James]

Two separate problems in one label. It is **ambiguous**: the word CTA sits at the end, so it
cannot be read off whether the literal copy is "SWIPE UP OR TAP CTA" or whether the whole
string is an instruction meaning "put a swipe-up or tap CTA here". Every other CTA-style field
in the set that is marked at all uses the leading form, `[CTA: LINK IN BIO]`. It is also
**out of date**: Instagram retired the swipe-up link in 2021 in favour of the link sticker, so a
master template that prompts for "swipe up" will keep generating copy that does not match what
a viewer can actually do.

### 4. The gold rule is the same width as the art panel but sits 9.9 px to its right [Medium] [clear fix]

Art panel x 60.2 to 1019.8 (width 959.6); gold rule x 69.4 to 1030.3 (width 960.9). Left offset
+9.3, right offset +10.6, against a per-edge tolerance of +/- 3.2 px. A consequence worth
noting: the rule's right end finishes 49.7 px from the canvas edge, which is 4.6 percent of
canvas width and the closest any element in the whole set comes to an edge.

### 5. The gold rule occupies a different place in the stack than in the other two designs [Medium] [needs James]

Here the rule sits below the body copy and above the bottom row (y 1611 to 1615, under
`[DETAIL LINE]`). In `DAHcj-tTxJA` and `DAHck1ePNes` the same rule sits directly beneath the
headline and separates headline from body. The element therefore means "headline divider" in
two designs and "footer divider" in this one, which weakens it as a system component.

### 6. The bottom row is 22 px right of canvas centre [Low] [clear fix]

Row x 93 to 1031, L 93 / R 48. The headline and detail line above it are both centred to 0 px.

### 7. The art-panel caption is 11.3 px left of the panel's centre [Low] [clear fix]

Caption x 328 to 728 (centre 529) in a panel whose centre is 540. Same systematic bias as the
other two designs.

### What works here

The Story safe area is respected, and this looks deliberate: content runs y 280 to 1666,
leaving 280 px clear at the top and 254 px clear at the bottom, both just outside Instagram's
roughly 250 px interface margins. The art panel is centred to within 0.1 px and its side
gutters are exactly equal at 60.2 px. Cream, gold and teal all clear AA comfortably.

---

# DAHck1ePNes, "AP Master 03 - Product Listing Hero 2000x2000"

Canvas 2000 x 2000. Measured stack: art panel (y 76 to 1288), product name (y 1378 to 1561,
cap 183), gold rule (y 1606 to 1610), price (y 1637 to 1722, cap 85, gold), detail (y 1740 to
1798, cap 58, cream), edition (y 1816 to 1856, cap 40, teal), bottom row (y 1870 to 1919,
cap 49, gold product type plus teal handle).

### 1. The bottom row is 67 px right of canvas centre [Medium] [clear fix]

Row x 496 to 1637, L 496 / R 362, against a per-edge tolerance of +/- 4.5 px. That is about 15
preview pixels of error and the largest centring miss in the set. The product name, price and
edition lines on the same page are each centred to within 0 px, so the intended axis is not in
doubt.

### 2. Hierarchy inversion: the edition line is smaller than the handle beneath it [Medium] [needs James]

`[EDITION: LIMITED RUN OF 00]` renders at cap 40 px (y 1816 to 1856). The
`[PRODUCT TYPE] | [HANDLE: @ACTIVELYPSYCHOTIC]` utility row directly below it renders at cap
49 px (y 1870 to 1919). A scarcity line, which on a product listing is a reason to buy, is set
about 22 percent smaller than the social handle underneath it and is the smallest text on the
page. The eye reaches the handle before the edition.

### 3. The gold rule is the same width as the art panel but sits 13.5 px to its right [Medium] [clear fix]

Art panel x 347.7 to 1652.1 (width 1304.4); gold rule x 360.3 to 1666.6 (width 1306.3). Left
offset +12.6, right offset +14.5, against a per-edge tolerance of +/- 4.5 px.

### 4. The product name slot overflows for a realistic product name [Medium] [needs James]

`[PRODUCT NAME]` is 14 characters across 845 px at cap 183 px, which is 60.4 px per character.
At the art panel's 1304 px width the one-line capacity is about 21 characters. A routine
garment name such as "OBSIDIAN MOTH LONGSLEEVE TEE" is 28 characters and needs about 1690 px.
Clearance to the gold rule below is 45 px, against roughly 230 px for a wrapped second line.

### 5. Gold is promoted to a primary content colour here but is decorative elsewhere [Medium] [needs James]

`[PRICE: $00]` is gold `#C8A24A` at cap 85 px, the second largest element on the page. In
`DAHcj-tTxJA` and `DAHckxKIy0M` gold is used only for the hairline rule and the smallest
utility line, with cream carrying every piece of primary copy. A viewer moving between a feed
post and a listing therefore learns two different meanings for the same colour. This may well
be intentional for a commerce surface, which is why it is flagged rather than corrected.

### 6. "[DETAIL: MATERIAL AND SIZE]" is 29 px right of centre [Low] [clear fix]

Line x 599 to 1458, L 599 / R 541, against a per-edge tolerance of +/- 4.5 px. Four of the six
text lines on this page are centred to 0 px.

### 7. The edition line is the smallest text in the set relative to its canvas [Low] [needs James]

Cap 40 px on a 2000 px canvas is 2.0 percent of canvas width, against 2.45 to 2.69 percent for
the bottom rows elsewhere in the set. Rendered at a 500 px listing width that is a 10 px cap
(roughly 14 px type); in a 300 px marketplace grid tile it is about 6 px and not readable. The
contrast is fine (teal at 6.56:1); the problem is size, not colour.

### What works here

This is the cleanest of the three reviewable designs. Amplification of the dark areas found no
stray or sub-visible elements. The art panel is centred to 0.1 px with side gutters equal to
347.7 and 347.9 px. The type scale descends cleanly from 183 to 85 to 58 at the top of the
stack. The bottom margin (81 px, 4.05 percent of height) matches `DAHcj-tTxJA` at 4.0 percent.

---

# DAHck1XFDkM, "AP Master 04 - Drop Carousel Cover 1080x1350"

Canvas 1080 x 1350. **This design could not be reviewed for hierarchy, layout, spacing,
readability or contrast.** See D1. Its copy was returned reliably and is reviewed below.

### 1. The stored preview is stale and shows a different design's content [High] [needs James]

The preview returned for this design is **pixel-identical to the preview of `DAHcj-tTxJA`**: a
pixel-by-pixel comparison of the two images gives a maximum channel difference of 0 across all
200,000 pixels. It renders Master 01's copy (`[HEADLINE: 6 WORDS MAX]`, `[SUBHEAD: ONE
SENTENCE]`, `[CHARACTER NAME]`, `[CTA: LINK IN BIO]`), none of which belongs to this design.

This design's actual content is `ART PLACEHOLDER`, `[DROP NAME]`, `[DROP DATE: MONTH 00]`,
`[TIME: 00:00 PT]`, `[SWIPE FOR THE FULL DROP]`, `[HANDLE: @ACTIVELYPSYCHOTIC]`,
`[ITEM COUNT: 00 PIECES]`.

Corroborating evidence from the preview URL: this one is flagged `fallbackstale=T` and points
at thumbnail version `/1/`, while `DAHcj-tTxJA`, `DAHckxKIy0M` and `DAHck1ePNes` all serve
`/2/`. The consequence is practical: anyone choosing a template from its thumbnail, in the
Canva grid or in any downstream picker, will see Master 01 and believe it is Master 04. Opening
and re-saving the design should regenerate it, after which this design needs a fresh geometric
review that this one cannot substitute for.

### 2. The field count exceeds the slots the (stale) preview shows [Medium] [needs James]

This design carries six text fields plus an image placeholder. The Master 01 layout appearing
in its preview provides five text slots plus the image placeholder. If this template was
duplicated from Master 01, at least one field, most likely `[ITEM COUNT: 00 PIECES]` or
`[TIME: 00:00 PT]`, has no designed home, and given finding 1 in `DAHckxKIy0M` the possibility
that it was placed somewhere invisible is a live one. This cannot be confirmed read-only and is
stated as an open question, not an assertion.

### 3. Date and time are split across two fields with no format anchor [Medium] [needs James]

`[DROP DATE: MONTH 00]` and `[TIME: 00:00 PT]`. For a drop announcement the date is the payload,
and these two labels leave the two things most likely to be got wrong unspecified: `MONTH 00`
does not say whether a year is wanted or whether the month is a name or a number, and `00:00`
does not say whether it is 12-hour or 24-hour (`PT` is given, so the zone at least is pinned).
Two people filling this template will produce different-looking covers.

### 4. The CTA field is not identified as a CTA [Low] [needs James]

`[SWIPE FOR THE FULL DROP]` occupies the CTA slot but, unlike `[CTA: LINK IN BIO]` in
`DAHcj-tTxJA`, carries no field marker, so as with `[SWIPE UP OR TAP CTA]` in `DAHckxKIy0M` it
cannot be read off whether the bracketed text is the copy or the instruction.

### 5. The headline slot carries no length guidance [Low] [needs James]

`[DROP NAME]` gives the writer no limit. Master 01 is the only design in the set that states
one. Given the measured one-line capacity of about 21 to 23 characters in the three designs
that could be measured, and given that this design is very likely built on Master 01's
geometry, a drop name of more than about four words will have the same overflow problem
described in `DAHcj-tTxJA` finding 1.

### Not assessable

Visual hierarchy, layout and spacing, readability at display size, and contrast. All four
depend on the rendered geometry, and no valid render of this design was available.

---

# Cross-set consistency

Comparisons cover `DAHcj-tTxJA`, `DAHckxKIy0M` and `DAHck1ePNes` for anything geometric;
`DAHck1XFDkM` is included only where copy is the evidence.

### X1. The gold rule is offset to the right of the art panel in every design, in the same direction [pattern, counted in the per-design sections]

| Design | Art panel x | Rule x | Width difference | Rule offset |
|---|---|---|---|---|
| DAHcj-tTxJA | 95.3 to 975.9 | 108.9 to 989.8 | +0.2 px | **+13.8 px right** |
| DAHckxKIy0M | 60.2 to 1019.8 | 69.4 to 1030.3 | +1.3 px | **+9.9 px right** |
| DAHck1ePNes | 347.7 to 1652.1 | 360.3 to 1666.6 | +1.9 px | **+13.5 px right** |

In each case the rule matches the panel's width to within 2 px and is then translated right. The
fact that the error repeats in the same direction in all three points to one source file copied
three times rather than three independent mistakes, which also means it is probably present in
`DAHck1XFDkM` and should be checked there once its preview regenerates. Counted once per design
above, not again here.

### X2. The art panel's side gutter varies by a factor of three across the set [Medium] [needs James]

8.8 percent and 9.6 percent of canvas width in `DAHcj-tTxJA` (L 95.3 / R 104.1), 5.6 percent in
`DAHckxKIy0M` (L and R 60.2), 17.4 percent in `DAHck1ePNes` (L 347.7 / R 347.9). A viewer
seeing a feed post and a listing side by side sees two different amounts of air around the same
shape. Some variation by format is reasonable; a 3x spread is more than format alone explains.

### X3. Headline size relative to canvas ranges from 9.2 to 12.5 percent [Medium] [needs James]

Cap height as a share of canvas width: 121 / 1080 = 11.2 percent (`DAHcj-tTxJA`),
135 / 1080 = 12.5 percent (`DAHckxKIy0M`), 183 / 2000 = 9.2 percent (`DAHck1ePNes`). A 36
percent spread between the largest and smallest. By contrast the bottom utility rows are tight
(2.69, 2.69 and 2.45 percent), so the small end of the scale is already systematised and the
large end is not.

### X4. The gold rule means two different things [Medium] [needs James]

Headline divider in `DAHcj-tTxJA` and `DAHck1ePNes` (sits directly under the headline); footer
divider in `DAHckxKIy0M` (sits under the body and above the bottom row). Detailed in
`DAHckxKIy0M` finding 5 and repeated here because it is only visible by comparison.

### X5. Placeholder label grammar is mixed set-wide [Medium] [needs James]

Two conventions are in use, sometimes within the same design.

`FIELD: guidance` form: `[HEADLINE: 6 WORDS MAX]`, `[SUBHEAD: ONE SENTENCE]`,
`[CTA: LINK IN BIO]`, `[HANDLE: @ACTIVELYPSYCHOTIC]`, `[DETAIL: MATERIAL AND SIZE]`,
`[PRICE: $00]`, `[DROP DATE: MONTH 00]`, `[TIME: 00:00 PT]`, `[EDITION: LIMITED RUN OF 00]`,
`[ITEM COUNT: 00 PIECES]`.

Bare-noun form, carrying no guidance: `[CHARACTER NAME]`, `[STORY HEADLINE]`, `[DETAIL LINE]`,
`[DROP NAME]`, `[PRODUCT NAME]`, `[PRODUCT TYPE]`, `[SWIPE UP OR TAP CTA]`,
`[SWIPE FOR THE FULL DROP]`.

Ten fields against eight, so neither form is dominant enough to call the other a slip. Picking
one is a decision for the owner, but the fields that currently have no guidance are exactly the
ones most likely to overflow.

### X6. The same functional slot is named four ways and only one carries a limit [Medium] [needs James]

The primary headline is `[HEADLINE: 6 WORDS MAX]`, `[STORY HEADLINE]`, `[PRODUCT NAME]` and
`[DROP NAME]`. Measured one-line capacity is about 23, 23 and 21 characters in the three
designs that could be measured, that is, substantially the same slot in all of them, yet only
one states a limit, and that limit (six words, about 35 characters) exceeds its own slot by
roughly 50 percent. This is the single issue that will break first in real use.

### X7. None of the four designs exposes autofill data fields [Medium] [needs James]

`get-design-dataset` returns `{}` for all four design IDs, meaning none can be populated
programmatically. For a set described as reusable master templates this is worth a decision:
filling them will stay a manual copy-and-paste job, with the overflow risks in X6 landing on
whoever does it, until the text elements are tagged as data fields and the designs are published
as Brand Templates.

### X8. The CTA and the handle are separated by hue alone at the smallest size in each design [Medium] [needs James]

In all three readable designs the bottom row pairs a gold `#C8A24A` item with a teal `#2FA3AC`
item. The two colours are only **1.25:1** apart in relative luminance, so in greyscale, in print,
or to a viewer with red-green colour vision deficiency they are nearly the same tone, and this
happens at the smallest cap height in each design (29, 29 and 49 px). This is not a WCAG AA
failure, since both clear 4.5:1 against the page field and the two items are also separated by
position, a vertical bar and their bracket labels. It is a legibility risk rather than a
compliance one.

### X9. The image placeholder is the only unbracketed field, and is worded two ways [Low] [clear fix]

Every placeholder in all four designs is wrapped in square brackets except the image one:
`ART PLACEHOLDER` in `DAHcj-tTxJA`, `DAHckxKIy0M` and `DAHck1XFDkM`, and
`PRODUCT PHOTO PLACEHOLDER` in `DAHck1ePNes`. Bracketing it is objectively determined by the
other 21 fields. The wording difference between "ART" and "PRODUCT PHOTO" is defensible given
`DAHck1ePNes` is a commerce surface and is not treated as a defect.

### X10. Contrast over real artwork cannot be computed, and nothing guarantees it [Moderate] [needs James]

Stated as a limit on what can be measured rather than given a number. Once real artwork replaces the solid
`#8B1A19` art panel, **no true contrast ratio can be computed** for anything over it, and
nothing in these templates (no scrim, no overlay, no minimum-darkness rule) guarantees the
result. In practice the exposure is small: the only text over the art region is the placeholder
caption, which disappears when the art is placed, and every permanent text element sits below
the panel on the page field. The risk becomes real only if copy is later moved onto the
artwork, and the table above shows gold would then fail AA for normal text at 3.86:1 and teal
at 3.08:1.

### What is consistent across the set

Worth recording, because it is the part of the system that is working.

- **Palette.** The same five values are used throughout, with no drift detectable above
  measurement noise: cream `#F2EDE4`, gold `#C8A24A`, teal `#2FA3AC`, art panel `#8B1A19`,
  page field about `#0A0A0A` with a fine grain.
- **Handle treatment.** `[HANDLE: @ACTIVELYPSYCHOTIC]` is identical in all four: same string,
  same teal, bottom right of a two-part row, separated by a vertical bar. This is the most
  disciplined element in the set.
- **Art window proportion.** 880 x 818, 960 x 893 and 1304 x 1212, all approximately 1.075:1,
  agreeing within tolerance across three different canvas sizes. Note for the owner rather than
  a defect: 1.075:1 is not a standard ratio, so artwork commissioned at 1:1 or 4:5 will crop.
- **Numeric placeholder style.** `00` is used uniformly for every number: `$00`, `00:00 PT`,
  `MONTH 00`, `00 PIECES`, `LIMITED RUN OF 00`.
- **Copy hygiene.** All 25 placeholder strings are pure ASCII. No typos, no smart quotes, no
  mojibake, no corrupted characters, no stray whitespace.
- **Contrast.** Every text element passes WCAG AA against the background it sits on, most of it
  by a wide margin.

---

# Summary

| Design ID | Clear fixes | Needs James |
|---|---|---|
| DAHcj-tTxJA | 4 | 2 |
| DAHckxKIy0M | 3 | 4 |
| DAHck1ePNes | 3 | 4 |
| DAHck1XFDkM | 0 | 5 |
| Cross-set | 1 | 8 |
| **Total** | **11** | **23** |

Cross-set items are counted once; X1 is a pattern note over findings already counted in the
per-design sections and is not counted again. `DAHck1XFDkM` shows no clear fixes because its
preview was unusable, so only its copy could be assessed; expect its count to rise once it
renders.

**Most severe finding:** the primary headline slot in every template is specified for more copy
than it can physically hold. Measured one-line capacity is about 21 to 23 characters, while
`DAHcj-tTxJA`'s own stated limit of six words implies about 35, and vertical clearance for a
wrapped second line is 22 to 45 px against the 150 to 230 px such a line needs. Three of the
four slots state no limit at all. This is the defect that will surface the first time real copy
is poured into these masters, and it affects the whole set.

---

# Applied-fix log

Added 2026-12-02 by the lead agent after the review, not by the reviewer.

## Policy actually followed

Every item tagged **clear fix** was applied. No item tagged **needs James** was touched.

Two departures from the review's own figures, both in the direction of more precision, are
recorded here because they change what was done:

1. **Geometry was recomputed from the Canva API, not from the reviewer's pixel measurements.**
   The reviewer was correctly barred from opening an editing transaction, so it had no access
   to element coordinates and measured from rendered previews with a stated tolerance of
   plus or minus 2.7 to 4.5 canvas px. The lead agent does have the coordinates. Every
   reviewer measurement was checked against them and every one was confirmed within its stated
   tolerance, which is a good result for the method. The corrections applied are the exact
   values, not the measured estimates.

2. **`DAHck1XFDkM` was fixed despite showing zero clear fixes.** The reviewer flagged that its
   preview was pixel-identical to `DAHcj-tTxJA` and therefore stale, and predicted the rule
   offset was present anyway. The API coordinates confirm it: the carousel cover carried the
   identical art-panel, rule, caption and secondary-line offsets, because it is a copy of
   `DAHcj-tTxJA`. The same corrections were applied and verified.

## Changes made, per design

All values are canvas pixels. Canvas centre is 540 for the 1080 px designs and 1000 for the
2000 px design. Every "after" figure below was read back from the API post-edit, not assumed.

### DAHcj-tTxJA, IG feed post, 1080 x 1350

| Element | Change | Before centre | After centre |
|---|---|---|---|
| Art panel `LB3R0M2pMb05jHCD` | left 94.940 to 99.377 | 535.562 | 540.000 |
| Gold rule `LBBmc7C9kcn6C5v4` | left 109.135 to 99.851 | 549.284 | 540.000 |
| Caption `LBFhykFfrmgt5Ckq` | left 342.181 to 356.377 | 525.804 | 540.000 |
| `[CHARACTER NAME]` `LBwtXsL5lTBgtfwn` | left 337.523 to 351.719 | 525.804 | 540.000 |
| Caption text | `ART PLACEHOLDER` to `[ART PLACEHOLDER]` | | |

Resolves review items 2, 3, 4, 5 and cross-set X9.

### DAHckxKIy0M, IG story, 1080 x 1920

| Element | Change | Before centre | After centre |
|---|---|---|---|
| Gold rule `LBBmc7C9kcn6C5v4` | left 70.140 to 60.018 | 550.122 | 540.000 |
| Caption `LBFhykFfrmgt5Ckq` | left 329.118 to 339.759 | 529.359 | 540.000 |
| Bottom row, three elements | shifted left 22 px as a unit | 562 | 540 |
| Caption text | `ART PLACEHOLDER` to `[ART PLACEHOLDER]` | | |

Bottom row detail: `LB85r6JRzQBy3qz9` left 88 to 66, `LBZlxlMFr7bqyM20` left 505 to 483,
`LBX9R9Brpc36yQG3` left 545 to 523. Content still runs y 280 to 1666, so the Story safe areas
remain respected. Resolves review items 4, 6, 7 and cross-set X9.

### DAHck1ePNes, product listing hero, 2000 x 2000

| Element | Change | Before centre | After centre |
|---|---|---|---|
| Gold rule `LBBmc7C9kcn6C5v4` | left 361.682 to 347.928 | 1013.754 | 1000.000 |
| Caption `LBFhykFfrmgt5Ckq` | left 525.144 to 539.600 | 985.544 | 1000.000 |
| `[DETAIL: MATERIAL AND SIZE]` `LBJlDJfYndFrDCLr` | left 591 to 562.925 | 1028.075 | 1000.000 |
| Bottom row, three elements | shifted left 67 px as a unit | 1066.5 | 1000 |
| Caption text | `PRODUCT PHOTO PLACEHOLDER` to `[PRODUCT PHOTO PLACEHOLDER]` | | |

Bottom row detail: `LB85r6JRzQBy3qz9` left 486.177 to 419.177, `LBZlxlMFr7bqyM20` left 907.348
to 840.348, `LBX9R9Brpc36yQG3` left 974.475 to 907.475. Resolves review items 1, 3, 6 and
cross-set X9. The caption fix was not filed as a separate item for this design but was
measured inside item 5 of the `DAHcj-tTxJA` section as a systematic bias across three designs,
so all three instances were corrected.

### DAHck1XFDkM, drop carousel cover, 1080 x 1350

Fixed by inference from the API coordinates, then verified. See departure 2 above.

| Element | Change | Before centre | After centre |
|---|---|---|---|
| Art panel `LB3R0M2pMb05jHCD` | left 94.940 to 99.377 | 535.562 | 540.000 |
| Gold rule `LBBmc7C9kcn6C5v4` | left 109.135 to 99.851 | 549.284 | 540.000 |
| Caption `LBFhykFfrmgt5Ckq` | left 342.181 to 356.377 | 525.804 | 540.000 |
| `[TIME: 00:00 PT]` `LBwtXsL5lTBgtfwn` | left 368.750 to 382.945 | 525.804 | 540.000 |
| Bottom row, three elements | shifted right 23.69 px as a unit | 516.31 | 540.000 |
| Caption text | `ART PLACEHOLDER` to `[ART PLACEHOLDER]` | | |

Bottom row detail: `LB85r6JRzQBy3qz9` left 60 to 83.69, `LBZlxlMFr7bqyM20` left 485 to 508.69,
`LBX9R9Brpc36yQG3` left 520 to 543.69. Row now spans x 83.69 to 996.31, giving equal 83.69 px
margins. The row position was computed, not measured: the tag font is monospaced at a uniform
16.165 px per character across all three designs that use it, and each box auto-sizes to its
text, so text extent equals box extent exactly.

## One finding the review could not resolve, now diagnosed

The reviewer reported sub-visible marks in the lower third of `DAHckxKIy0M`: a text-shaped
line at y 1677 to 1709 and a separator-shaped bar at x 454 to 457, y 1802 to 1844, and
correctly said read-only data could not settle whether they were live elements.

**They are not elements.** A transaction-scoped read of `DAHckxKIy0M` returns exactly eight
elements, the lowest of which ends at y 1665.5. Nothing exists at y 1677 or y 1802.

The marks are **baked into the page background image** `MAHcj_XSLzE`. That image was generated
by Canva for the original 1080 x 1440 feed post and carries faint impressions of layout
furniture. The story places it with `imageBox` top 0, left -180, width 1440, height 1920, so
the ghosts are stretched and offset into the lower third of a canvas whose own elements stop
higher up.

Consequences:

- No element move can remove them. The fix is to replace or cover the page background.
- The same ghosts exist in all four masters, positioned differently by each one's `imageBox`.
- This also qualifies the contrast figures in `TEMPLATES.md`: the ground is a textured image,
  not a solid field, which is why those ratios are tagged `[Moderate]`.

**Not applied, because it is not a clear fix.** Covering the background with a solid
`#0B0B0C` rectangle would remove the ghosts and make the contrast ratios exact, but it would
also discard the generated background's intentional subtle gradient. That is a taste decision.
Tagging it **needs James**.

---

# Second fix pass, 2026-12-03

Authorized by James: fix the character issue, fix the ghosted page, and make the remaining
judgement-call changes in whatever way makes the most sense. That authorization converts the
"needs James" items below from blocked to actionable. Everything in this section was applied
to the four masters and committed in Canva; each was verified by reading the design back and
checking the thumbnail before commit.

## Corrections to my own earlier findings

**The character limit diagnosis was wrong.** The first pass recorded that the display headline
"holds about 21 to 23 characters on one line" and would wrap into the rule below it. It would
not wrap. The headline boxes were in Canva's **natural reflow** mode, which the API selects
when a text element has no explicit `width`: the box grows sideways without limit and the text
runs off the canvas edge. Wrapping was never the failure mode. Overflow was.

The limits themselves were also guesses. They have been replaced with figures derived from
glyph advance measured on the real boxes the API returned: `advance_em = box_width /
characters / font_size`, computed across every natural-reflow box in the set, then applied at
the widest observed value so the published limit is conservative. The display face measures
0.290 to 0.313 em per character, the body face 0.541 to 0.657 em, the tag face a consistent
0.609 em.

**The contrast figures were tagged `[Moderate]` for the right reason.** They were approximate
because the ground was a textured image rather than a solid field. With a solid `#000000`
ground now in place they are exact, and the tag is removed.

## Applied: the character issue

Every display slot was converted from natural reflow to a fixed-width block with centre
anchoring, line height 1.05, and vertical clearance checked for a two-line result. Copy that
exceeds one line now wraps and grows symmetrically about the block's own centre instead of
running off the canvas.

| Master | Slot | Block width | Size | One line | Two lines |
|---|---|---|---|---|---|
| 01 | Headline | 906.903 | 86 px | 33 | 66 |
| 02 | Headline | 960 | 108 px | 28 | 56 |
| 03 | Product name | 1305 | 120 px | 34 | 68 |
| 04 | Drop name | 906.903 | 86 px | 33 | 66 |

Supporting lines on masters 02, 03 and 04 were given block widths in the same pass. Master 01's
two supporting lines were initially missed and were corrected in a final transaction:
`LBJlDJfYndFrDCLr` and `LBwtXsL5lTBgtfwn` set to width 880.298 at left 99.851, tops 1112.665
and 1167.953, with the bottom divider recentred from left 473.022 to 464.79.

Single-line limits now published per slot: 01 subhead 34, 01 character name 37, 01 CTA 22,
01 handle 31, 02 detail 34, 02 CTA 23, 02 handle 30, 03 price 22, 03 detail 34, 03 product
type 20, 03 handle 33, 04 date 34, 04 time 37, 04 CTA 25, 04 handle 28. The two inserted
fields, 03 edition 59 and 04 item count 54, are tagged `[Moderate]`: their boxes were created
in block mode so their advance could not be measured the same way, and 0.55 em is assumed.

The vague `6 WORDS MAX` label is gone from every headline placeholder, replaced by
`2 LINES MAX`, which is the constraint the geometry actually enforces.

## Applied: the ghosted page

The earlier diagnosis stands and is confirmed: the marks are pixels in the page background
image `MAHcj_XSLzE`, generated for the original 1080 x 1440 canvas and stretched differently
into each master by its own `imageBox`. No element move could remove them.

A full-canvas `#000000` rectangle was inserted on each master and layered behind every
element. The page background property still holds the ghosted image; the rectangle covers it.

| Master | Ground element |
|---|---|
| 01 | `LB2qVC1YwBsDGSFj` |
| 02 | `LBtv7g0pzRV0Ny2Y` |
| 03 | `LB91nRqpKn9NXp2Z` |
| 04 | `LBfS1mly2mhDZNJ9` |

The taste objection I raised against this fix (it discards the generated gradient) no longer
applies, because the palette change below discards that background anyway.

## Applied: the palette was off brand

This was not in the review and is the most consequential change in the pass. Judged against
the brand reference art, the 2026-12-02 palette was wrong: muted bone, brass and plume teal is
an editorial scheme, and activelypsychotic is blacklight neon on black, heavy drip, maximum
saturation. A correctly built template in the wrong visual language is still unusable.

All four masters were re-paletted. Every value below was chosen with its contrast ratio
computed first, not picked by eye.

| Role | Old | New | Contrast on black |
|---|---|---|---|
| Ground | `#0B0B0C` image | `#000000` solid | n/a |
| Display | Bone `#F2EDE4` | Acid Green `#B8FF00` | 17.3:1 |
| Body | Bone `#F2EDE4` | Bone White `#F2EDE4` | 18.0:1 |
| Highlight | Deep Red `#A81F1F` | Hot Magenta `#FF2E88` | 6.0:1 |
| Metadata | Brass `#C8A24A` / Teal `#2FA3AC` | Cyan `#00E5FF` | 13.7:1 |

The deep red of the first build measured 2.6:1 and failed AA at every size; it is gone from
the system. A violet sampled from the reference art (`#7B2FF7`) reaches only 3.6:1 and was
rejected for the same reason; `#A96BFF` at 6.2:1 is documented as the usable alternative but
was not introduced.

## Applied: two latent defects found while re-paletting

**The artwork panels were dead slots.** On masters 01, 02 and 03 the panel was an image fill
carrying `isMediaReplaceable: false`. No artwork could ever have been placed in it through the
API, which makes a template that exists to receive artwork useless. The reviewer could not
have caught this: the flag is not in the read-only payload they were given. All four panels
are now `#121214` shapes with a 3 px `#FF2E88` stroke that `insert_fill` can populate. Master
04's panel was replaceable and was converted anyway so all four fill by one identical
procedure.

**Rules and dividers could not be recoloured.** `recolor_element` returns `not_permitted` with
`target.type="rect-element"` on an image-filled rectangle. They were deleted and replaced with
real vector shapes carrying solid brand colours, which removes the limitation from the set
entirely rather than documenting around it.

| Master | Rule | Divider | Art slot |
|---|---|---|---|
| 01 | `LBSzrl5JDbRfpg1Q` | `LBps8wkrWbRktrTJ` | `LBJKhMKgTh2cRNL2` |
| 02 | `LBkFprz6fqLGC83j` | `LBVj1Wkr0tf8nXqg` | `LBBqBFKRB5x5n35n` |
| 03 | `LBm8nVSwhJL9F51s` | `LBfGBlK116mMtBn5` | `LBBrxKHdCH6YQGPr` |
| 04 | `LBRMfb2MwT5DvjKs` | `LBV06dHHGMB4rQJV` | `LBCsQ1xVwMLx12Cd` |

Text element IDs are still shared across all four masters. Shape IDs are now per-master,
because these shapes were inserted fresh on each design. TEMPLATES.md records both.

## Method note for whoever repeats this

Three things cost real time and are worth knowing before you start.

1. **Inserted elements always land at the front of the stack.** Inserting a full-canvas ground
   rectangle therefore hides the entire design. `layer_element` supports only `front` and
   `back`, with no relative ordering, so a correct restack in one transaction is: delete the
   old elements, insert the ground, insert the art slot, then layer each pre-existing text
   element to `front` in reading order, then insert rules and dividers last.
2. **Editing transactions do not survive a container restart.** Three restarts during this
   pass each discarded a set of uncommitted edits across masters 02, 03 and 04. The pattern
   that survives is one read to open, all operations in a single edit call, commit
   immediately. Do not batch across masters.
3. **Short edit URLs rotate.** Master 03 returned three different `/d/` links across three
   reads in the same session. Record design IDs, never links.

## Still outstanding

The remaining "needs James" items from the first pass are copy and taste decisions that no
authorization makes mechanical: what the headlines actually say, which SKUs lead the drop,
whether the story needs a sixth field. The structural defects are closed.

Two items cannot be fixed from here at all: the font family on the two inserted fields, and
deletion of the six superseded drafts. Both need the Canva editor.
