# activelypsychotic: Shop Structure, Launch Catalog, and Unit Economics

Research-only plan. Nothing was purchased, ordered, listed, published, or submitted. No vendor was contacted. All figures are as published or as summarized by the sources cited, accessed 2026-12-02. A verification pass on 2026-12-03 re-read the load-bearing figures on the vendors' and platforms' own pages; see `## Verification pass 2026-12-03` at the end for what was confirmed, corrected and still missing.

**Confidence tags.** Unmarked figures are high confidence (vendor or platform page, read through search result summaries). `[Moderate]` = vendor page summarized but not opened directly, or two primary sources disagree. `[Low]` = single secondary source, or a figure modeled by me from a rate table. `[Unverified]` = could not confirm from any source and is an assumption. A citation carrying an access date of 2026-12-03 was read on the vendor's or platform's own page, in the page's own text or page source, and is primary.

**Research limitation, as it now stands.** The 2026-12-02 pass had search only: direct fetches to every vendor and platform domain were refused, so each figure came from a search-result summary rather than from the page. On 2026-12-03 the network policy was changed and a fixed set of hosts became reachable, so the priority figures were re-read at the source. What is still out of reach, and why:

- `wizardpins.com` (no `www`): `www.wizardpins.com` answers with an HTTP 301 to the apex host (`x-redirect-reason: canonical_host_redirection`), and the apex is not an allowed host, so the tunnel is refused.
- `www.facebook.com` and `business.facebook.com`: not allowed hosts, so no first-party Meta page could be read.
- `www.killeracid.com`: reachable, but it answers this session only with a Cloudflare bot challenge (HTTP 403, `cf-mitigated: challenge`), and the apex `killeracid.com` used in section 1's links is not an allowed host. Section 1 is therefore unchanged from the 2026-12-02 pass.
- Patch vendors and the San Diego screen printers: none of their domains is an allowed host, so nothing in those two subsections was re-checked.
- Per-size prices on Printful's poster page and per-quantity prices on Sticker Mule's are drawn by page scripts and are absent from the page text and page source, so fetching the page does not reveal them.

---

## 1. Killer Acid shop structure (reference only)

**Answer.** The reference model is a five-category shop with one deep category (apparel) and four shallow, low-price accessory categories, organized by object type rather than by artwork or theme, with two cross-cutting merchandising collections ("New Arrivals", "Latest Drops") that carry the drop signal and one ("Full Price Products") that separates current stock from markdown. Limited runs are signalled by sell-through and by the sale/full-price split, not by stated edition sizes. Accessory volume is driven by quantity-break promotions, not by accessory-only orders.

This section describes merchandising architecture only. No artwork, character, name, or design direction is taken from the reference brand.

### Category structure

| Category | Collection URL pattern observed | Approximate depth | Observed price range (USD) |
|---|---|---|---|
| Apparel: short sleeve tees | `/collections/short-sleeves`, `/collections/clothing` (paginated to at least page 2) | Deepest category; paginates | approx. $25 to $50; examples: Blue Head Pocket T-Shirt $40 (from $50), Third Eye Cat Jacquard T-Shirt $40 on sale [Moderate] |
| Apparel: knits, hoodies, outerwear | `/collections/clothing` | Mid depth | Knit sweaters approx. $70 to $95; full-zip hoodies $95; one sherpa jacket $140 [Moderate] |
| Stickers | `/collections/stickers` (paginated to page 2) | Shallow but paginates, so roughly 20 to 40 SKUs [Low] | $4.99 and $7.99 observed; one XL holographic sticker $8 [Moderate] |
| Buttons, patches, pins | `/collections/buttons-patches-pins` (paginated to page 2) | Shallow, roughly 20 to 40 SKUs [Low] | approx. $6.99 to $14.99 [Moderate] |
| Prints and accessories | surfaced inside `/collections/new-stuff` ("new t-shirts, hoodies, prints, stickers, and accessories") | Shallowest | not observed [Unverified] |

Sources: [All Things to Wear](https://killeracid.com/collections/things-to-wear), [Psychedelic Clothing](https://killeracid.com/collections/clothing), [Graphic Tees](https://killeracid.com/collections/short-sleeves), [Stickers](https://killeracid.com/collections/stickers?page=2), [Buttons, Patches & Pins](https://killeracid.com/collections/buttons-patches-pins), [New Arrivals](https://killeracid.com/collections/new-stuff?page=3), [Latest Drops](https://killeracid.com/collections/the-latest-home-page), [Full Price Products](https://killeracid.com/collections/full-price-products), [Classics](https://killeracid.com/collections/classics-from-killer-acid), [Wholesale](https://killeracid.com/collections/wholesale). All accessed 2026-12-02. Exact per-collection SKU counts could not be read because only collection titles and fragments were returned, so the depth column is an inference from pagination, tagged [Low].

### Collection naming and organization

Three distinct collection layers are visible, and this is the part worth copying:

1. **Object-type collections** (`short-sleeves`, `stickers`, `buttons-patches-pins`, `clothing`). These are the browse spine. Naming is plain and functional.
2. **Recency collections** (`new-stuff` titled "New Arrivals", `the-latest-home-page` titled "Latest Drops"). The same product appears here and in its object-type collection. This is how a drop is announced without restructuring the catalog.
3. **Price-state collections** (`full-price-products`, paginated to at least page 3; and an implied sale set, since many items show a struck-through original). This separates current-season from markdown without a separate outlet store.

A fourth layer, `wholesale`, exists as a gated collection. Third-party stockists carry a subset (Urban Outfitters, Strange Ways, Blue Tomato, and a Faire wholesale listing), which means the retail shop is not the only channel. Sources: [Urban Outfitters brand page](https://www.urbanoutfitters.com/brands/killer-acid), [Strange Ways](https://www.strange-ways.com/collections/killer-acid), [Faire](https://www.faire.com/brand/b_809kxzlzlj), accessed 2026-12-02.

### Drop cadence and scarcity signalling

- **Cadence could not be measured.** No dated release history was retrievable. The existence of both a "New Arrivals" and a separate "Latest Drops" collection, plus a "Classics" collection for perennials, implies a rolling-release model (continuous additions with a stable core) rather than discrete seasonal collections. `[Low]`
- **Scarcity is signalled by stock state, not edition numbering.** At least one third-party listing was marked sold out. No "edition of N" language was observed anywhere. Inference: limited runs are communicated as sold-out and as presence/absence from "Full Price Products", which is the cheapest possible scarcity mechanism because it requires no numbering discipline. `[Moderate]`
- **Accessories are promoted as quantity breaks, not as single sales.** Observed: "buy 5, get 1 free" across stickers, pins and patches, and a "Free Summer Sticker Pack when you spend $20" threshold promotion (that specific promotion is time-expired). This is the single most economically important structural feature to copy, and section 3 shows why: at these price points a single accessory shipped alone does not clear its own shipping and payment fees. Source: [Stickers collection](https://killeracid.com/collections/stickers?page=2), accessed 2026-12-02.

### What to carry over, and what not to

Carry over: object-type browse spine; a recency collection that doubles as the drop announcement; a full-price / sale split; accessory bundling and an order-value threshold; a small perennial "core" set that never goes on sale.

Do not carry over: the apparel depth. The reference shop's roughly 40-plus apparel SKUs across tees, knits, hoodies and outerwear reflect years of accumulated winners. A launch catalog at that depth would multiply minimum-order cash outlay without evidence of which characters sell.

---

## 2. Launch catalog: 9 SKUs

**Answer.** Nine SKUs: two entry accessories, five core items, two premium items. Bob Frapples carries the entry and core tier because an apple skull reads at sticker and pin scale. Sir Drew Peacock carries the premium tier because a full-body adult-male-size chimera needs print area to read at all, which is exactly the constraint that justifies the higher price points. Both characters appear in the bundle.

| # | SKU code | Working name | Format | Tier | Tier rationale |
|---|---|---|---|---|---|
| 1 | BF-STK-01 | Bob Frapples Apple Skull Sticker | 3 x 3 in die-cut vinyl sticker | Entry | Lowest-cost impulse item and the cheapest way to put the character in circulation. Doubles as the free gift at an order-value threshold (reference-shop pattern). Single-character silhouette survives reduction to 3 in. |
| 2 | BF-STK-PK3 | Three-Sticker Set (Bob Frapples, Sir Drew Peacock, Specimen Crest) | Three 3 x 3 in die-cut vinyl stickers, sleeved | Entry | Raises accessory order value from $5 to $12 while shipping in the same letter-rate envelope. The "Specimen Crest" is a neutral descriptor mark, not a character, so it can later be reused as a brand device. |
| 3 | BF-TEE-01 | Bob Frapples One-Colour Tee | Unisex tee, single-colour front print | Core | The volume SKU. Deliberately specified as one colour so that the screen-print path is actually viable; this is the SKU where the production fork in section 3 is real. |
| 4 | DP-TEE-01 | Sir Drew Peacock, Full Plumage Tee | Unisex tee, full-colour large front print (DTG) | Core | A collage chimera has an uncountable colour count, so screen printing it at launch volume is not economic. DTG makes colour count free. Priced $4 above the one-colour tee to recover the larger print and to signal the art. |
| 5 | BF-PIN-01 | Bob Frapples Soft Enamel Pin | 1.25 in soft enamel pin, backing card | Core | Highest-margin physical object per unit of shelf space and the standard collector entry point for this brand category. Requires a real minimum order, so it is a commitment SKU, not a test SKU. |
| 6 | DP-PAT-01 | Sir Drew Peacock Embroidered Patch | 3 in embroidered patch, iron-on backing, backing card | Core | Reaches the jacket-and-tote buyer who will not wear a graphic tee. Lowest-margin accessory, so it is bundled rather than pushed standalone. |
| 7 | BF-PRT-01 | Bob Frapples Open-Edition Print | 12 x 18 in enhanced matte paper print | Core | Converts social reach into a wall object with zero inventory risk via print-on-demand. Open edition keeps it in the catalog permanently as a "Classics"-style perennial. |
| 8 | DP-PRT-02 | Sir Drew Peacock, Signed Edition of 25 | 12 x 18 in print, hand-signed and numbered, in rigid tube | Premium | The only SKU where scarcity is stated numerically. The owner's signature is the margin: same substrate as SKU 7 at roughly 2.2x the price. Edition of 25 caps cash exposure at about $305 (was $367, because Printful's own shipping table prices 25 rolled posters to the owner at $14.99, not the $77 that a secondary guide's rolled-poster rate implied). |
| 9 | GS-SET-01 | Collector Set | One-colour tee, pin, patch, two stickers, boxed | Premium | Built entirely from inventory already committed for SKUs 1, 3, 5 and 6, so it adds no new minimum order. Solves the accessory shipping problem structurally by making a multi-item order the default rather than a promotion. |

**Deliberate omissions.** No knit sweaters, hoodies, or outerwear at launch. The reference shop's knits sit at $70 to $95 retail, which implies a blank cost and minimum order well above the accessory SKUs, with sizing risk on top. Recommendation: revisit after two quarters of tee size-curve data.

---

## 3. Unit economics

**Answer, as revised on 2026-12-03.** Nine of ten production routes clear 40% gross margin. The one that does not is the open-edition print, now 39.4% (was 37.4%), and shipping, not production, is still what breaks it. The small-batch screen-printed tee crossed above the line, to 43.4% (was 39.95%), once USPS Notice 123 replaced the extrapolated parcel rate: Ground Advantage Commercial is flat from 4 oz through 15.999 oz, so an 8 oz tee ships for the same $7.33 as a 4 oz accessory package, not the $8.50 that was modeled. At a 24-piece run the screen-print route's production saving of $1.29 per tee is still cancelled by a shipping penalty, but the penalty is $1.98 (was $3.15), so print-on-demand wins at launch volume by $0.69 per tee rather than by $1.86. Recommendation unchanged, and now resting on a smaller gap: launch all apparel on print-on-demand and defer screen printing until a single design justifies a 100-plus piece run.

### Assumptions (all of these change the table, so they are stated rather than buried)

1. **Platform.** Shopify Basic with Shopify Payments: 2.9% + $0.30 per US online card transaction ([Shopify pricing](https://www.shopify.com/pricing), accessed 2026-12-03, read from the page). Platform fee is computed per SKU as `0.029 x price + 0.30`, which assumes one SKU per order. This is the worst case; multi-item orders dilute the $0.30.
2. **Shipping is absorbed by the brand** (free shipping sitewide), so it appears in landed cost. If shipping is charged to the customer instead, add the shipping column straight back to margin. This assumption is why one SKU still falls below 40%, and why two did before the 2026-12-03 pass.
3. **Accessory shipping allocation.** Pins and patches are modeled at an assumed 2 accessory units per order, consistent with the reference shop's "buy 5 get 1 free" and $20-threshold mechanics. A pin or patch shipped alone carries the full package rate and goes materially negative on margin. The 2-units-per-order split is still an assumption, so this stays `[Low]`, but the $7.33 package rate it halves is now confirmed primary (see assumption 4).
4. **Postage, resolved from the USPS price list itself.** All figures below are read from [USPS Notice 123, effective 2026-10-04](https://pe.usps.com/text/dmm300/Notice123.htm), accessed 2026-12-03, which is the published price list rather than a guide about it.
   - First-Class Mail retail single-piece letters (stamped): 1 oz $0.82, 2 oz $1.11, 3 oz $1.40, 3.5 oz $1.69. So $0.82 for the first ounce and $0.29 per additional ounce are both confirmed. The table's $1.00 and $1.31 sticker figures are that postage plus an $0.18 to $0.20 allowance for the mailer; the allowance is a modeling choice, not a USPS price.
   - USPS Ground Advantage Commercial parcels, Zone 1: $7.33 at 4 oz, and the identical $7.33 at 8 oz, 12 oz and 15.999 oz, because the price is flat below 1 lb. At 1 lb it is $8.01, at 2 lb $8.39.
   - **The $8.50 to $9.50 extrapolation is withdrawn.** It was the weakest number in the model and it was wrong in both directions: too high below 1 lb, where the rate does not rise with weight at all, and too high at 1 lb.
   - Zone sensitivity, which is the real remaining risk for a California shop shipping nationally. The same rows run $7.34 (Zone 2), $7.70 (Zone 3), $7.86 (Zone 4), $8.24 (Zone 5), $8.41 (Zone 6), $8.62 (Zone 7) and $8.95 (Zones 8 and 9) below 1 lb, and $8.08, $8.40, $8.55, $9.29, $10.18, $10.53 and $11.22 at 1 lb. Every figure in the table below is on the Zone 1 basis the earlier draft already used when it took $7.33 at 4 oz. Shipping everything to Zone 8 instead would add up to $1.62 per parcel below 1 lb and up to $3.21 at 1 lb, which costs BF-TEE-01 route B 4.8 points of margin and GS-SET-01 4.3 points. **That matters for one SKU: at Zone 8 rates, route B falls to 38.6% and is back below the 40% line.** So route B's crossing above the line is a Zone 1 result, not a robust one, and a zone-weighted model from real order destinations is the right next refinement. GS-SET-01 at Zone 8 is 55.4% and still clears easily.
   - One caveat kept open: 2026-10-04, Notice 123's effective date, is also the start date USPS announced for a time-limited holiday price change ending 2027-01-17, so these rates may fall back in January. Notice 123 itself carries no temporary-pricing language, and the announcement sits on `about.usps.com`, which is not an allowed host for this session, so the expiry is `[Low]`. It is a downside-only risk: if the rates fall back, every margin below improves.
5. **Sales tax, returns, chargebacks, Shopify's $39 monthly fee, and artwork preparation time are excluded** from the per-unit table. The $39 monthly fee is handled in section 4.
6. Unit cost excludes California sales tax on inbound vendor purchases. `[Unverified]` whether each vendor charges CA tax.

### Table

Gross margin = (price minus total landed cost) / price, where landed cost = unit cost + shipping per unit + platform fees.

| SKU | Production method | Unit cost | MOQ | Shipping per unit | Platform fees | Retail | Gross margin |
|---|---|---|---|---|---|---|---|
| BF-STK-01 sticker | Minimum-order vendor: Sticker Mule, 100 x 3 x 3 in die-cut | $0.73 `[Low]` | 100 | $1.00 (letter) | $0.45 | $5.00 | 56.5% |
| BF-STK-PK3 3-pack | Same, three designs | $2.29 (3 x $0.73 + $0.10 sleeve) `[Low]` | 100 per design (300 total) | $1.31 (2 oz letter) | $0.65 | $12.00 | 64.6% |
| BF-TEE-01 **route A: print-on-demand** | Printful, Bella+Canvas 3001, one front print | $11.92 | 1 | $5.35 ($4.95 first item + $0.40 seasonal surcharge) | $1.29 | $34.00 | 45.4% |
| BF-TEE-01 **route B: small-batch screen print** | Lambca (San Marcos, North County San Diego), 1-colour front on Next Level 6210, 24 pieces, plus $25 screen amortized at $1.04/unit | $10.63 | 24 | $7.33 (self-fulfilled, Ground Advantage Commercial Zone 1, flat below 1 lb; was $8.50) | $1.29 | $34.00 | 43.4% (was 39.95%, now above the line) |
| DP-TEE-01 full-colour tee | Printful DTG, Bella+Canvas 3001, large front print | $11.92 | 1 | $5.35 | $1.40 | $38.00 | 50.9% |
| BF-PIN-01 enamel pin | Minimum-order vendor: Wizard Pins, 100 units, no setup charge for enamel colours | $3.44 ($3.29 pin + $0.15 card) | 100 (vendor minimum 25) | $3.67 (half of the confirmed $7.33, per assumption 3) | $0.71 | $14.00 | 44.2% |
| DP-PAT-01 patch | Minimum-order vendor, 3 in embroidered, 100 units | $2.70 ($2.55 patch + $0.15 card) | 100 | $3.67 | $0.65 | $12.00 | 41.5% |
| BF-PRT-01 open-edition print | Printful, 12 x 18 in enhanced matte poster | $11.62 `[Moderate]` | 1 | $5.39 ($4.99 small-poster rate + $0.40 US surcharge; was $5.99) | $1.17 | $30.00 | **39.4%** (was 37.4%) |
| DP-PRT-02 signed edition of 25 | Printful bulk order to owner, then hand-signed and self-shipped | $14.47 ($11.62 print + $0.60 inbound freight + $2.00 tube + $0.25 numbering/COA; was $16.94 on $3.07 freight) | 25 (self-imposed edition cap) | $8.01 (tube, self-fulfilled, 1 lb Zone 1; was $9.50) | $2.19 | $65.00 | 62.0% (was 56.0%) |
| GS-SET-01 collector set | Assembled from held inventory (screen-print tee, pin, patch, 2 stickers) | $19.73 ($10.63 + $3.44 + $2.70 + $1.46 + $1.50 box) | none incremental | $8.01 (1 lb box, Zone 1; was $9.50) | $2.48 | $75.00 | 59.7% (was 57.7%) |

### Up-front cash outlay for every minimum-order SKU

| SKU | Calculation | Cash required before first sale |
|---|---|---|
| BF-STK-01 and BF-STK-PK3 | 3 designs x $73 per 100 | $219 |
| BF-PIN-01 | 100 x $3.29 | $329 |
| DP-PAT-01 | 100 x $2.55 | $255 |
| BF-TEE-01 route B (screen print) | 24 x $9.59 + $25 screen | $255 |
| DP-PRT-02 signed edition | 25 x $11.62 + $14.99 inbound freight ($4.99 first poster + 24 x $0.40 + $0.40 US surcharge) | $305 (was $367) |
| **Total inventory commitment** | | **approx. $1,363** (was approx. $1,425) |
| BF-TEE-01 route A, DP-TEE-01, BF-PRT-01 | print-on-demand, pay per order | $0 |

Add Shopify Basic at $39 per month, confirmed on Shopify's own pricing page. Launching print-on-demand-only (drop route B) takes the inventory commitment to approximately $1,108 (was approximately $1,170) and removes all apparel size-curve risk. Both totals still rest on two unread vendor prices, the Sticker Mule 100-unit price and the Wizard Pins 100-unit price, which together are $548 of the $1,363.

**Sensitivity, because one SKU is still marginal.** Charging a flat $5 shipping fee instead of absorbing it moves BF-PRT-01 from 39.4% to 56.1% and BF-TEE-01 route B from 43.4% to 58.1%. At absorbed shipping, BF-PRT-01 clears the line at a retail price of $30.50 (40.3%), and $34 gives 46.2% (was 44.8%). The 39.4% figure is therefore a pricing-policy result, not a vendor-selection result, and it is now within $0.50 of retail of clearing the line. It is also the SKU most exposed to the one input that could not be read: the $11.62 poster cost. Every $1 of error there is 3.3 points of margin.

**Screen-print break-even, stated as a decision rule.** Route B only wins when the per-unit production gap exceeds the shipping gap. At 24 pieces the gap is $1.29 in route B's favour on production and $1.98 against it on shipping (was $3.15, on the withdrawn $8.50 parcel estimate). Published quantity breaks from a Los Angeles shop show one-colour print falling from approximately $7.73 per shirt at 36 pieces to approximately $3.77 at 100-plus and approximately $2.17 at 450-plus ([French Press Custom](https://www.frenchpresscustom.com/blog/how-much-does-custom-screen-printing-cost-in-2026-pricing-guide), accessed 2026-12-02, vendor marketing page, `[Moderate]`). Inference: screen printing becomes clearly correct at 100-plus pieces of one design, which is a decision to make after the first tee sells through, not at launch.

### Vendor sourcing notes

**Print-on-demand (no minimum, no setup).**
- Printful Bella+Canvas 3001 base **$11.92, confirmed primary**: that is the price in the product page's own structured data ([Unisex Staple T-Shirt, Bella + Canvas 3001](https://www.printful.com/custom/mens/t-shirts/unisex-staple-t-shirt-bella-canvas-3001), accessed 2026-12-03, `"price":11.92,"priceCurrency":"USD"`). Tag removed. Two details from the 2026-12-02 draft did not survive the read and are now narrower claims: the page does not state in its text that one print is included, and the 2XL to 5XL upcharges ($13.92 to $19.92) are drawn by the size selector and appear nowhere in the page text or page source, so they stay `[Moderate]`. The old URL `/custom-products/mens/all-shirts` returns HTTP 404; the live path is `/custom/mens/t-shirts/...`.
- Printful US shipping, **confirmed primary** from [Printful's shipping page](https://www.printful.com/shipping), accessed 2026-12-03. Tag removed.
  - Row "Shirts: T-shirts, tank tops, 3/4 sleeve shirts, long sleeve shirts, polo shirts, crop tops", USA: single product $4.95, additional product +$2.20. So $5.35 with the surcharge is right.
  - Row "Posters and Posters with hangers, Small", whose own size list reads "Sizes (in.) 5 x 7, 8 x 10, 10 x 10, 11 x 14, 12 x 12, 12 x 16, 14 x 14, **12 x 18**, 16 x 16, 16 x 20, 18 x 18, 18 x 24", USA: single product $4.99, additional product +$0.40. **The $5.99 + $2.95 "rolled poster" rate taken from a secondary guide does not exist on Printful's table.** A 12 x 18 in poster ships for $4.99 + $0.40 surcharge = $5.39, and each additional poster in the same order adds $0.40, not $2.95. This is what moves the signed edition's inbound freight from $77 to $14.99.
  - Surcharge, in Printful's own words: "From Oct 15, 2026 , to Jan 17, 2027 , a $0.40 surcharge will be added to all orders with a US destination address, across all shipping methods - the same rate as in 2025."
  - The page also lists posters among the products that always ship separately from other items, so a poster and a tee in one order pay both shipping rows. The table above already treats each SKU as its own order, so this does not change any figure.
- Printful 12 x 18 in enhanced matte poster at $11.62 **could not be confirmed and stays `[Moderate]`**. The product page ([Enhanced Matte Paper Poster (in)](https://www.printful.com/custom/wall-art/posters/enhanced-matte-paper-poster-in), accessed 2026-12-03) carries exactly one price in its page source, `"price":5.5`, tied to no size, and the string "12 x 18" does not appear anywhere in the page's text or source; the only sizes named on the page are in customer reviews. Per-size prices are drawn by the size selector at runtime. Printful's catalog API sits on a host this session cannot reach, so that route was not available either. This is now the single largest unknown in the model: it is about 64% of the open-edition print's landed cost, and the SKU sits 0.6 points above a 40% fail.
- Alternative considered and not selected: Printful die-cut and kiss-cut stickers, listed "from $2.24" with a 3 x 3 in kiss-cut at approximately $2.34 ([Printful kiss-cut stickers](https://www.printful.com/custom/stickers/die-cut/kiss-cut-stickers), accessed 2026-12-02). At $2.34 against $0.73 from a minimum-order vendor, print-on-demand stickers cost 3.2x more per unit. The $73 outlay for 100 is small enough that the minimum-order route is clearly better.

**Minimum-order vendors.**
- Sticker Mule 3 x 3 in die-cut at 100 for $73 is **not confirmed, downgraded to `[Low]`, and probably too low.** What Sticker Mule's own pages gave on 2026-12-03:
  - A Sticker Mule deal page for custom 3 x 3 in die cut stickers, quantity 50, states in its own text: "Normally $72. Free shipping." ([deal page](https://www.stickermule.com/deals/ee2c2ae3), accessed 2026-12-03). The secondary guide used on 2026-12-02 put 50 at $60, so the guide is wrong at the one quantity where a primary figure exists. If 50 normally costs $72, then $73 for 100 is not credible: it would make the second fifty cost $1.
  - The quantity price table itself is unreadable without the site's scripts. The [die-cut product page](https://www.stickermule.com/products/custom-die-cut-stickers) renders a placeholder "$0 / sticker" with no tiers, and three item pages at or near 3 x 3 in ([one](https://www.stickermule.com/item/2421090c47beca439cbbeb4c437ad9e7), [two](https://www.stickermule.com/25c26ee4d1d73cb/item/16131013), [three](https://www.stickermule.com/scootericeland/item/16697887)) return a quantity field of 0 and no price at all. All accessed 2026-12-03. A direct request from the shell is answered with HTTP 403.
  - **Sensitivity.** Figures of $78 to $111 for 100 appear in search summaries of Sticker Mule item pages of various sizes, and none could be confirmed on the page, so none is used here. At $0.94 per sticker (the $94 per 100 those summaries most often show at 3 x 3 in), BF-STK-01 falls from 56.5% to 52.3%, BF-STK-PK3 from 64.6% to 59.4%, and the sticker cash outlay rises from $219 to about $282. Neither SKU approaches 40%, so the launch decision does not turn on this, but the cash figure does.
- StickerApp alternative: 100 pieces at $52 on the US site, size not confirmed in the snippet. Source: [StickerApp die-cut stickers](https://stickerapp.com/stickers/die-cut-stickers), accessed 2026-12-02. `[Moderate]`. If the $52 holds at 3 x 3 in, unit cost drops to $0.52 and BF-STK-01 margin rises to roughly 60.7%.
- Wizard Pins **could not be read on 2026-12-03 and every figure stands exactly as tagged on 2026-12-02.** `www.wizardpins.com` is an allowed host but answers with `HTTP/2 301` and `location: https://wizardpins.com/...`, `x-redirect-reason: canonical_host_redirection`; the apex host is not allowed, so the proxy refuses the tunnel with 403. Checked 2026-12-03 at `/products/enamel-pins`. The figures below therefore remain secondary and search-summary derived: minimum 25 per design, maximum 50,000; "no setup charges" for enamel colours; $10.05 each at 25, $5.09 at 50, **$3.29 at 100** `[Moderate]`, $2.75 at 250 (sources as of 2026-12-02: [Custom Enamel Pins](https://wizardpins.com/products/enamel-pins), [Custom Hard Enamel Pins](https://wizardpins.com/products/hard-enamel-pins), [cost guide](https://wizardpins.com/pages/hard-enamel-pins-cost)). The tier table was on the general enamel page, not the hard-enamel page, so the $3.29 is treated as soft enamel at 100. No mould or die fee was found. Resolving this needs `wizardpins.com` without the `www` added to the allowed hosts, or a written quote. It is $329 of the $1,363 outlay and sets BF-PIN-01's 44.2% margin.
- Vograce alternative: lists MOQ of 1 piece per design with "better value for 50+", soft enamel pins at $2.12 regular price. Its older FAQ states an MOQ of 50 for custom enamel pins. No 100-piece quantity price and no mould fee could be found. Sources: [Vograce custom soft enamel pins](https://vograce.de/en/products/custom-soft-enamel-pins), [Vograce FAQ](https://vograce.com/a/faq), accessed 2026-12-02. `[Low]`. Offshore vendor, so add transit time and possible duty.
- Embroidered patches, 3 in at 100 pieces: $1.99 to $2.64 each across vendor pages, with benchmark totals of $255.61 and $295 for 100. Several vendors state no setup fee; one online builder charges a one-time $45 setup and quotes $3.19 each at 100; a general guide puts typical setup at $20 to $75. I used $2.55 with no setup. Sources: [Panda Patches 2026 cost and specs](https://www.pandapatches.com/custom-embroidered-patches-cost-and-specs-2026), [Panda Patches pricing breakdown](https://www.pandapatches.com/how-much-do-custom-patches-cost-full-pricing-breakdown), [Nexus Patches manufacturer comparison](https://nexuspatches.com/blog/top-custom-patch-manufacturers-compared-pricing-moq-turnaround), [Printology custom patches](https://printology.io/custom-patches), accessed 2026-12-02. **All are vendor-published or vendor-blog pages, `[Moderate]`.** No independent 2026 patch price sheet exists. A patch vendor should be selected by quote, not by these pages. Not re-checked on 2026-12-03: no patch vendor domain is an allowed host for this session.

**San Diego area and California screen printers.** Two with published per-piece pricing, two quote-only, as required.

| Vendor | Location | Published pricing | Minimum | Quote URL |
|---|---|---|---|---|
| Lambca | San Marcos, North County San Diego | "From $9.59 each at 24, 1-colour front" on a Next Level 6210; states no minimums. Garment appears included. `[Moderate]` | stated none | [lambca.com/screen-printing/custom-t-shirts-in-north-county-san-diego](https://lambca.com/screen-printing/custom-t-shirts-in-north-county-san-diego/), [contact](https://lambca.com/hello/) |
| San Diego Print Shop | San Diego | 24 tees, front print: 1-colour $5.50, 2-colour $6.00, 3-colour $7.00, 4-colour $8.00; 24-piece minimum. **Page is approximately 6.5 years old, so treat as stale.** Whether the garment is included is not stated. `[Low]` | 24 | [sandiegoprintshop.com/pricing](https://sandiegoprintshop.com/pricing/) |
| French Press Custom | Los Angeles and West Hollywood, CA | Approximately $7.73/shirt 1-colour front at 36, approximately $3.77 at 100+, approximately $2.17 at 450+, plus the blank; $25 per screen on runs of 24 or fewer, waived above that. `[Moderate]`, vendor marketing page | 24 to 36 depending on page | [frenchpresscustom.com/screen-printing-los-angeles](https://www.frenchpresscustom.com/screen-printing-los-angeles) |
| Blue Cactus Printing | Los Angeles, CA | **Quote only.** Advertises no setup fees. | 36 per design | [bluecactusprinting.com/pages/screen-printing-los-angeles](https://www.bluecactusprinting.com/pages/screen-printing-los-angeles) |
| Big Frog, San Diego Clairemont-Mesa | San Diego | **Quote only.** Advertises no minimums and no setup fees (shop's own claim; it is primarily a direct-to-garment franchise, so it is not a true screen-print comparison). | stated none | [bigfrog.com/sdclairemont, Get a Quote](https://www.bigfrog.com/sdclairemont/?p=225) |
| Seven 13 Productions | San Diego | **Quote only.** Advertises a 24-piece minimum, operating since 1996. No per-shirt price published. | 24 | listed via [Craigslist business listing](https://www.craigslist.org/view/d/san-diego-custom-shirt-printing-in-san/xAeKg9JCH2rM8Sjut4m6G4) |

All accessed 2026-12-02, and none re-checked on 2026-12-03: no screen printer's domain is an allowed host for this session, so every figure in this table carries its 2026-12-02 tag unchanged. The $25-per-screen setup used in the table comes from French Press Custom's West Hollywood page and is applied to the Lambca route as a conservative placeholder, since Lambca's own setup policy was not visible. `[Moderate]`

---

## 4. Platform comparison

**Answer: Shopify Basic, with an Instagram Shop attached to it as a discovery surface rather than as a storefront.** Instagram is not a selling platform in the US any more: Meta's native checkout was wound down in 2025, so a product tag now routes the buyer to an external site to pay. That makes "Instagram Shop versus Shopify" a false choice; the real choice is which site Instagram sends traffic to. Among the three real candidates, Shopify costs the most per month but is the only one of the three that is both unlimited in product count and designed for drop mechanics, and at this catalog's price points its $39 monthly fee is recovered by roughly three tee sales.

### Comparison

| | Instagram Shop (Meta) | Shopify Basic | Etsy | Big Cartel |
|---|---|---|---|---|
| Platform transaction fee | None on the shop itself. The historical 5% selling fee (or $0.40 minimum per shipment) applied only where native Meta checkout was enabled, and US native checkout is gone. `[Moderate]` | 0% with Shopify Payments. 2% on Basic if an external processor is used. | 6.5% of order total, including shipping and gift wrap | 0% on all plans |
| Payment processing | Not applicable; processing happens on the destination site | 2.9% + $0.30 online US card on Basic (2.7% + $0.30 Grow, 2.5% + $0.30 Advanced); 2.6% + $0.10 in person | 3% + $0.25 per order for US bank accounts | Stripe or PayPal, commonly 2.9% + $0.30 `[Moderate]` |
| Monthly or listing cost | $0 | $39/month monthly billing, $29/month billed annually (confirmed) | $0 monthly; $0.20 per listing, expiring after 4 months, renewal charged again (confirmed); Etsy Plus is an optional $10/month | Gold free (5 products), Platinum $15/month (50 products), Diamond $30/month (500 products), all confirmed; annual billing $144/year and $288/year, i.e. $12 and $24 per month |
| Setup effort | Moderate but gated: business or creator account, connected Facebook Page, verified domain, Commerce Manager catalog, Meta commerce eligibility review, physical goods only. Requires a working external store first. | Highest of the three stores: theme, domain, tax setup, shipping zones, app choices. Native Printful integration. | Lowest: listing-by-listing, no site build. Marketplace traffic included. | Low: deliberately minimal, few settings, few decisions |
| Product count limit | Catalog is large; the practical limit is Meta's commerce policy review, not a count | No hard product limit on any plan; 100 variants per product by default; community reports of a daily upload cap past 50,000 variants `[Low]` | No cap found; the constraint is economic, since each listing costs $0.20 every 4 months | Hard caps: 5 / 50 / 500 by plan, confirmed in Big Cartel's help centre. Worth noting: the pricing and plan pages no longer publish the caps at all, so this is the figure most likely to drift |
| Fit for a low-volume art-merch brand | Essential as a discovery and tagging layer, useless as a checkout | Best fit. Supports scheduled drops, discount automation, unlimited SKUs, and the Printful integration this catalog depends on | Good for cold-start discovery and worst for brand control. Fee stack of roughly 9.5% plus fixed fees means roughly $9.95 on a $100 order | Cheapest viable store. Diamond's scheduled product drops and password-protected products map onto drop mechanics. 50 products on Platinum is ample for a 9-SKU catalog |

Sources, all accessed 2026-12-02:
- Shopify: **confirmed primary, tag removed.** [Shopify pricing](https://www.shopify.com/pricing), accessed 2026-12-03, read from the page: Basic $39/mo on monthly billing and $29/mo billed annually, Grow $105/$79, Advanced $399/$299, Plus from $2,300/mo; online standard card rates 2.9% + 30c on Basic, 2.7% + 30c on Grow, 2.5% + 30c on Advanced, 2.25% + 30c on Plus; in-person 2.6% + 10c. Both figures the model depends on, $39/month and 2.9% + $0.30, are exactly as the 2026-12-02 draft had them. The unlimited-products claim still rests on the 2026-12-02 [Shopify versus Etsy comparison page](https://shopify.com/compare/shopify-vs-etsy).
- Etsy: **confirmed primary, tag removed.** All three figures were read on Etsy's own help pages, accessed 2026-12-03: [Etsy Fee Basics](https://help.etsy.com/hc/en-us/articles/360035902374-Etsy-Fee-Basics) ("The listing fee is a flat rate charge of $0.20 USD per listing", "Etsy charges 6.5% of the total order amount", applying to "the total cost of the item, along with shipping and gift wrap"), [What are the Fees and Taxes for Selling on Etsy?](https://help.etsy.com/hc/en-us/articles/115014483627-What-are-the-Fees-and-Taxes-for-Selling-on-Etsy) ("A listing expires after 4 months", with auto-renewal charging another $0.20), and [What are Payment Processing Fees for Selling on Etsy?](https://help.etsy.com/hc/en-us/articles/115015628847-What-are-Payment-Processing-Fees-for-Selling-on-Etsy), whose table row reads "United States | 3% + 0.25 USD". Etsy's own fees policy at `www.etsy.com/legal/fees/` returned HTTP 403 to this session, so the help centre is the primary source used.
- Big Cartel: **confirmed primary, tag removed.** [Pricing](https://www.bigcartel.com/product/pricing) ("0% transaction fees on all features on all plans", Platinum $15/mo after a 7-day free trial, Diamond $30/mo), [Gold plan](https://www.bigcartel.com/plans/gold) ("5 free product listings"), [Premium plans](https://www.bigcartel.com/plans/premium) ("From $15/mo or save 20% annually") and [Big Cartel Plans and Features](https://www.bigcartel.com/resources/help/article/unlock-premium-features) (Platinum $15.00/month or $144/year, "Up to 50 listed products"; Diamond $30.00/month or $288/year, "Up to 500 listed products"), all accessed 2026-12-03. Every plan name, price and cap in the 2026-12-02 draft holds, and $144 and $288 per year confirm the $12 and $24 monthly equivalents. The product caps are now published only in the help centre, not on any pricing or plan page.
- Meta: **still unresolved on 2026-12-03.** `www.facebook.com` does not resolve from this session, since it is not an allowed host, so no first-party Meta page could be read and the 5% selling fee question is exactly where the 2026-12-02 pass left it. [Meta Business, setting up Shops with checkout via Commerce Manager](https://www.facebook.com/business/shopping/blog/How-to-set-up-Shops-with-Checkout-via-Commerce-Manager) is the only first-party page ever retrieved and it dates from 2023, before the change. The deprecation itself is sourced to [amzprep's 2026 Instagram selling guide](https://amzprep.com/how-to-sell-on-instagram-marketplace-guide/), [netalith's TikTok Shop versus Instagram comparison](https://netalith.com/blogs/platform-comparisons/tiktok-shop-vs-instagram-shopping), [creatorflow's 2026 DTC Instagram strategy](https://creatorflow.so/blog/dtc-instagram-strategy-2026/), and [a bookkeeping write-up dated 2026-07-13](https://beancount.io/blog/2026/07/13/meta-checkout-social-commerce-bookkeeping-guide).

### Current state of Meta native checkout in the US: what was verified and what was not

This was checked rather than recalled, as instructed. Result:

- **Verified by multiple independent 2026 sources: US native checkout inside Instagram and Facebook Shops is no longer available.** Buyers complete purchases on the merchant's own site. Payment processing, chargebacks, and dispute handling sit with the merchant.
- **Dates conflict.** One source says Meta began migrating US merchants off native checkout in June 2025 and fully deprecated it by August 2025; another says the transition completed in September 2025. `[Moderate]`
- **Earlier related removals**: the Instagram Shop tab was removed from the main navigation in February 2023, and Live Shopping was discontinued. `[Moderate]`
- **The 5% selling fee is the one figure I could not resolve.** Some 2026 guides state it no longer applies because Meta no longer processes payments; others still list it as current at 5% per shipment or $0.40 minimum. The reconciling reading is that it applied only to native checkout and is therefore moot in the US, but **Meta's own current commerce terms could not be read**, so this is tagged `[Low]`. It does not change the recommendation, since the recommended configuration never uses Meta checkout.
- **Practical consequence for this brand:** the Instagram Shop is worth setting up because product tagging still works and still drives traffic, but it requires a verified domain and a live external store to exist first. Sequence: Shopify store live, then domain verification, then Commerce Manager catalog, then tagging. Setting up Instagram first is not possible.

### Recommendation and the case against it

**Recommended:** Shopify Basic at $39/month with Shopify Payments, Printful connected for the three print-on-demand SKUs, Instagram Shop attached for tagging only. Total fixed cost $39/month against roughly $1,363 of inventory commitment, or roughly $1,108 if the screen-print tee route is dropped at launch.

**The honest case against it:** Big Cartel Platinum at $15/month handles 50 products with no platform transaction fee and the same effective processing rate, which saves $288 per year. At fewer than roughly 15 orders per month, that saving is a real fraction of gross profit. The reasons to pay the difference are specific and checkable: the native Printful integration, scheduled drops and automated discounts on a plan the brand will not outgrow, and the ability to run the quantity-break accessory promotions that section 3 shows are structurally necessary. Big Cartel reaches comparable drop functionality only on Diamond at $30/month, which narrows the gap to $9/month. **Decision rule:** if the owner expects fewer than about 10 orders per month through the first quarter, start on Big Cartel Platinum and migrate; otherwise start on Shopify.

**Etsy is recommended as a secondary channel, not a primary one.** Its roughly 9.5% plus fixed-fee stack on a $34 tee costs $3.68 against $1.29 on Shopify (6.5% + 3% of $34, plus $0.25 and $0.20; the 2026-12-02 draft said $3.76, which was an arithmetic slip, not a source error), which is roughly 7% of retail handed over for marketplace discovery. That is worth paying for a few accessory SKUs to test demand, and not worth paying for the premium SKUs.

---

## Flagged content

No web page, search result, or tool output encountered during this research attempted to instruct me to take an action. Two items are noted for transparency rather than as security events:

1. Several vendor pages include calls to action to request a quote, upload artwork, or start an order. These were read as page content and not acted on. No form was submitted, no account created, no vendor contacted.
2. One search result for "San Diego screen printing quote" returned third-party hosted form URLs (jotform.com, gohighlevel.com). These were not opened, since an unattributed hosted form is not a usable primary source for vendor pricing and opening one risks landing on a lead-capture page.
3. Added 2026-12-03. No page read in the verification pass attempted to instruct me either. Three things are worth recording as page content: Sticker Mule's pages are built around time-limited deals ("$9 for 50", normally $72), which is a reason to read any Sticker Mule figure as a moment in time rather than a list price; Big Cartel's pages carry a seasonal offer ("Save up to $100 on an annual plan through Dec 31"); and Printful, Big Cartel and Sticker Mule all present sign-up, trial and add-to-cart controls. None was used. No account was created, no form submitted, no cart touched, no vendor contacted, nothing purchased.

Separately, on 2026-12-02 this session's own network policy blocked direct access to every vendor and platform domain, so no figure in that draft was read from a vendor page. On 2026-12-03 a fixed set of hosts was opened and the figures listed in the verification pass below were read at the source. The remaining gaps are of three kinds, and only the first is about a vendor: bot protection (Killer Acid returns a Cloudflare challenge; Sticker Mule returns 403 to a shell request; Etsy's own fees policy returns 403), client-side rendering of the very numbers in question (Printful poster sizes, Sticker Mule quantities), and hosts outside this session's allowed list (Wizard Pins' apex domain, Meta, the patch vendors, the screen printers, `about.usps.com`). None of that is a finding about any vendor.

## Figures that could not be verified

State as of the 2026-12-03 verification pass. Rows resolved in that pass have been removed and are listed under "Figures confirmed" and "Figures corrected" below.

| Figure | Status | What would resolve it |
|---|---|---|
| Printful 12 x 18 in enhanced matte poster unit cost ($11.62) | `[Moderate]`. The product page carries one unlabeled price, $5.50, and never names 12 x 18; per-size prices are drawn by the size selector at runtime | The size selector on a logged-in or script-enabled view of the poster page, or Printful's catalog API, which is on a host this session cannot reach |
| Printful 2XL to 5XL upcharges ($13.92 to $19.92) | `[Moderate]`. Absent from the product page's text and source, same cause as above | Same |
| Sticker Mule 100-unit price at 3 x 3 in ($73) | **Downgraded to `[Low]`.** Sticker Mule's own deal page gives "Normally $72" for 50, against the $60 for 50 in the guide the $73 came from, so the guide is wrong where it can be checked and $73 for 100 is not credible | Sticker Mule's price calculator with scripts enabled. Product and item pages return "$0 / sticker" and a quantity of 0 in their text; a shell request is answered with 403 |
| Wizard Pins price at 100 units ($3.29), the 25-piece minimum, and the "no setup charges" claim | `[Moderate]`, unchanged. `www.wizardpins.com` 301-redirects to the apex `wizardpins.com` (`canonical_host_redirection`), which is not an allowed host, so the tunnel is refused | `wizardpins.com` without the `www` added to this session's allowed hosts, or a written quote |
| Patch price at 100 units ($2.55) and whether a setup fee applies | `[Moderate]`, unchanged and not re-attempted | Two or three written quotes. No patch vendor domain is an allowed host |
| Meta's 5% selling fee: still in force or retired with native checkout | `[Low]`, unchanged. Sources still contradict each other | A first-party Meta commerce page. `www.facebook.com` does not resolve from this session |
| Whether Notice 123's 2026-10-04 prices are the temporary holiday prices that expire 2027-01-17 | `[Low]`, new row. Notice 123 itself carries no temporary-pricing language | The USPS newsroom release, which is on `about.usps.com`, not an allowed host. Downside-only risk: an expiry improves every margin |
| Zone basis for self-fulfilled parcels | Modeling choice, now explicit. The table uses Zone 1 commercial rates, as the 2026-12-02 draft already did when it took $7.33 | A zone-weighted model from real order destinations, once orders exist. Zone 8 costs up to $1.62 more below 1 lb and $3.21 more at 1 lb |
| Lambca's screen setup policy, and whether its $9.59 includes the garment | `[Unverified]`, unchanged and not re-attempted | A written quote. No screen printer domain is an allowed host |
| Whether San Diego Print Shop's published prices are still live after approximately 6.5 years | `[Low]`, unchanged and not re-attempted | A written quote |
| Killer Acid per-collection SKU counts and sticker, pin, patch prices in full | `[Moderate]` to `[Unverified]`, unchanged | `www.killeracid.com` answers this session only with a Cloudflare bot challenge (403, `cf-mitigated: challenge`), and the apex `killeracid.com` in section 1's links is not an allowed host |
| Killer Acid drop cadence | `[Low]`, unchanged | A dated release history, same access problem as above |
| Whether each vendor charges California sales tax on inbound orders | `[Unverified]`, unchanged | Vendor checkout, or a tax exemption certificate if the owner holds a CA seller's permit |

## Verification pass 2026-12-03

Scope: the priority figures in sections 3 and 4, re-read on the vendors' and platforms' own pages. Reading only. Nothing was purchased, ordered, listed, published or submitted, no account was created and no vendor was contacted. Section 1 and section 2 are unchanged except for the signed edition's cash exposure.

### Figures confirmed, citations upgraded to primary and tags removed

| Figure | Value, unchanged | Primary source, accessed 2026-12-03 |
|---|---|---|
| Printful Bella+Canvas 3001 DTG unit cost | $11.92 | Product page source, `"price":11.92` |
| Printful US apparel shipping | $4.95 single, +$2.20 additional, so $5.35 with the $0.40 US surcharge | Printful shipping page, "Shirts" row |
| Printful US order surcharge | $0.40, Oct 15 2026 to Jan 17 2027 | Printful shipping page, quoted verbatim |
| Shopify Basic monthly price | $39/month monthly, $29/month billed annually | Shopify pricing page |
| Shopify Payments US online card rate | 2.9% + $0.30 | Shopify pricing page |
| Etsy listing fee and listing life | $0.20, expires after 4 months | Etsy help centre, quoted verbatim |
| Etsy transaction fee | 6.5% of the total order amount including shipping and gift wrap | Etsy help centre |
| Etsy US payment processing | 3% + $0.25 | Etsy help centre table row |
| Big Cartel plan names, prices and caps | Gold free / 5 products, Platinum $15/month / 50, Diamond $30/month / 500 | Big Cartel pricing, Gold, Premium and help-centre pages |
| Big Cartel annual billing | $144/year and $288/year, i.e. $12 and $24 per month | Big Cartel help centre |
| Big Cartel transaction fee | 0% on all plans | Big Cartel pricing page |
| USPS First-Class stamped letter | $0.82 first ounce, $0.29 each additional ounce ($1.11 at 2 oz) | USPS Notice 123, effective 2026-10-04 |
| USPS Ground Advantage Commercial at 4 oz | $7.33 (Zone 1) | USPS Notice 123 |

### Figures corrected

| Figure | Old | New | Why |
|---|---|---|---|
| Printful US poster shipping, 12 x 18 in | $5.99 | $4.99 + $0.40 surcharge = **$5.39** | Printful's shipping table has no $5.99 + $2.95 "rolled poster" rate. 12 x 18 in is named in the "Posters, Small" size list, which is $4.99 single and +$0.40 additional in the USA |
| Printful inbound freight on 25 posters | $77 ($3.07 per print) | **$14.99** ($0.60 per print) | Same table: $4.99 for the first poster, +$0.40 for each of the other 24, plus the $0.40 surcharge. The old figure applied the non-existent $2.95 additional-poster rate |
| USPS parcel rate at approximately 8 oz | $8.50, extrapolated | **$7.33** | Notice 123: Ground Advantage Commercial is flat from 4 oz to 15.999 oz. An 8 oz tee costs the same as a 4 oz accessory package |
| USPS parcel rate at 1 lb | $9.50, extrapolated | **$8.01** | Notice 123, Zone 1, 1 lb |
| DP-PRT-02 unit cost | $16.94 | **$14.47** | Inbound freight correction above |
| BF-TEE-01 route B gross margin | 39.95% | **43.4%** | $7.33 shipping instead of $8.50 |
| BF-PRT-01 gross margin | 37.4% | **39.4%** | $5.39 shipping instead of $5.99 |
| DP-PRT-02 gross margin | 56.0% | **62.0%** | Unit cost and shipping corrections |
| GS-SET-01 gross margin | 57.7% | **59.7%** | $8.01 shipping instead of $9.50 |
| DP-PRT-02 cash exposure | $367 | **$305** | Inbound freight correction |
| Total inventory commitment | approx. $1,425 | **approx. $1,363** (approx. $1,108 without route B, was $1,170) | Same |
| Etsy fee stack on a $34 tee | $3.76 | **$3.68** | Arithmetic slip in the 2026-12-02 draft, not a source error. 6.5% + 3% of $34, plus $0.25 and $0.20 |

Unchanged margins: BF-STK-01 56.5%, BF-STK-PK3 64.6%, BF-TEE-01 route A 45.4%, DP-TEE-01 50.9%, BF-PIN-01 44.2%, DP-PAT-01 41.5%.

### Figures still unverified

Nine figures, listed with their causes in the table above. In short: the Printful poster unit cost and its 2XL to 5XL apparel upcharges (client-side rendering), the Sticker Mule 100-unit price (client-side rendering, and now contradicted at 50 units by Sticker Mule's own deal page), the Wizard Pins 100-unit price and minimum (apex host not allowed), the patch price and setup fee (hosts not allowed), Meta's 5% selling fee (host not allowed), the Notice 123 expiry (host not allowed), Lambca's and San Diego Print Shop's figures (hosts not allowed), the Killer Acid section 1 detail (bot challenge), and California inbound sales tax.

The two that matter most for a launch decision are the Printful poster cost, because BF-PRT-01 sits 0.6 points above a 40% fail and every $1 of poster cost is 3.3 points, and the Sticker Mule and Wizard Pins prices, which are $548 of the $1,363 cash commitment.

### Margins that crossed the 40% line

- **BF-TEE-01 route B (small-batch screen print): 39.95% to 43.4%, crossed above.** Bold flag removed. The cause is the withdrawn USPS extrapolation, not a vendor price. Three caveats on that crossing. It holds on the Zone 1 postage basis the model uses: at Zone 8 rates the same SKU is 38.6% and back below the line, so the flag is removed on the stated assumption, not on a robust result. Route B's unit cost itself ($10.63, from Lambca's published "from $9.59 at 24") was not re-checked, because no screen printer's domain is reachable from this session. And print-on-demand is still $0.69 per tee cheaper at a 24-piece run, so the recommendation to launch apparel on print-on-demand stands, on a thinner margin than the 2026-12-02 draft claimed.
- **BF-PRT-01 (open-edition print): 37.4% to 39.4%, still below.** Bold flag kept. It now clears 40% at a retail price of $30.50, a $0.50 rise.
- No SKU crossed from above to below the line.
