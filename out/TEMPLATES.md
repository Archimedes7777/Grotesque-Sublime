# activelypsychotic master templates

Built 2026-12-02 in Canva. Folder: **activelypsychotic Masters**, folder_id `FAHcj3noHK0`,
https://www.canva.com/folder/FAHcj3noHK0

The folder is the reliable entry point. The per-design short links below were issued by the
Canva API during this session and may rotate; the design IDs do not change.

## The four masters

| # | Title | Design ID | Canvas | Edit link |
|---|---|---|---|---|
| 01 | AP Master 01 - IG Feed Post | `DAHcj-tTxJA` | 1080 x 1350 | https://www.canva.com/d/1yLu3XBYOEKYrs1 |
| 02 | AP Master 02 - IG Story | `DAHckxKIy0M` | 1080 x 1920 | https://www.canva.com/d/jgNxxE_YAd-TJ-t |
| 03 | AP Master 03 - Product Listing Hero | `DAHck1ePNes` | 2000 x 2000 | https://www.canva.com/d/5UrlaBI0KWNFpHg |
| 04 | AP Master 04 - Drop Carousel Cover | `DAHck1XFDkM` | 1080 x 1350 | https://www.canva.com/d/_aGngOiI0LWon61 |

Masters 02, 03 and 04 were derived from master 01 by resize and copy rather than generated
separately. That is deliberate: it is the only way to guarantee one palette and one type
system, because the Canva edit API can set text colour but **cannot set font family**. Four
independently generated designs came back with four different fonts and three different
palettes on the first pass, so that approach was abandoned.

## Palette

Every text colour below was read back from the committed designs, not assumed.

| Role | Name | Hex | Used for |
|---|---|---|---|
| Primary text | Bone White | `#F2EDE4` | Display headlines, primary supporting lines, placeholder captions |
| Display accent | Brass | `#C8A24A` | Price, left tag slot, the 2px horizontal rule |
| Secondary accent | Plume Teal | `#2FA3AC` | Handle, secondary supporting lines, edition line |
| Shape fill | Deep Red | approx `#A81F1F` | Artwork and product photo placeholder blocks |
| Ground | Near black | approx `#0B0B0C` | Page background |

### Contrast

Ratios below use the WCAG 2.x relative luminance formula against a nominal `#0B0B0C` ground.

| Foreground | Ratio vs `#0B0B0C` | WCAG AA |
|---|---|---|
| Bone White `#F2EDE4` | 16.6:1 | Passes AA and AAA at any size |
| Brass `#C8A24A` | 8.0:1 | Passes AA and AAA at any size |
| Plume Teal `#2FA3AC` | 6.4:1 | Passes AA at any size |
| Deep Red `#A81F1F` | 2.6:1 | Fails at every size. Shape fill only, never text |
| Bone White on Deep Red | approx 6.3:1 | Passes AA at any size |

**Caveat [Moderate]:** the page background and the placeholder blocks are Canva-generated
**image** fills, not solid colour fields, and they carry a subtle gradient. The ratios above
are therefore computed against the nominal colour, not sampled from rendered pixels. Treat
them as close approximations. The practical rule holds regardless: never set text in Deep Red.

## Type system

Canva exposes fonts by internal reference, not by name, so the refs are recorded here as the
authoritative identifier.

| Role | Font ref | Size range across the set | Treatment |
|---|---|---|---|
| Display | `YAEp6dEg5M8` | 132 to 196 px | Bold, uppercase, line height 1.0 |
| Body / supporting | `YAD1aU3sLnI` | 36 to 88 px | Letter spacing 0.07 |
| Tag / handle | `YAFdJkvp3-k` | 26 to 40 px | Medium weight, letter spacing 0.01 |
| Placeholder caption | `YACgEev4gKc` | 41 to 61 px | Sits on the artwork block |

**Known inconsistency:** two fields had to be inserted rather than inherited, because the
master had no spare element for them. They carry Canva's default font ref `YACgEZ1cb1Q`:

- `[EDITION: LIMITED RUN OF 00]` on master 03
- `[ITEM COUNT: 00 PIECES]` on master 04

Their colour and size were matched to the system but their typeface was not, because the API
cannot change it. Fixing this takes two clicks each in the Canva editor: select the element,
set the font to match the tag font used by the handle on the same design.

## Element map

All four masters inherit the same page ID and the same element locator IDs, because they
descend from one master. This is what makes a scripted fill run possible.

Page ID on every master: `PBxNNkyTSVJ6J4Q9`

| Slot | Locator ID | Type |
|---|---|---|
| Artwork / product block | `PBxNNkyTSVJ6J4Q9-LB3R0M2pMb05jHCD` | rect, image fill |
| Placeholder caption | `PBxNNkyTSVJ6J4Q9-LBFhykFfrmgt5Ckq` | text |
| Display headline | `PBxNNkyTSVJ6J4Q9-LBLlpl1hbCMwkxRJ` | text |
| Horizontal rule | `PBxNNkyTSVJ6J4Q9-LBBmc7C9kcn6C5v4` | rect, image fill |
| Supporting line A | `PBxNNkyTSVJ6J4Q9-LBJlDJfYndFrDCLr` | text |
| Supporting line B | `PBxNNkyTSVJ6J4Q9-LBwtXsL5lTBgtfwn` | text (deleted on master 02) |
| Left tag slot | `PBxNNkyTSVJ6J4Q9-LB85r6JRzQBy3qz9` | text |
| Divider bar | `PBxNNkyTSVJ6J4Q9-LBZlxlMFr7bqyM20` | rect, image fill |
| Handle slot | `PBxNNkyTSVJ6J4Q9-LBX9R9Brpc36yQG3` | text |

## Placeholder fields by master

### Master 01, IG feed post, `DAHcj-tTxJA`

| Field | Locator ID | Colour |
|---|---|---|
| `[ART PLACEHOLDER]` | `...-LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[HEADLINE: 6 WORDS MAX]` | `...-LBLlpl1hbCMwkxRJ` | `#F2EDE4` |
| `[SUBHEAD: ONE SENTENCE]` | `...-LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[CHARACTER NAME]` | `...-LBwtXsL5lTBgtfwn` | `#2FA3AC` |
| `[CTA: LINK IN BIO]` | `...-LB85r6JRzQBy3qz9` | `#C8A24A` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `...-LBX9R9Brpc36yQG3` | `#2FA3AC` |

### Master 02, IG story, `DAHckxKIy0M`

Content occupies y=280 to y=1636 on a 1920 canvas, clearing the 250 px interface bands at
top and bottom. Keep any added element inside that range.

| Field | Locator ID | Colour |
|---|---|---|
| `[ART PLACEHOLDER]` | `...-LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[STORY HEADLINE]` | `...-LBLlpl1hbCMwkxRJ` | `#F2EDE4` |
| `[DETAIL LINE]` | `...-LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[SWIPE UP OR TAP CTA]` | `...-LB85r6JRzQBy3qz9` | `#C8A24A` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `...-LBX9R9Brpc36yQG3` | `#2FA3AC` |

Supporting line B was deleted on this master; the story carries four fields, not five.

### Master 03, product listing hero, `DAHck1ePNes`

| Field | Locator ID | Colour |
|---|---|---|
| `[PRODUCT PHOTO PLACEHOLDER]` | `...-LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[PRODUCT NAME]` | `...-LBLlpl1hbCMwkxRJ` | `#F2EDE4` |
| `[PRICE: $00]` | `...-LBwtXsL5lTBgtfwn` | `#C8A24A`, 88 px |
| `[DETAIL: MATERIAL AND SIZE]` | `...-LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[EDITION: LIMITED RUN OF 00]` | `...-LBhPJG8HKk1g1yZd` | `#2FA3AC`, non-system font |
| `[PRODUCT TYPE]` | `...-LB85r6JRzQBy3qz9` | `#C8A24A` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `...-LBX9R9Brpc36yQG3` | `#2FA3AC` |

`[PRODUCT TYPE]` takes one of: TEE, STICKER, PIN, PATCH, PRINT. The full list was not written
into the placeholder because the string overflowed the element at the inherited font size.

### Master 04, drop carousel cover, `DAHck1XFDkM`

| Field | Locator ID | Colour |
|---|---|---|
| `[ART PLACEHOLDER]` | `...-LBFhykFfrmgt5Ckq` | `#F2EDE4` |
| `[DROP NAME]` | `...-LBLlpl1hbCMwkxRJ` | `#F2EDE4` |
| `[DROP DATE: MONTH 00]` | `...-LBJlDJfYndFrDCLr` | `#F2EDE4` |
| `[TIME: 00:00 PT]` | `...-LBwtXsL5lTBgtfwn` | `#2FA3AC` |
| `[ITEM COUNT: 00 PIECES]` | `...-LBzq03t3YJYLW29z` | `#F2EDE4`, non-system font |
| `[SWIPE FOR THE FULL DROP]` | `...-LB85r6JRzQBy3qz9` | `#C8A24A` |
| `[HANDLE: @ACTIVELYPSYCHOTIC]` | `...-LBX9R9Brpc36yQG3` | `#2FA3AC` |

## Fill procedure

Written so a smaller model can follow it without judgement calls. Never edit a master in
place; always work on a copy.

**Step 0. Load the tools.** The Canva MCP schemas are deferred. Call `ToolSearch` with
`select:mcp__Canva__copy-design,mcp__Canva__read-design,mcp__Canva__edit-design,mcp__Canva__move-item-to-folder,mcp__Canva__upload-asset-from-url`
Every Canva call requires a `user_intent` string.

**Step 1. Copy the master.** `copy-design` with the `design_id` of the master you need.
Record the new `design_id` from the response. The copy keeps the same locator IDs as the
master, which is what makes step 3 safe.

**Step 2. Open a transaction.** `read-design` on the new design with `open_transaction: true`
and `filter.fields` of `["design_content"]`. Record the `transaction_id`. Confirm that the
locator IDs in the response match the table above. If they do not, use the ones in the
response, matching slots by their current placeholder text.

> Transactions expire. If a later call returns "Editing transaction not found", simply repeat
> step 2 to get a fresh `transaction_id` and continue. Nothing is lost; uncommitted edits are
> discarded, so re-apply them.

**Step 3. Replace the text.** One `edit-design` call with `finalize: "keep_open"`,
`page_index: 1`, and one `replace_text` operation per field, each with the locator ID from
the table and the real copy. Do not change colours or sizes; the system is already set.

**Step 4. Place the artwork, if any.** `upload-asset-from-url` with a public HTTPS URL to get
an `asset_id`, then in an `edit-design` call apply `update_fill` to
`PBxNNkyTSVJ6J4Q9-LB3R0M2pMb05jHCD` with that `asset_id`, `asset_type: "image"` and real
`alt_text`. Then `delete_element` on `PBxNNkyTSVJ6J4Q9-LBFhykFfrmgt5Ckq` so the caption does
not sit on top of the artwork.

**Step 5. Verify before saving.** `read-design` on the design with the `transaction_id` and
`filter.fields` of `["design_content", "thumbnails"]`. Check two things: that every bracketed
placeholder is gone, and that no two elements overlap. Compare each element's `top` plus
`height` against the `top` of the element below it. Longer real copy than the placeholder is
the usual cause of an overlap.

**Step 6. Fix, then commit.** Correct any overlap with `position_element`. When the thumbnail
is right, call `edit-design` with `finalize: "commit"` and no operations. A commit cannot be
undone.

**Step 7. File and report.** `move-item-to-folder` into the output folder, then report the
design ID and the edit link.

## Known limitations

1. **Font family cannot be set through the API.** `edit-design` has no font family parameter.
   The two inserted fields noted above therefore carry Canva's default typeface. Fix in the
   editor.
2. **Image-filled rectangles cannot be recoloured.** `recolor_element` returns
   `not_permitted` with `target.type="rect-element"` for the artwork block, the rule and the
   divider, because their fill is an image rather than a solid colour. Their colours are as
   generated and can only be changed in the Canva editor.
3. **The brand kit was not applied.** A brand kit exists on the account
   (`brand_kit_id kAF5ppZL_rs`) but `list-brand-kits` returns only its ID, with no palette or
   font data, so there was nothing to apply or document. If it holds a palette you prefer,
   the master can be regenerated against it and the other three re-derived.
4. **The page background carries ghost artifacts.** The background image `MAHcj_XSLzE` was
   generated for the original 1080 x 1440 feed post and holds faint impressions of layout
   furniture. Each master places it at a different scale and offset, so the ghosts land in
   different places; they are most visible in the lower third of master 02. They are pixels in
   the image, not elements, so no element edit removes them. Covering the page with a solid
   `#0B0B0C` rectangle layered to the back would remove them and make the contrast ratios
   above exact, at the cost of the generated background's subtle gradient. Not done, because
   that is a taste decision.
5. **Superseded drafts remain in your Canva account at root level.** The MCP connector has no
   delete tool, so these were moved out of the masters folder but could not be removed. Delete
   them manually: `DAHcj9m8RhE`, `DAHcjwbZxIo`, `DAHcj3n_k1k`, `DAHcj4ow7d0`, `DAHcj6cfB78`,
   `DAHcj2mxvm8`.

## Review

An independent check of these four designs, performed by a reviewer that was given only the
design IDs and none of the build reasoning, is in `FEEDBACK.md`. It returned 11 clear fixes
and 23 items needing your judgement.

**All 11 clear fixes have been applied and verified**, and the applied-fix log at the end of
`FEEDBACK.md` records every coordinate changed. In summary: the gold rule, the artwork panel,
the artwork caption and several centred lines were each off the centre axis by 4 to 67 px in a
consistent leftward or rightward bias inherited from the original generation, and the image
placeholder was the only one of 22 fields not wrapped in square brackets. Both classes are now
corrected across all four masters, which is why the field tables above show
`[ART PLACEHOLDER]` rather than `ART PLACEHOLDER`.

The 23 remaining items are yours to decide. The most consequential, and the one to read first,
is that **the display headline slot holds about 21 to 23 characters on one line** while master
01's own label reads "6 WORDS MAX", which is roughly 35 characters. Vertical clearance below
the headline is 22 to 45 px against the 150 to 230 px a wrapped second line needs, so longer
copy collides with the rule beneath it rather than wrapping safely. Decide a real character
limit per slot before the first fill run.
