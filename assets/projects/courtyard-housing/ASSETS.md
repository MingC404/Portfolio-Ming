# Courtyard Housing assets

## Current references

The detail page uses exactly one canonical WebP per image below. The home card uses `assets/thumbnails/courtyard-housing.webp`; its independent original PNG is retained as a source backup. The sidebar uses project data and the detail-page link; it does not load a separate project image.

All filenames in this table are relative to `assets/projects/courtyard-housing/`.

| Use | Published image | Original source |
| --- | --- | --- |
| Hero | `title-img.webp` | `title-img.png.pdf` |
| Site Analysis, roads | `site-analysis-roads.webp` | `site-analysis1.png` |
| Site Analysis, context | `site-analysis-context.webp` | `site-analysis1.png` |
| Site planning concepts | `site-strategy.webp` | `site-plan1.png.pdf` |
| Exploded design strategy | `design-strategy.webp` | `site-analysis.png` |
| Household A | `households-a.webp` | `site-plan1.png.pdf` |
| Household B | `households-b.webp` | `site-plan1.png.pdf` |
| Household C | `households-c.webp` | `site-plan1.png.pdf` |
| Ventilation | `ventilation-strategy.webp` | `site-plan1.png.pdf` |
| Unit A | `unit-types-a.webp` | `unit-types-AB.png / unit-types-AB.pdf` |
| Unit B | `unit-types-b.webp` | `unit-types-AB.png / unit-types-AB.pdf` |
| Unit C, first panel | `unit-types-c1.webp` | `unit-types-C.png` |
| Unit C, second panel | `unit-types-c2.webp` | `unit-types-C.png` |
| Cluster A | `cluster-a.webp` | `courtyard-clusters.png` |
| Cluster B | `cluster-b.webp` | `courtyard-clusters.png` |
| Cluster C | `cluster-c.webp` | `courtyard-clusters.png` |
| Courtyard perspective | `courtyard-view.webp` | `courtyard-clusters.png` |

## Preserved original sources

- `courtyard-clusters.png`
- `site-analysis.png`
- `site-analysis1.png`
- `site-plan1.png.pdf`
- `title-img.png.pdf`
- `unit-types-AB.pdf`
- `unit-types-AB.png`
- `unit-types-C.png`

Each original is retained once and unchanged. The AB PDF and PNG contain the same-sized raster but are **not pixel-identical**; both source formats are preserved. No source file is removed on an assumption that it is redundant.

## Final repairs

C-2 was rebuilt from the uncut `unit-types-C.png`. The lower-left model projection and complete base are restored, with a small transparent perimeter. The original Area C lettering is copied from the source rather than redrawn. The C-2 / Family edit is confined to its small label region, to the left of the C. The previously localized metric block and technical body are retained. The detail image uses `object-fit: contain` with its natural aspect ratio; its figure container does not crop it again.

Cluster A changes only the enclosed white triangle in the large A to alpha transparency. Its dimensions and existing shared 1:300 display calibration remain unchanged: A 1947px at 75.08677208%, B 2286px at 88.16043193%, C 2593px at 100% of the narrative column. The crops came from one original raster sheet at equal source pixel density.

## Earlier web exports (history)

Unit sheets are exported at 2160px width (three times the 720px desktop narrative column) and stored with lossless WebP encoding after resizing. Before/after comparisons rendered at 720px show mean channel differences below 0.3/255 for A, B and C-1, with fine linework checked in the actual page. C-2 is checked against its original model/header. The hero remains 2800px wide; the courtyard photograph is 1800px wide, both encoded from their PNG intermediates at photo quality 90.

| Image | Previous web bytes | Current web bytes |
| --- | ---: | ---: |
| `unit-types-a.webp` | 2,821,868 | 1,989,658 |
| `unit-types-b.webp` | 3,985,544 | 2,699,692 |
| `unit-types-c1.webp` | 2,856,432 | 2,041,466 |
| `unit-types-c2.webp` | 2,673,122 | 1,716,458 |
| `title-img.webp` | 903,576 | 793,418 |
| `courtyard-view.webp` | 1,335,272 | 702,192 |

Six optimized images total: 14,575,814 → 9,942,884 bytes.

## Cleanup ledger

Runtime references were audited across HTML, JS and CSS/JSON files, excluding tool previews. The new references were previewed before deleting superseded copies. The following old web exports and placeholder have been replaced and have no runtime references:

- `.gitkeep`
- `cluster-a-clear.webp`
- `cluster-a-web.png`
- `cluster-a-web.webp`
- `cluster-b-clear.webp`
- `cluster-b-web.png`
- `cluster-b-web.webp`
- `cluster-c-clear.webp`
- `cluster-c-web.png`
- `cluster-c-web.webp`
- `courtyard-view-web.png`
- `courtyard-view-web.webp`
- `design-strategy-alpha.webp`
- `design-strategy-clear.webp`
- `households-a-clear.webp`
- `households-a-diagram-alpha.webp`
- `households-a-web.webp`
- `households-b-clear.webp`
- `households-b-diagram-alpha.webp`
- `households-b-web.webp`
- `households-c-clear.webp`
- `households-c-diagram-alpha.webp`
- `households-c-web.webp`
- `site-analysis-context-group.webp`
- `site-analysis-roads-group.webp`
- `site-analysis-web.webp`
- `site-context-detail.webp`
- `site-daylight-detail.webp`
- `site-strategy-clear.webp`
- `site-strategy-web.png`
- `site-strategy-web.webp`
- `title-img-web.png`
- `title-img-web.webp`
- `unit-types-a-alpha.webp`
- `unit-types-a-clear.webp`
- `unit-types-a-web.png`
- `unit-types-a-web.webp`
- `unit-types-b-alpha.webp`
- `unit-types-b-clear.webp`
- `unit-types-b-web.png`
- `unit-types-b-web.webp`
- `unit-types-c1-alpha.webp`
- `unit-types-c1-clear.webp`
- `unit-types-c1-web.png`
- `unit-types-c1-web.webp`
- `unit-types-c2-alpha.webp`
- `unit-types-c2-clear.webp`
- `unit-types-c2-web.png`
- `unit-types-c2-web.webp`
- `ventilation-strategy-clear.webp`
- `ventilation-strategy-web.png`
- `ventilation-strategy-web.webp`

Related temporary Courtyard Housing exports and old preview files are also removed. Final checks and selected screenshots are kept under `.preview/courtyard-final-review/`.

## Retained content notes

Narrative order, narrow column, year 2018, authors, role, metrics, household labels and navigation are retained. The complete two-image Site Analysis group is used; environmental-calculation fragments are not mixed into it. Earlier unresolved source terminology (B-1-2 “提供两户对拼”) and the unspecified basis of Parking Ratio 1.87 are unchanged.

## Current web-image budget

Each actual file is counted once, including the home thumbnail, hero and body images. Original source backups are excluded from the web total.

- Web images: 18 files / 13,479,986 bytes before; 18 files / 7,889,772 bytes after.
- Preserved source backups: 9 files / 95,789,955 bytes. Source hashes verified unchanged.
- Mixed model/render/drawing sheets retain their 2160px resolution and exact alpha mask, using quality-98 WebP color encoding. Pure diagrams and calibrated cluster drawings remain unchanged. Photos use quality 87; the separate 800px thumbnail uses quality 88. The original thumbnail PNG is retained as a backup, not loaded by the site.
- Existing page styles and crop positions are unchanged. Heroes retain high fetch priority; body figures use native lazy loading. Superseded canonical web encodings were replaced after candidate preview, without keeping duplicate versions.

| Current referenced file | Bytes | Dimensions |
| --- | ---: | --- |
| `assets/projects/courtyard-housing/cluster-a.webp` | 480,126 | 1947 x 2223 |
| `assets/projects/courtyard-housing/cluster-b.webp` | 724,584 | 2286 x 1832 |
| `assets/projects/courtyard-housing/cluster-c.webp` | 833,880 | 2593 x 2164 |
| `assets/projects/courtyard-housing/courtyard-view.webp` | 465,954 | 1600 x 1078 |
| `assets/projects/courtyard-housing/design-strategy.webp` | 673,004 | 1029 x 2166 |
| `assets/projects/courtyard-housing/households-a.webp` | 18,094 | 634 x 198 |
| `assets/projects/courtyard-housing/households-b.webp` | 17,036 | 635 x 196 |
| `assets/projects/courtyard-housing/households-c.webp` | 34,256 | 558 x 449 |
| `assets/projects/courtyard-housing/site-analysis-context.webp` | 166,690 | 888 x 730 |
| `assets/projects/courtyard-housing/site-analysis-roads.webp` | 212,194 | 958 x 736 |
| `assets/projects/courtyard-housing/site-strategy.webp` | 108,168 | 2216 x 1151 |
| `assets/projects/courtyard-housing/title-img.webp` | 643,746 | 2800 x 1449 |
| `assets/projects/courtyard-housing/unit-types-a.webp` | 787,348 | 2160 x 2320 |
| `assets/projects/courtyard-housing/unit-types-b.webp` | 1,086,324 | 2160 x 2390 |
| `assets/projects/courtyard-housing/unit-types-c1.webp` | 857,992 | 2160 x 2304 |
| `assets/projects/courtyard-housing/unit-types-c2.webp` | 695,242 | 2160 x 2273 |
| `assets/projects/courtyard-housing/ventilation-strategy.webp` | 37,508 | 1914 x 365 |
| `assets/thumbnails/courtyard-housing.webp` | 47,626 | 800 x 513 |

Verification and full inventories: `.preview/portfolio-image-review/`.
