# activelypsychotic master templates

Built 2026-12-02, re-paletted to the brand and repaired 2026-12-03, in Canva.
Folder: **activelypsychotic Masters**, folder_id `FAHcj3noHK0`,
https://www.canva.com/folder/FAHcj3noHK0

The folder is the only reliable entry point. **Per-design short links rotate.** The Canva API
issued a different `edit_url` on every read of the same design during this session, so any
short link written down here would be stale by the time you used it. Design IDs do not change.
Open the folder, or open a design by ID from the Canva app.

## The four masters

| # | Title | Design ID | Canvas |
|---|---|---|---|
| 01 | AP Master 01 - IG Feed Post | `DAHcj-tTxJA` | 1080 x 1350 |
| 02 | AP Master 02 - IG Story | `DAHckxKIy0M` | 1080 x 1920 |
| 03 | AP Master 03 - Product Listing Hero | `DAHck1ePNes` | 2000 x 2000 |
| 04 | AP Master 04 - Drop Carousel Cover | `DAHck1XFDkM` | 1080 x 1350 |

Masters 02, 03 and 04 were derived from master 01 by resize and copy rather than generated
separately. That is deliberate: it is the only way to guarantee one palette and one type
system, because the Canva edit API can set text colour but **cannot set font family**. Four
independently generated designs came back with four different fonts and three different
palettes on the first pass, so that approach was abandoned.

## Palette

The muted editorial palette of the 2026-12-02 build (bone, brass, plume teal on near-black)
was **wrong for this brand** and has been replaced. `activelypsychotic` is blacklight neon on
pure black: acid green, hot magenta and cyan, heavy drip, maximum saturation. Every colour
below was read back from the committed designs, not assumed.

| Role | Name | Hex | Used for |
|---|---|---|---|
| Ground | Pure Black | `#000000` | Full-canvas ground rectangle on every master |
| Display | Acid Green | `#B8FF00` | Headline, drop name, product name |
| Body | Bone White | `#F2EDE4` | Subhead, detail lines, slot labels |
| Highlight | Hot Magenta | `#FF2E88` | Character name, price, drop time, horizontal rules, slot borders |
| Metadata | Cyan | `#00E5FF` | CTA, handle, product type, edition, item count, bottom dividers |
| Slot fill | Slot Graphite | `#121214` | Interior of the art and product photo slots |

### Contrast

Ratios use the WCAG 2.x relative luminance formula. Unlike the 2026-12-02 build these are
**exact, not approximate**, because the ground is now a solid `#000000` rectangle rather than
a gradient image fill.

| Foreground | Ratio vs `#000000` | WCAG AA |
|---|---|---|
| Bone White `#F2EDE4` | 18.0:1 | Passes AA and AAA at any size |
| Acid Green `#B8FF00` | 17.3:1 | Passes AA and AAA at any size |
| Cyan `#00E5FF` | 13.7:1 | Passes AA and AAA at any size |
| Hot Magenta `#FF2E88` | 6.0:1 | Passes AA at any size, fails AAA for normal text |
| Slot Graphite `#121214` | 1.1:1 | Fill only. Never text. Its edge is carried by a 3 px magenta stroke, not by its own contrast |
| Bone White on Slot Graphite | 16.2:1 | Passes AA and AAA at any size |

Every colour that carries text passes AA at every size. The Deep Red of the previous build,
which failed at 2.6:1, is gone from the system.

> A violet (`#7B2FF7`) appears in the reference art but was left out of the system: it reaches
> only 3.6:1 on black, which fails AA for normal text. If you want violet in the set, use
> `#A96BFF`, which measures 6.2:1 and passes.

## Type system

Canva exposes fonts by internal reference, not by name, so the refs are the authoritative
identifier.

| Role | Font ref | Sizes in the set | Treatment |
|---|---|---|---|
| Display | `YAEp6dEg5M8` | 86, 108, 120 px | Bold, uppercase, line height 1.05, centre anchored |
| Body / supporting | `YAD1aU3sLnI` | 36 to 88 px | Letter spacing 0.07 |
| Tag / handle | `YAFdJkvp3-k` | 26 to 40 px | Medium weight, letter spacing 0.01 |
| Slot label | `YACgEev4gKc` | 41 to 61 px | Sits inside the art slot, deleted on fill |

**Known inconsistency:** two fields were inserted rather than inherited and carry Canva's
default font ref `YACgEZ1cb1Q`: `[EDITION: LIMITED RUN OF 00]` on master 03 and
`[ITEM COUNT: 00 PIECES]` on master 04. Their colour and size match the system, their typeface
does not, and the API cannot change it. Two clicks each in the Canva editor fixes it: select
the element, set its font to match the handle on the same design.

## Character limits

This replaces the vague "6 WORDS MAX" label, which was the headline defect in the 2026-12-02
build. The limits are derived from glyph advance measured on the real text boxes returned by
the API, not estimated by eye.

Method: for each font, advance per character was computed as `box_width / characters /
font_size` across every natural-reflow box in the set. The display face measured 0.290 to
0.313 em and the body face 0.541 to 0.657 em. The **widest** observed value is used below, so
the limits are conservative: real copy in ordinary mixed uppercase will usually fit a little
more, never less.

Every display slot is now a fixed-width block with centre anchoring, so copy **wraps** to a
second line instead of running off the canvas edge, and the block grows symmetrically about
its own centre. Vertical clearance was checked for the two-line case on all four.

| Master | Slot | Per line | Two lines | Note |
|---|---|---|---|---|
| 01 | Headline | 33 | **66** | 86 px, block width 906.9 |
| 02 | Headline | 28 | **56** | 108 px, block width 960 |
| 03 | Product name | 34 | **68** | 120 px, block width 1305 |
| 04 | Drop name | 33 | **66** | 86 px, block width 906.9 |

Supporting slots are single line. Exceeding these wraps to a second line, which will collide
with the element below; shorten the copy instead.

| Master | Slot | Limit |
|---|---|---|
| 01 | Subhead | 34 |
| 01 | Character name | 37 |
| 01 | CTA / handle | 22 / 31 |
| 02 | Detail line | 34 |
| 02 | CTA / handle | 23 / 30 |
| 03 | Price | 22 |
| 03 | Detail | 34 |
| 03 | Edition | 59 [Moderate] |
| 03 | Product type / handle | 20 / 33 |
| 04 | Drop date | 34 |
| 04 | Drop time | 37 |
| 04 | Item count | 54 [Moderate] |
| 04 | CTA / handle | 25 / 28 |

The two `[Moderate]` figures are the inserted fields on the non-system font, whose advance
could not be measured the same way because their boxes were created in block mode. They assume
0.55 em and should be treated as indicative.

## Element map

The **text** elements share locator IDs across all four masters, because they descend from one
master. The **shape** elements do not: the grounds, slots, rules and dividers were inserted
fresh on each master on 2026-12-03 and each has its own ID. The old claim that every ID is
shared is no longer true.

Page ID on every master: `PBxNNkyTSVJ6J4Q9`. Prefix every locator ID below with it.

Shared text IDs:

| Slot | Element ID |
|---|---|
| Slot label | `LBFhykFfrmgt5Ckq` |
| Display headline | `LBLlpl1hbCMwkxRJ` |
| Supporting line A | `LBJlDJfYndFrDCLr` |
| Supporting line B | `LBwtXsL5lTBgtfwn` (absent on master 02) |
| Left tag slot | `LB85r6JRzQBy3qz9` |
| Handle slot | `LBX9R9Brpc36yQG3` |
| Inserted field | `LBhPJG8HKk1g1yZd` (03), `LBzq03t3YJYLW29z` (04) |

Per-master shape IDs:

| Shape | 01 | 02 | 03 | 04 |
|---|---|---|---|---|
| Ground | `LB2qVC1YwBsDGSFj` | `LBtv7g0pzRV0Ny2Y` | `LB91nRqpKn9NXp2Z` | `LBfS1mly2mhDZNJ9` |
| Art / photo slot | `LBJKhMKgTh2cRNL2` | `LBBqBFKRB5x5n35n` | `LBBrxKHdCH6YQGPr` | `LBCsQ1xVwMLx12Cd` |
| Horizontal rule | `LBSzrl5JDbRfpg1Q` | `LBkFprz6fqLGC83j` | `LBm8nVSwhJL9F51s` | `LBRMfb2MwT5DvjKs` |
| Bottom divider | `LBps8wkrWbRktrTJ` | `LBVj1Wkr0tf8nXqg` | `LBfGBlK116mMtBn5` | `LBV06dHHGMB4rQJV` |

Slot geometry, for `insert_fill` during a fill run:

| Master | Slot top | left | width | height |
|---|---|---|---|---|
| 01 | 51.021 | 99.377 | 881.245 | 760 |
| 02 | 279.552 | 59.501 | 960.997 | 893.831 |
| 03 | 75.587 | 347.226 | 1305.549 | 1214.301 |
| 04 | 51.021 | 99.377 | 881.245 | 760 |

## Placeholder fields by master

### Master 01, IG feed post, `DAHcj-tTxJA`

| Field | Element ID | Colour |
|---|---|---|
| `[ART SLOT 881 x 760]` | `LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[HEADLINE 2 LINES MAX]` | `LBLlpl1hbCMwkxRJ` | `#B8FF00` |
| `[SUBHEAD: ONE SENTENCE]` | `LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[CHARACTER NAME]` | `LBwtXsL5lTBgtfwn` | `#FF2E88` |
| `[CTA: LINK IN BIO]` | `LB85r6JRzQBy3qz9` | `#00E5FF` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `LBX9R9Brpc36yQG3` | `#00E5FF` |

### Master 02, IG story, `DAHckxKIy0M`

Content occupies y=280 to y=1666 on a 1920 canvas, clearing the roughly 250 px interface bands
at top and bottom. Keep any added element inside that range.

| Field | Element ID | Colour |
|---|---|---|
| `[ART SLOT 961 x 894]` | `LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[HEADLINE 2 LINES MAX]` | `LBLlpl1hbCMwkxRJ` | `#B8FF00` |
| `[DETAIL LINE]` | `LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[SWIPE UP OR TAP CTA]` | `LB85r6JRzQBy3qz9` | `#00E5FF` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `LBX9R9Brpc36yQG3` | `#00E5FF` |

The story carries five fields, not six: supporting line B does not exist on this master.

### Master 03, product listing hero, `DAHck1ePNes`

| Field | Element ID | Colour |
|---|---|---|
| `[PRODUCT PHOTO SLOT 1306 x 1214]` | `LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[PRODUCT NAME 2 LINES MAX]` | `LBLlpl1hbCMwkxRJ` | `#B8FF00` |
| `[PRICE: $00]` | `LBwtXsL5lTBgtfwn` | `#FF2E88`, 88 px |
| `[DETAIL: MATERIAL AND SIZE]` | `LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[EDITION: LIMITED RUN OF 00]` | `LBhPJG8HKk1g1yZd` | `#00E5FF`, non-system font |
| `[PRODUCT TYPE]` | `LB85r6JRzQBy3qz9` | `#00E5FF` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `LBX9R9Brpc36yQG3` | `#00E5FF` |

`[PRODUCT TYPE]` takes one of: TEE, STICKER, PIN, PATCH, PRINT. The full list is not written
into the placeholder because at 20 characters it does not fit the slot.

### Master 04, drop carousel cover, `DAHck1XFDkM`

| Field | Element ID | Colour |
|---|---|---|
| `[ART SLOT 881 x 760]` | `LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[DROP NAME 2 LINES MAX]` | `LBLlpl1hbCMwkxRJ` | `#B8FF00` |
| `[DROP DATE: MONTH 00]` | `LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[TIME: 00:00 PT]` | `LBwtXsL5lTBgtfwn` | `#FF2E88` |
| `[ITEM COUNT: 00 PIECES]` | `LBzq03t3YJYLW29z` | `#00E5FF`, non-system font |
| `[SWIPE FOR THE FULL DROP]` | `LB85r6JRzQBy3qz9` | `#00E5FF` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `LBX9R9Brpc36yQG3` | `#00E5FF` |

## Fill procedure

Written so a smaller model can follow it without judgement calls. Never edit a master in
place; always work on a copy.

**Step 0. Load the tools.** The Canva MCP schemas are deferred. Call `ToolSearch` with
`select:mcp__Canva__copy-design,mcp__Canva__read-design,mcp__Canva__edit-design,mcp__Canva__move-item-to-folder,mcp__Canva__upload-asset-from-url`
Every Canva call requires a `user_intent` string.

**Step 1. Copy the master.** `copy-design` with the `design_id` of the master you need. Record
the new `design_id` from the response.

**Step 2. Open a transaction.** `read-design` on the new design with `open_transaction: true`
and `filter.fields` of `["design_content"]`. Record the `transaction_id` and the actual
element IDs from the response; a copy may renumber shapes.

> **Transactions do not survive a container restart or a long pause.** If any call returns
> "Editing transaction not found", every uncommitted edit in it is gone. Repeat step 2 for a
> fresh `transaction_id` and re-apply. Keep the gap between opening and committing as short as
> possible: send all operations in one call, then commit in the next.

**Step 3. Check the copy length first.** Compare each string against the character limits
table above before writing anything. Shorten over-length copy now, not after it collides.

**Step 4. Replace the text.** One `edit-design` call with `finalize: "keep_open"`,
`page_index: 1`, and one `replace_text` operation per field. Do not change colours or sizes;
the system is already set.

**Step 5. Place the artwork, if any.** `upload-asset-from-url` with a public HTTPS URL to get
an `asset_id`. Then in one `edit-design` call: `insert_fill` with that `asset_id`,
`asset_type: "image"`, real `alt_text`, and the slot's top, left, width and height from the
geometry table; `delete_element` on the slot label `LBFhykFfrmgt5Ckq`; `delete_element` on the
slot shape. Then `layer_element` each text element to `front` in reading order, because an
inserted fill lands on top of everything.

**Step 6. Verify before saving.** `read-design` with the `transaction_id` and `filter.fields`
of `["design_content", "thumbnails"]`. Check that every bracketed placeholder is gone, that no
element's `top` plus `height` exceeds the `top` of the element below it, and that no display
block grew to a third line.

**Step 7. Fix, then commit.** Correct any overlap with `position_element`. When the thumbnail
is right, call `edit-design` with `finalize: "commit"` and no operations. A commit cannot be
undone.

**Step 8. File and report.** `move-item-to-folder` into the output folder, then report the
design ID. Do not report a short link; they rotate.

## Known limitations

1. **Font family cannot be set through the API.** `edit-design` has no font family parameter.
   The two inserted fields noted above therefore carry Canva's default typeface. Fix in the
   editor.
2. **Editing transactions are lost on a container restart.** Three restarts during the
   2026-12-03 session each discarded a set of uncommitted edits. This is why the fill
   procedure sends all operations in one call.
3. **The brand kit was not applied.** A brand kit exists on the account
   (`brand_kit_id kAF5ppZL_rs`) but `list-brand-kits` returns only its ID, with no palette or
   font data, so there was nothing to apply. The neon palette above was derived from the
   supplied reference art instead, with contrast computed per colour.
4. **No master exposes autofill data fields.** `update_autofill_field` exists and the masters
   are fixed-page designs, so tagging is possible, but none is tagged yet. Until that is done,
   bulk fill from a spreadsheet is not available and each asset must be filled by the
   procedure above.
5. **Superseded drafts remain in your Canva account at root level.** The MCP connector has no
   delete tool, so these were moved out of the masters folder but could not be removed. Delete
   them manually: `DAHcj9m8RhE`, `DAHcjwbZxIo`, `DAHcj3n_k1k`, `DAHcj4ow7d0`, `DAHcj6cfB78`,
   `DAHcj2mxvm8`.

### Limitations resolved on 2026-12-03

- **Ghost artifacts in the page background.** The generated background image `MAHcj_XSLzE` was
  sized for the original 1080 x 1440 canvas and carried faint impressions of layout furniture,
  landing differently on each master. A solid `#000000` rectangle now covers each canvas,
  layered behind every element. The ghosts are gone and the contrast figures above are exact.
- **Image-filled rectangles could not be recoloured.** `recolor_element` returned
  `not_permitted` with `target.type="rect-element"` on the rules and dividers. They have been
  replaced with real vector shapes carrying solid brand colours, so the restriction no longer
  applies to anything in the set.
- **The artwork panels were dead slots.** On masters 01, 02 and 03 the panel was an image fill
  with `isMediaReplaceable: false`, so no artwork could ever be placed in it through the API.
  All four are now marked slots that the fill procedure can populate with `insert_fill`.

## Review

An independent check of these four designs, performed by a reviewer given only the design IDs
and none of the build reasoning, is in `FEEDBACK.md`, along with the log of every fix applied.
