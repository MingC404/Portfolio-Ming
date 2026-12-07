# Crab Field Transit Hub - page assets

Page: `blog-posts/crab-field-transit-hub.html`. Shared project ID: `station-market`.

Nine unique source PNGs are preserved unchanged; two byte-identical copies of structure-model.png were removed. Web images are separate exports; the home card uses the separately supplied thumbnail, not the panoramic hero.

## Published image references

| Web file | Original source | Dimensions | Web size |
| --- | --- | --- | --- |
| `hero.webp` | `title-img1.png` | 1549 x 352 | 75.9 KiB |
| `site-model.webp` | `site-plan.png` | 1800 x 848 | 170.8 KiB |
| `structure-model.webp` | `structure-model.png` | 1800 x 955 | 127.8 KiB |
| `market-space-1.webp` | `title-img2.png` | 1500 x 718 | 78.2 KiB |
| `market-space-2.webp` | `title-img3.png` | 1500 x 740 | 84.6 KiB |
| `detail-column.webp` | `detail-model.png` | 1200 x 829 | 67.8 KiB |
| `detail-front.webp` | `detail-model.png` | 1200 x 827 | 79.4 KiB |
| `site-strategy-1.webp` | `design-strategy.png` | 1500 x 924 | 254.9 KiB |
| `site-strategy-2.webp` | `design-strategy.png` | 1500 x 939 | 265.6 KiB |
| `vehicle-routes.webp` | `circulation-analysis.png` | 2000 x 1675 | 1469.3 KiB |
| `transfer-routes.webp` | `circulation-analysis.png` | 2000 x 1693 | 1288.9 KiB |
| `pedestrian-routes.webp` | `circulation-analysis.png` | 2000 x 1681 | 1293.3 KiB |
| `market-plan-detail.webp` | `plan.png` | 2000 x 1100 | 112.2 KiB |
| `ground-floor.webp` | `plan.png` | 2400 x 3239 | 2093.9 KiB |
| `../../thumbnails/crab-field-transit-hub.webp` | `structure-model.png` | 1100 x 584 | 57.7 KiB |

Paths in the table are relative to this directory; `../../thumbnails/` resolves to `assets/thumbnails/`.

## Selection and layout

- Hero: `title-img1.png` -> `hero.webp`. The complete panoramic station-model photograph is displayed at its native aspect ratio, including its existing base edge. No additional scene crop is applied by the container.
- Thumbnail: `assets/thumbnails/crab-field-transit-hub.webp` is retained. Its original PNG was byte-identical to `structure-model.png`, which is the canonical source. The existing card cover component uses `object-fit: cover`.
- Site and station market: `site-plan.png` is an overall model photograph, despite the filename. The last two complete diagrams in `design-strategy.png` are shown as a compact group. The left/ground-floor composition of `plan.png` is shown separately, followed by an enlarged market detail. The upper-floor composition remains in the preserved source file and is not displayed.
- Transfers: all three complete exploded circulation diagrams are retained, in vehicle / passenger-transfer / walking-and-market order. Fine drawings link directly to their processed image files for closer inspection on a small screen.
- Structure and space: the original model close-up, two complementary overhead views, and two complete detail-model views. White scan gutters were excluded from the two detail crops; model bases remain visible.

## Background and text processing

- Drawing exports use lossless RGBA WebP. Neutral near-white paper is removed from exterior and enclosed negative space; darker linework is retained. Enclosed room-floor fills are protected in the plans. Model photographs are not subjected to background removal.
- Circulation text is replaced only within the colored lettering regions, preserving neutral CAD lines, route lines, leader dots and each original route color. Labels cover light rail, coaches, maintenance, layover, cars, buses, cycleway, dining, market, crab specialties, Crab Field Park and walking routes.
- The ground-floor plan uses concise English room and transport labels; the market enlargement provides larger labels for stalls and support spaces. The original arrows and numerical annotation are retained.
- One technical abbreviation needs confirmation: `plan.png` uses 整流变. The working label is **Rectifier**; please confirm the intended full equipment name before expanding it.

- In `plan.png`, 楼梯间 overlaps stair-tread linework. That source annotation is preserved rather than erased; **Stairs** is added in clear space below it.

## Local checks

- Desktop 1536 px and phone 390 px: clicked all three home-card links, expanded the sidebar project without navigation, then followed its view link.
- Checked regular-weight title, three centered information rows, unchanged full panorama aspect, narrow body, all 14 detail images, transparent background samples and Back to Projects anchor.
- Browser report/screenshots: `.preview/crab-final-review/`. All original source hashes match the pre-edit inventory.

## Display-width and cleanup revision

- Ground-floor plan: up to 40rem (640px); circulation diagrams: up to 36rem (576px), centered at their original aspect ratios. Narrow screens retain the available narrative width.
- All 14 referenced detail WebPs and the existing thumbnail WebP remain unchanged, preserving fine labels, arrows and transparency.
- Only duplicate source copies and obsolete project-specific previews are removed. Unique originals, shared components and other projects are retained. The reusable export script has been relocated to the latest review directory.
- Exact deletion inventory, original hashes and space accounting: `.preview/crab-final-review/cleanup.json`.

## Final plan order and web-image optimization

- The complete ground-floor plan and its unchanged caption now directly precede Back to Projects, after Structure & Space. No Drawings section was added. All circulation figures remain in their existing section and order.
- Four large transparent web drawings were resized to retain more than three times their desktop display width, then encoded as lossless WebP. Actual image dimensions are recorded above. Original source PNGs, all photographs, and the separate home thumbnail are unchanged.
- Image inventory (project directory plus the separate home thumbnail): 24 files / 61671199 bytes before, 24 files / 60029069 bytes after. All are referenced web images or unique originals; no independent source was deleted.
- Rejected compression trials, temporary comparison exports and superseded plan-only screenshots were removed. Current screenshots show the plan, its caption and the return link together.
- Latest optimization inventory: `.preview/crab-final-review/optimization.json`.

## Current web-image budget

Each actual file is counted once, including the home thumbnail, hero and body images. Original source backups are excluded from the web total.

- Web images: 15 files / 7,700,742 bytes before; 15 files / 7,392,686 bytes after.
- Preserved source backups: 9 files / 52,328,327 bytes. Source hashes verified unchanged.
- All plans, circulation diagrams and analysis images remain unchanged in resolution and encoding to protect small labels and fine lines. Model photographs use suitable 1000-1600px exports; the complete 1549px panorama is retained. The separate thumbnail is 800px wide.
- Existing page styles and crop positions are unchanged. Heroes retain high fetch priority; body figures use native lazy loading. Superseded canonical web encodings were replaced after candidate preview, without keeping duplicate versions.

| Current referenced file | Bytes | Dimensions |
| --- | ---: | --- |
| `assets/projects/crab-field-transit-hub/detail-column.webp` | 37,858 | 1000 x 691 |
| `assets/projects/crab-field-transit-hub/detail-front.webp` | 48,546 | 1000 x 689 |
| `assets/projects/crab-field-transit-hub/ground-floor.webp` | 2,144,142 | 2400 x 3239 |
| `assets/projects/crab-field-transit-hub/hero.webp` | 65,706 | 1549 x 352 |
| `assets/projects/crab-field-transit-hub/market-plan-detail.webp` | 114,936 | 2000 x 1100 |
| `assets/projects/crab-field-transit-hub/market-space-1.webp` | 36,406 | 1000 x 479 |
| `assets/projects/crab-field-transit-hub/market-space-2.webp` | 41,014 | 1000 x 493 |
| `assets/projects/crab-field-transit-hub/pedestrian-routes.webp` | 1,324,308 | 2000 x 1681 |
| `assets/projects/crab-field-transit-hub/site-model.webp` | 111,680 | 1600 x 754 |
| `assets/projects/crab-field-transit-hub/site-strategy-1.webp` | 260,978 | 1500 x 924 |
| `assets/projects/crab-field-transit-hub/site-strategy-2.webp` | 271,998 | 1500 x 939 |
| `assets/projects/crab-field-transit-hub/structure-model.webp` | 79,244 | 1600 x 849 |
| `assets/projects/crab-field-transit-hub/transfer-routes.webp` | 1,319,796 | 2000 x 1693 |
| `assets/projects/crab-field-transit-hub/vehicle-routes.webp` | 1,504,562 | 2000 x 1675 |
| `assets/thumbnails/crab-field-transit-hub.webp` | 31,512 | 800 x 425 |

Verification and full inventories: `.preview/portfolio-image-review/`.
