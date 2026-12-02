# activelypsychotic: Shop Structure, Launch Catalog, and Unit Economics

Research-only plan. Nothing was purchased, ordered, listed, published, or submitted. No vendor was contacted. All figures are as published or as summarized by the sources cited, accessed 2026-12-02.

**Confidence tags.** Unmarked figures are high confidence (vendor or platform page, read through search result summaries). `[Moderate]` = vendor page summarized but not opened directly, or two primary sources disagree. `[Low]` = single secondary source, or a figure modeled by me from a rate table. `[Unverified]` = could not confirm from any source and is an assumption.

**Research limitation, stated up front.** This session's network allows search only. Direct page fetches to vendor and platform domains were refused by the session proxy (`killeracid.com`, `www.printful.com` and others fail to resolve). Every figure below therefore comes from search-result summaries of primary pages rather than from the rendered page itself. Where a summary quoted the vendor's own page text, the figure is treated as high confidence; where it quoted a blog about the vendor, the figure is tagged and labeled as secondary. Any figure used for an actual purchase decision should be re-checked on the live page.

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
| 8 | DP-PRT-02 | Sir Drew Peacock, Signed Edition of 25 | 12 x 18 in print, hand-signed and numbered, in rigid tube | Premium | The only SKU where scarcity is stated numerically. The owner's signature is the margin: same substrate as SKU 7 at roughly 2.2x the price. Edition of 25 caps cash exposure at about $367. |
| 9 | GS-SET-01 | Collector Set | One-colour tee, pin, patch, two stickers, boxed | Premium | Built entirely from inventory already committed for SKUs 1, 3, 5 and 6, so it adds no new minimum order. Solves the accessory shipping problem structurally by making a multi-item order the default rather than a promotion. |

**Deliberate omissions.** No knit sweaters, hoodies, or outerwear at launch. The reference shop's knits sit at $70 to $95 retail, which implies a blank cost and minimum order well above the accessory SKUs, with sizing risk on top. Recommendation: revisit after two quarters of tee size-curve data.

---

## 3. Unit economics

**Answer.** Eight of ten production routes clear 40% gross margin. The two that do not are the open-edition print (37.4%) and the small-batch screen-printed tee (39.95%), and in both cases shipping, not production, is what breaks them. At a 24-piece run the screen-print route's production saving of $1.29 per tee is more than cancelled by a $3.15 per-tee shipping penalty, because print-on-demand ships at negotiated rates while self-fulfilment pays retail postage. Recommendation: launch all apparel on print-on-demand and defer screen printing until a single design justifies a 100-plus piece run.

### Assumptions (all of these change the table, so they are stated rather than buried)

1. **Platform.** Shopify Basic with Shopify Payments: 2.9% + $0.30 per US online card transaction. Platform fee is computed per SKU as `0.029 x price + 0.30`, which assumes one SKU per order. This is the worst case; multi-item orders dilute the $0.30.
2. **Shipping is absorbed by the brand** (free shipping sitewide), so it appears in landed cost. If shipping is charged to the customer instead, add the shipping column straight back to margin. This assumption is why two SKUs fall below 40%.
3. **Accessory shipping allocation.** Pins and patches are modeled at an assumed 2 accessory units per order, consistent with the reference shop's "buy 5 get 1 free" and $20-threshold mechanics. A pin or patch shipped alone carries the full package rate and goes materially negative on margin. `[Low]`
4. **Postage.** USPS First-Class stamped letter $0.82 per 1 oz, $0.29 per additional ounce, effective 2026-07-12 ([USPS 2026 price change](https://faq.usps.com/s/article/2026-Postage-Price-Change), accessed 2026-12-02). USPS Ground Advantage 4 oz commercial $7.33, retail $8.40 ([Stamps.com USPS Rate Changes 2026](https://help.stamps.com/hc/en-us/articles/20820467721371-USPS-Rate-Changes-2026), accessed 2026-12-02; secondary source for a USPS rate table). Heavier self-fulfilled parcels (tee, tube, boxed set) are modeled at $8.50 to $9.50 commercial, which is an extrapolation from that table and is `[Low]`. Note two active surcharges: an 8% transportation surcharge from 2026-04-26 and a holiday increase from 2026-10-04, both scheduled to expire 2027-01-17 ([Atoship](https://atoship.com/blog/usps-rate-changes-2026-guide), accessed 2026-12-02, secondary).
5. **Sales tax, returns, chargebacks, Shopify's $39 monthly fee, and artwork preparation time are excluded** from the per-unit table. The $39 monthly fee is handled in section 4.
6. Unit cost excludes California sales tax on inbound vendor purchases. `[Unverified]` whether each vendor charges CA tax.

### Table

Gross margin = (price minus total landed cost) / price, where landed cost = unit cost + shipping per unit + platform fees.

| SKU | Production method | Unit cost | MOQ | Shipping per unit | Platform fees | Retail | Gross margin |
|---|---|---|---|---|---|---|---|
| BF-STK-01 sticker | Minimum-order vendor: Sticker Mule, 100 x 3 x 3 in die-cut | $0.73 | 100 | $1.00 (letter) | $0.45 | $5.00 | 56.5% |
| BF-STK-PK3 3-pack | Same, three designs | $2.29 (3 x $0.73 + $0.10 sleeve) | 100 per design (300 total) | $1.31 (2 oz letter) | $0.65 | $12.00 | 64.6% |
| BF-TEE-01 **route A: print-on-demand** | Printful, Bella+Canvas 3001, one front print | $11.92 | 1 | $5.35 ($4.95 first item + $0.40 seasonal surcharge) | $1.29 | $34.00 | 45.4% |
| BF-TEE-01 **route B: small-batch screen print** | Lambca (San Marcos, North County San Diego), 1-colour front on Next Level 6210, 24 pieces, plus $25 screen amortized at $1.04/unit | $10.63 | 24 | $8.50 (self-fulfilled, Ground Advantage approx. 8 oz) | $1.29 | $34.00 | **40.0% (39.95%, below the 40% line)** |
| DP-TEE-01 full-colour tee | Printful DTG, Bella+Canvas 3001, large front print | $11.92 | 1 | $5.35 | $1.40 | $38.00 | 50.9% |
| BF-PIN-01 enamel pin | Minimum-order vendor: Wizard Pins, 100 units, no setup charge for enamel colours | $3.44 ($3.29 pin + $0.15 card) | 100 (vendor minimum 25) | $3.67 (half of $7.33, per assumption 3) | $0.71 | $14.00 | 44.2% |
| DP-PAT-01 patch | Minimum-order vendor, 3 in embroidered, 100 units | $2.70 ($2.55 patch + $0.15 card) | 100 | $3.67 | $0.65 | $12.00 | 41.5% |
| BF-PRT-01 open-edition print | Printful, 12 x 18 in enhanced matte poster | $11.62 | 1 | $5.99 (rolled poster) | $1.17 | $30.00 | **37.4%** |
| DP-PRT-02 signed edition of 25 | Printful bulk order to owner, then hand-signed and self-shipped | $16.94 ($11.62 print + $3.07 inbound freight + $2.00 tube + $0.25 numbering/COA) | 25 (self-imposed edition cap) | $9.50 (tube, self-fulfilled) | $2.19 | $65.00 | 56.0% |
| GS-SET-01 collector set | Assembled from held inventory (screen-print tee, pin, patch, 2 stickers) | $19.73 ($10.63 + $3.44 + $2.70 + $1.46 + $1.50 box) | none incremental | $9.50 (1 lb box) | $2.48 | $75.00 | 57.7% |

### Up-front cash outlay for every minimum-order SKU

| SKU | Calculation | Cash required before first sale |
|---|---|---|
| BF-STK-01 and BF-STK-PK3 | 3 designs x $73 per 100 | $219 |
| BF-PIN-01 | 100 x $3.29 | $329 |
| DP-PAT-01 | 100 x $2.55 | $255 |
| BF-TEE-01 route B (screen print) | 24 x $9.59 + $25 screen | $255 |
| DP-PRT-02 signed edition | 25 x $11.62 + $77 inbound freight | $367 |
| **Total inventory commitment** | | **approx. $1,425** |
| BF-TEE-01 route A, DP-TEE-01, BF-PRT-01 | print-on-demand, pay per order | $0 |

Add Shopify Basic at $39 per month. Launching print-on-demand-only (drop route B) takes the inventory commitment to approximately $1,170 and removes all apparel size-curve risk.

**Sensitivity, because two SKUs are marginal.** Charging a flat $5 shipping fee instead of absorbing it moves BF-PRT-01 from 37.4% to 54.0% and BF-TEE-01 route B from 39.95% to 54.7%. Raising BF-PRT-01 to $34 at absorbed shipping gives 44.8%. The 37.4% figure is therefore a pricing-policy result, not a vendor-selection result.

**Screen-print break-even, stated as a decision rule.** Route B only wins when the per-unit production gap exceeds the shipping gap. At 24 pieces the gap is $1.29 in route B's favour on production and $3.15 against it on shipping. Published quantity breaks from a Los Angeles shop show one-colour print falling from approximately $7.73 per shirt at 36 pieces to approximately $3.77 at 100-plus and approximately $2.17 at 450-plus ([French Press Custom](https://www.frenchpresscustom.com/blog/how-much-does-custom-screen-printing-cost-in-2026-pricing-guide), accessed 2026-12-02, vendor marketing page, `[Moderate]`). Inference: screen printing becomes clearly correct at 100-plus pieces of one design, which is a decision to make after the first tee sells through, not at launch.

### Vendor sourcing notes

**Print-on-demand (no minimum, no setup).**
- Printful Bella+Canvas 3001 base $11.92 for S to XL with one print included; larger sizes $13.92 to $17.92 for 2XL to 4XL, 5XL $19.92. Sources: [Printful catalog, all shirts](https://www.printful.com/custom-products/mens/all-shirts); figure corroborated at $11.92 by two independent October 2026 cost breakdowns ([podvector](https://podvector.ai/articles/printful/costs-and-charges/bella-canvas-3001-printful-cost-full-breakdown-for-pod-sellers), [apparelhub](https://apparelhub.ai/blog/gildan-vs-bella-canvas)). Accessed 2026-12-02. `[Moderate]`: earlier 2026 sources show $11.69 and $11.75, so the price has moved during 2026.
- Printful US shipping: $4.95 first apparel item, $2.20 each additional, plus a $0.40 US order surcharge from 2026-10-15 to 2027-01-17. Posters quoted at either $4.99 + $1.50 (small) or $5.99 + $2.95 (rolled) depending on source; I used $5.99. Sources: [Printful pricing guide, Nov 2026](https://ecommerceparadise.com/printful-pricing/), [podvector shipping breakdown](https://podvector.ai/articles/printful/costs-and-charges/printful-shipping-prices-full-breakdown-for-pod-sellers), accessed 2026-12-02. Secondary sources. `[Moderate]`
- Printful 12 x 18 in enhanced matte poster $11.62 (August 2026 catalog comparison). Printful's own poster page shows a "from $6.75" entry price for a smaller size. Sources: [Printful posters](https://www.printful.com/custom/wall-art/posters/enhanced-matte-paper-poster-in), [apparelhub poster comparison](https://apparelhub.ai/blog/best-print-on-demand-supplier-for-posters-wall-art), accessed 2026-12-02. `[Moderate]`
- Alternative considered and not selected: Printful die-cut and kiss-cut stickers, listed "from $2.24" with a 3 x 3 in kiss-cut at approximately $2.34 ([Printful kiss-cut stickers](https://www.printful.com/custom/stickers/die-cut/kiss-cut-stickers), accessed 2026-12-02). At $2.34 against $0.73 from a minimum-order vendor, print-on-demand stickers cost 3.2x more per unit. The $73 outlay for 100 is small enough that the minimum-order route is clearly better.

**Minimum-order vendors.**
- Sticker Mule 3 x 3 in die-cut: 50 for $60, 100 for $73, 200 for $95, 500 for $152, before shipping. Source: [Stratilyze sticker guide, dated approximately 2026-11-21](https://stratilyze.com/best-sticker-makers/), accessed 2026-12-02. **Secondary source, `[Moderate]`.** Sticker Mule's own current list page could not be read; its [die-cut product page](https://www.stickermule.com/item/2421090c47beca439cbbeb4c437ad9e7) and its time-limited deal pages show different numbers (one deal page cites a $72 normal price for 50), so this figure needs live confirmation.
- StickerApp alternative: 100 pieces at $52 on the US site, size not confirmed in the snippet. Source: [StickerApp die-cut stickers](https://stickerapp.com/stickers/die-cut-stickers), accessed 2026-12-02. `[Moderate]`. If the $52 holds at 3 x 3 in, unit cost drops to $0.52 and BF-STK-01 margin rises to roughly 60.7%.
- Wizard Pins: minimum 25 per design, maximum 50,000; "no setup charges" for enamel colours; tiered pricing of $10.05 each at 25, $5.09 at 50, $3.29 at 100, $2.75 at 250. Sources: [Custom Enamel Pins](https://wizardpins.com/products/enamel-pins), [Custom Hard Enamel Pins](https://wizardpins.com/products/hard-enamel-pins), [cost guide](https://wizardpins.com/pages/hard-enamel-pins-cost), accessed 2026-12-02. `[Moderate]` on the $3.29 figure: the tier table is on the general enamel pin page, while the hard-enamel page lists base prices of $9.45 (0.75 in) to $11.85 (2 in) whose quantity tiers did not render. The $3.29 is treated as soft enamel at 100. No mould or die fee was found on any Wizard Pins page.
- Vograce alternative: lists MOQ of 1 piece per design with "better value for 50+", soft enamel pins at $2.12 regular price. Its older FAQ states an MOQ of 50 for custom enamel pins. No 100-piece quantity price and no mould fee could be found. Sources: [Vograce custom soft enamel pins](https://vograce.de/en/products/custom-soft-enamel-pins), [Vograce FAQ](https://vograce.com/a/faq), accessed 2026-12-02. `[Low]`. Offshore vendor, so add transit time and possible duty.
- Embroidered patches, 3 in at 100 pieces: $1.99 to $2.64 each across vendor pages, with benchmark totals of $255.61 and $295 for 100. Several vendors state no setup fee; one online builder charges a one-time $45 setup and quotes $3.19 each at 100; a general guide puts typical setup at $20 to $75. I used $2.55 with no setup. Sources: [Panda Patches 2026 cost and specs](https://www.pandapatches.com/custom-embroidered-patches-cost-and-specs-2026), [Panda Patches pricing breakdown](https://www.pandapatches.com/how-much-do-custom-patches-cost-full-pricing-breakdown), [Nexus Patches manufacturer comparison](https://nexuspatches.com/blog/top-custom-patch-manufacturers-compared-pricing-moq-turnaround), [Printology custom patches](https://printology.io/custom-patches), accessed 2026-12-02. **All are vendor-published or vendor-blog pages, `[Moderate]`.** No independent 2026 patch price sheet exists. A patch vendor should be selected by quote, not by these pages.

**San Diego area and California screen printers.** Two with published per-piece pricing, two quote-only, as required.

| Vendor | Location | Published pricing | Minimum | Quote URL |
|---|---|---|---|---|
| Lambca | San Marcos, North County San Diego | "From $9.59 each at 24, 1-colour front" on a Next Level 6210; states no minimums. Garment appears included. `[Moderate]` | stated none | [lambca.com/screen-printing/custom-t-shirts-in-north-county-san-diego](https://lambca.com/screen-printing/custom-t-shirts-in-north-county-san-diego/), [contact](https://lambca.com/hello/) |
| San Diego Print Shop | San Diego | 24 tees, front print: 1-colour $5.50, 2-colour $6.00, 3-colour $7.00, 4-colour $8.00; 24-piece minimum. **Page is approximately 6.5 years old, so treat as stale.** Whether the garment is included is not stated. `[Low]` | 24 | [sandiegoprintshop.com/pricing](https://sandiegoprintshop.com/pricing/) |
| French Press Custom | Los Angeles and West Hollywood, CA | Approximately $7.73/shirt 1-colour front at 36, approximately $3.77 at 100+, approximately $2.17 at 450+, plus the blank; $25 per screen on runs of 24 or fewer, waived above that. `[Moderate]`, vendor marketing page | 24 to 36 depending on page | [frenchpresscustom.com/screen-printing-los-angeles](https://www.frenchpresscustom.com/screen-printing-los-angeles) |
| Blue Cactus Printing | Los Angeles, CA | **Quote only.** Advertises no setup fees. | 36 per design | [bluecactusprinting.com/pages/screen-printing-los-angeles](https://www.bluecactusprinting.com/pages/screen-printing-los-angeles) |
| Big Frog, San Diego Clairemont-Mesa | San Diego | **Quote only.** Advertises no minimums and no setup fees (shop's own claim; it is primarily a direct-to-garment franchise, so it is not a true screen-print comparison). | stated none | [bigfrog.com/sdclairemont, Get a Quote](https://www.bigfrog.com/sdclairemont/?p=225) |
| Seven 13 Productions | San Diego | **Quote only.** Advertises a 24-piece minimum, operating since 1996. No per-shirt price published. | 24 | listed via [Craigslist business listing](https://www.craigslist.org/view/d/san-diego-custom-shirt-printing-in-san/xAeKg9JCH2rM8Sjut4m6G4) |

All accessed 2026-12-02. The $25-per-screen setup used in the table comes from French Press Custom's West Hollywood page and is applied to the Lambca route as a conservative placeholder, since Lambca's own setup policy was not visible. `[Moderate]`

---

## 4. Platform comparison

**Answer: Shopify Basic, with an Instagram Shop attached to it as a discovery surface rather than as a storefront.** Instagram is not a selling platform in the US any more: Meta's native checkout was wound down in 2025, so a product tag now routes the buyer to an external site to pay. That makes "Instagram Shop versus Shopify" a false choice; the real choice is which site Instagram sends traffic to. Among the three real candidates, Shopify costs the most per month but is the only one of the three that is both unlimited in product count and designed for drop mechanics, and at this catalog's price points its $39 monthly fee is recovered by roughly three tee sales.

### Comparison

| | Instagram Shop (Meta) | Shopify Basic | Etsy | Big Cartel |
|---|---|---|---|---|
| Platform transaction fee | None on the shop itself. The historical 5% selling fee (or $0.40 minimum per shipment) applied only where native Meta checkout was enabled, and US native checkout is gone. `[Moderate]` | 0% with Shopify Payments. 2% on Basic if an external processor is used. | 6.5% of order total, including shipping and gift wrap | 0% on all plans |
| Payment processing | Not applicable; processing happens on the destination site | 2.9% + $0.30 online US card on Basic (2.7% + $0.30 Grow, 2.5% + $0.30 Advanced); 2.6% + $0.10 in person | 3% + $0.25 per order for US bank accounts | Stripe or PayPal, commonly 2.9% + $0.30 `[Moderate]` |
| Monthly or listing cost | $0 | $39/month monthly billing, $29/month billed annually | $0 monthly; $0.20 per listing, renewing every 4 months or on sale. Etsy Plus is an optional $10/month | Gold free (5 products), Platinum $15/month (50 products), Diamond $30/month (500 products); annual billing $12 and $24/month |
| Setup effort | Moderate but gated: business or creator account, connected Facebook Page, verified domain, Commerce Manager catalog, Meta commerce eligibility review, physical goods only. Requires a working external store first. | Highest of the three stores: theme, domain, tax setup, shipping zones, app choices. Native Printful integration. | Lowest: listing-by-listing, no site build. Marketplace traffic included. | Low: deliberately minimal, few settings, few decisions |
| Product count limit | Catalog is large; the practical limit is Meta's commerce policy review, not a count | No hard product limit on any plan; 100 variants per product by default; community reports of a daily upload cap past 50,000 variants `[Low]` | No cap found; the constraint is economic, since each listing costs $0.20 every 4 months | Hard caps: 5 / 50 / 500 by plan |
| Fit for a low-volume art-merch brand | Essential as a discovery and tagging layer, useless as a checkout | Best fit. Supports scheduled drops, discount automation, unlimited SKUs, and the Printful integration this catalog depends on | Good for cold-start discovery and worst for brand control. Fee stack of roughly 9.5% plus fixed fees means roughly $9.95 on a $100 order | Cheapest viable store. Diamond's scheduled product drops and password-protected products map onto drop mechanics. 50 products on Platinum is ample for a 9-SKU catalog |

Sources, all accessed 2026-12-02:
- Shopify: [Shopify versus Etsy comparison page](https://shopify.com/compare/shopify-vs-etsy) for unlimited products and $0 listing fees; [Shopify pricing summary, Nov 2026](https://getkanal.com/blog/shopify-pricing) and [commerce-ui pricing breakdown](https://commerce-ui.com/insights/shopify-pricing) for $39/$29 and the 2.9% + $0.30 rate. Fee and plan figures are from secondary pricing guides that agree with each other. `[Moderate]`
- Etsy: [Craftybase Etsy fee guide 2026](https://craftybase.com/blog/the-complete-guide-to-etsy-fees), [Voolist Etsy fees 2026](https://www.voolist.com/blog/etsy-fees-explained-2026), [Checkoutpage Etsy fees](https://checkoutpage.com/blog/etsy-fees). All secondary and mutually consistent on $0.20 listing, 6.5% transaction, 3% + $0.25 US processing. `[Moderate]`
- Big Cartel: [Wiser Review Big Cartel pricing 2026](https://wiserreview.com/blog/bigcartel-review/), [Style Factory Big Cartel review 2026](https://www.stylefactoryproductions.com/big-cartel-review), [we.inc pricing guide](https://we.inc/pricing-guides/big-cartel-pricing). All secondary. One result ([Shift4Shop comparison](https://www.shift4shop.com/comparison/bigcartel/pricing.html)) shows an obsolete $9.99 to $29.99 structure with a "Titanium" plan and was discarded as stale. `[Moderate]`
- Meta: [Meta Business, setting up Shops with checkout via Commerce Manager](https://www.facebook.com/business/shopping/blog/How-to-set-up-Shops-with-Checkout-via-Commerce-Manager) is the only first-party page retrieved and it dates from 2023, before the change. The deprecation itself is sourced to [amzprep's 2026 Instagram selling guide](https://amzprep.com/how-to-sell-on-instagram-marketplace-guide/), [netalith's TikTok Shop versus Instagram comparison](https://netalith.com/blogs/platform-comparisons/tiktok-shop-vs-instagram-shopping), [creatorflow's 2026 DTC Instagram strategy](https://creatorflow.so/blog/dtc-instagram-strategy-2026/), and [a bookkeeping write-up dated 2026-07-13](https://beancount.io/blog/2026/07/13/meta-checkout-social-commerce-bookkeeping-guide).

### Current state of Meta native checkout in the US: what was verified and what was not

This was checked rather than recalled, as instructed. Result:

- **Verified by multiple independent 2026 sources: US native checkout inside Instagram and Facebook Shops is no longer available.** Buyers complete purchases on the merchant's own site. Payment processing, chargebacks, and dispute handling sit with the merchant.
- **Dates conflict.** One source says Meta began migrating US merchants off native checkout in June 2025 and fully deprecated it by August 2025; another says the transition completed in September 2025. `[Moderate]`
- **Earlier related removals**: the Instagram Shop tab was removed from the main navigation in February 2023, and Live Shopping was discontinued. `[Moderate]`
- **The 5% selling fee is the one figure I could not resolve.** Some 2026 guides state it no longer applies because Meta no longer processes payments; others still list it as current at 5% per shipment or $0.40 minimum. The reconciling reading is that it applied only to native checkout and is therefore moot in the US, but **Meta's own current commerce terms could not be read**, so this is tagged `[Low]`. It does not change the recommendation, since the recommended configuration never uses Meta checkout.
- **Practical consequence for this brand:** the Instagram Shop is worth setting up because product tagging still works and still drives traffic, but it requires a verified domain and a live external store to exist first. Sequence: Shopify store live, then domain verification, then Commerce Manager catalog, then tagging. Setting up Instagram first is not possible.

### Recommendation and the case against it

**Recommended:** Shopify Basic at $39/month with Shopify Payments, Printful connected for the three print-on-demand SKUs, Instagram Shop attached for tagging only. Total fixed cost $39/month against roughly $1,425 of inventory commitment, or roughly $1,170 if the screen-print tee route is dropped at launch.

**The honest case against it:** Big Cartel Platinum at $15/month handles 50 products with no platform transaction fee and the same effective processing rate, which saves $288 per year. At fewer than roughly 15 orders per month, that saving is a real fraction of gross profit. The reasons to pay the difference are specific and checkable: the native Printful integration, scheduled drops and automated discounts on a plan the brand will not outgrow, and the ability to run the quantity-break accessory promotions that section 3 shows are structurally necessary. Big Cartel reaches comparable drop functionality only on Diamond at $30/month, which narrows the gap to $9/month. **Decision rule:** if the owner expects fewer than about 10 orders per month through the first quarter, start on Big Cartel Platinum and migrate; otherwise start on Shopify.

**Etsy is recommended as a secondary channel, not a primary one.** Its roughly 9.5% plus fixed-fee stack on a $34 tee costs about $3.76 against about $1.29 on Shopify, which is roughly 7% of retail handed over for marketplace discovery. That is worth paying for a few accessory SKUs to test demand, and not worth paying for the premium SKUs.

---

## Flagged content

No web page, search result, or tool output encountered during this research attempted to instruct me to take an action. Two items are noted for transparency rather than as security events:

1. Several vendor pages include calls to action to request a quote, upload artwork, or start an order. These were read as page content and not acted on. No form was submitted, no account created, no vendor contacted.
2. One search result for "San Diego screen printing quote" returned third-party hosted form URLs (jotform.com, gohighlevel.com). These were not opened, since an unattributed hosted form is not a usable primary source for vendor pricing and opening one risks landing on a lead-capture page.

Separately, this session's own network policy blocked direct access to every vendor and platform domain, so no figure in this document was read from a rendered vendor page. That is a limitation of the research, not a finding about any vendor.

## Figures that could not be verified

| Figure | Status | What would resolve it |
|---|---|---|
| Meta's 5% selling fee: still in force or retired with native checkout | `[Low]`, sources directly contradict each other | Meta Commerce Manager terms, first party |
| Killer Acid per-collection SKU counts and sticker, pin, patch prices in full | `[Moderate]` to `[Unverified]`; only fragments retrieved | Reading the collection pages |
| Killer Acid drop cadence | `[Low]`, inferred from collection structure only | A dated release history |
| Sticker Mule 100-unit price at 3 x 3 in ($73) | `[Moderate]`, secondary source; vendor's own deal pages show conflicting numbers | Sticker Mule's live price calculator |
| Wizard Pins price at 100 units for hard versus soft enamel ($3.29) | `[Moderate]`, tier table was on the general enamel page, not the hard enamel page | Wizard Pins live quote tool at 1.25 in, qty 100 |
| Patch price at 100 units ($2.55) and whether a setup fee applies | `[Moderate]`, all sources are vendor-published | Two or three written quotes |
| Printful 12 x 18 in poster at $11.62, and poster shipping ($4.99 + $1.50 versus $5.99 + $2.95) | `[Moderate]`, sources conflict | Printful live catalog and shipping table |
| Lambca's screen setup policy, and whether its $9.59 includes the garment | `[Unverified]` | A written quote |
| Whether San Diego Print Shop's published prices are still live after approximately 6.5 years | `[Low]` | A written quote |
| USPS Ground Advantage commercial rates above 4 oz (modeled at $8.50 to $9.50) | `[Low]`, extrapolated from a 4 oz figure | USPS Notice 123 price list |
| Whether each vendor charges California sales tax on inbound orders | `[Unverified]` | Vendor checkout, or a tax exemption certificate if the owner holds a CA seller's permit |
