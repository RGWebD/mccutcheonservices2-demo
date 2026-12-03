# McCutcheon Services 2 (WEB-16) — research notes

Brief (Reese, pt10u): build "McCutcheon Services 2" from https://share.google/SupEzfRJqopcZzK6Z + http://mccutcheonservices.com, every service and service area on its own page, keep the current site's theme, advanced SEO + AEO.
Earlier builds exist and were NOT touched: RGWebD/mccutcheonservices-demo (WEB-15, /workspace/web15) and RGWebD/mccutcheonservices (underground-utility concept).
Research reused from /workspace/web15 (site text scrape, Wix images, theme.md, identity notes) and extended with the GBP.

## Google Business Profile (new in this build)
- share.google → Google Search kgmid=/g/11zx5dgz_w "McCutcheon Services, LLC."
- CID 12753711808524810989 (0xb0fe49515ad37aed) → https://www.google.com/maps?cid=12753711808524810989
- Category: Excavating contractor. Phone (352) 843-3665. Website mccutcheonservices.com. Hours: Open 24 hours, every day.
- Pin 29.174022,-82.140464 (Ocala). No street address shown (service-area listing).
- Reviews: none ("Be the first to review"). → no aggregateRating anywhere.
- From the owner (full text, src/share.html): "McCutcheon Services, LLC. specializes in underground utility and excavation services. We provide dependable solutions for water, sewer, electrical, drainage systems, and utility trenching. Whether it's a small residential project or underground utility work for a contractor, we take pride in quality workmanship, attention to detail, and getting the job done right. 📍 Serving our local community 🚜 Underground Utility & Excavation 💧 Water • Sewer • Electrical • Drainage 📞 352-843-3665"
- 11 photos: g01 badge logo (names MARK McCUTCHEON, 352-843-3665, Water/Sewer/Electrical/Drainage Systems/Utility Trenching), g02 operator on Kubota KX030-4 in open field (new), g03 trench (larger copy of Wix trench-pipe), g04/g05/g07/g09 = Wix copies, g06 excavator on flatbed trailer (new), g08 trench at sunset (new), g10 wide yard (new). One more was a non-image response.
- Google AI overview also cites Sunbiz (L26000296789, filed 2026-05-28, manager Mark K. McCutcheon, principal 5210 NE 115th Ct, Silver Springs 34488) and warns about the defunct refrigeration McCutcheon Services (4831 NE 7th St, 352-843-3615). Street address NOT published.

## Current website (Wix) — see /workspace/web15/web/*.txt
Services (5): Utility Trenching; Excavation; Grading; Drainage; Site Work (card copy quoted verbatim as "theirs" on each page).
Contact copy, mission, reviews intro, 3 reviews (Michael Anthony, Celeste V., Connie A.) all verbatim. "10 YEARS INDUSTRY EXPERIENCE" badge. Free estimate promise. Commercial/Residential form choice.

## Service pages (15) — sub-pages split from their own named items
Underground: utility-trenching; water-line-trenching; sewer-line-trenching; electrical-communication-trenching (from "water, sewer, electrical, gas and communication lines")
Excavation: excavation; foundation-basement-excavation; pond-excavation; building-pads (from "Foundations, basements, ponds and pads")
Grading: grading; driveway-grading (from "driveways, lots, lawns and building pads")
Drainage: drainage; french-drains; culverts-swales (from "French drains, culverts, swales and storm lines")
Site work: land-clearing (homepage meta + "Clearing"); site-preparation (demolition prep, hauling, full site prep)
General process facts used: Sunshine 811 / Ch. 556 F.S. two full business days; APWA color code; private lines not marked; NEC sets burial depths (no numbers); permits vary (no specifics); gravity sewer slope. No depths, prices, license or insurance claims.
Inferred detail to flag: pond clean-outs/reshaping, culvert/permit notes, "who installs the pipe" framing (we dig and backfill; trades install).

## Area pages (8)
Ocala, Silver Springs (GBP/Google overview base area), Belleview, Dunnellon, McIntosh, Reddick, Marion County, Surrounding Counties (one regional page listing the 7 bordering counties: Alachua, Putnam, Volusia, Lake, Sumter, Citrus, Levy). Local notes = general geography (Ocala Limestone/karst, Horse Capital of the World, Silver River headspring, Rainbow + Withlacoochee in Dunnellon, Orange Lake/historic district in McIntosh, horse farms in Reddick, Ocala National Forest). No claimed past jobs per town.

## Photos used
hero-palms (Wix hero), operator-field (g02), trench-pipe (g03), driveway-sunset, dirt-grade, trailer (g06), yard-machine, trench-sunset (g08), trench-fence, yard-wide (g10). Logos: Wix transparent header logo (upscaled in WEB-15), Wix phone lockup (footer), GBP badge (About, owner chip, favicons, OG). Nothing blurred: no plates, bystanders or other businesses visible. Operator in g02 seen in profile at small size (not identified on the page).

## 2026-12-03 client edits (via Reese)
- Service areas = exactly 9 counties: Levy, Alachua, Putnam, Flagler, Marion, Citrus, Sumter, Lake, Volusia (one page each, data_areas.py). County copy uses general geography only (seats, towns, rivers/lakes/springs/coast); no claimed past jobs per county.
- Old town pages (ocala, silver-springs, belleview, dunnellon, mcintosh, reddick) meta-refresh to /service-areas/marion-county/; surrounding-counties -> /service-areas/. Stubs are noindex and out of the sitemap.
- Hours: Mon-Fri 6:30 AM-6:00 PM, closed Sat-Sun (client). Live open/closed badge in main.js (America/New_York).
- Email: Mccutcheonservicesllc@gmail.com (client casing).
- Quote forms POST via FormSubmit AJAX to https://formsubmit.co/ajax/Mccutcheonservicesllc@gmail.com (client-requested exception to the no-live-forms rule). First submission triggers a one-time FormSubmit activation email to that inbox. Never test-submit from QA.
- Removed: all photo captions (gallery, frames, lightbox, ImageObject caption), the orange stats block.
