# Nanjing World Literature Salon - final web assets

Page: `blog-posts/nanjing-world-literature-salon.html`. Existing project ID `literature-museum` is first in Architectural Design, sharing the same data for sidebar and home cards. Home image/title/view all link to this page.

Year 2022. Type: Cultural Architecture & Adaptive Reuse. Design team: Architects & Engineers Co., Ltd. of Southeast University. Project lead: Wei Chen. Role: Tea Room Design & Documentation, Interior Renderings. The body section heading is Tea House; existing anchor `tea-room` is preserved.

## Current public references

9 unique image files / 5,653,170 bytes (5.65 MB), including the independent home cover. Each file is counted once. Original backups are excluded.

| Current file | Bytes |
| --- | ---: |
| `assets/projects/world-literature-salon/hero-courtyard-airy.webp` | 998,778 |
| `assets/projects/world-literature-salon/site-aerial-airy.webp` | 738,190 |
| `assets/projects/world-literature-salon/landscape-illustration-neutral.webp` | 1,443,180 |
| `assets/projects/world-literature-salon/walkway-lounge-final.webp` | 671,978 |
| `assets/projects/world-literature-salon/lounge-courtyard-built-airy.webp` | 219,948 |
| `assets/projects/world-literature-salon/main-hall-exhibition-final.webp` | 242,574 |
| `assets/projects/world-literature-salon/main-hall-south-built-airy.webp` | 421,072 |
| `assets/projects/world-literature-salon/main-hall-section-transparent.webp` | 683,744 |
| `assets/thumbnails/world-literature-salon-aerial-cover.webp` | 233,706 |

## Sources and placement

The project introduction occupies printed pages 39-42 (DOI ending 202404008). Wei Chen's design essay occupies printed pages 43-45 (DOI ending 202404009), with independent figure numbering.

- Home cover: introduction p.39 fig.1, original southeast aerial. The focused 3:2 crop (1800,2600,3750,3900) is graded separately, with muted surroundings and selectively brighter natural yellow walls. The wider temple/slope composition was tested at actual card size and rejected because the salon became too small. The selected cover and all three links remain unchanged in this final pass.
- Hero: introduction pp.40-41 fig.2, the complete courtyard photo joined from original embedded parts 42 and 58. No duplicate body copy.
- Overview aerial: introduction p.39 fig.1, displayed at full narrative-column width with its original existing web ratio.
- Landscape illustration: design essay p.43 fig.1. Caption: Landscape illustration by Ming Cao. The final neutral export starts from the untouched CMYK source, retains the earlier restrained local contrast and brushwork, reduces green bias and balances the paper to a natural warm gray. It is lossless WebP.
- Covered walkway: introduction p.41 fig.3, in Tea House. The graded 1800 x 1463 source is cropped to (0,180,1800,1210), producing 1800 x 1030. Top and bottom are reduced while keeping the main hall/lounge connection, courtyard, platform and planting. It displays at the unchanged body width, with no secondary CSS crop.
- Lounge/courtyard: design essay p.45 fig.7, unchanged. The original article calls it a lounge, not a confirmed tea house. No absent personal drawings or renderings are invented.
- Main hall exhibition: introduction p.42 fig.5. The graded 1545 x 1103 source is cropped only from the bottom to (0,0,1545,940). The roof, skylights and upper exhibition space remain. It displays at the unchanged body width and natural cropped ratio.
- Main hall south elevation: introduction p.42 fig.4, unchanged.
- East-west sectional perspective: introduction p.42, unnumbered. Preserved source render at PDF rectangle (28,558,399,688), 6x. Crop (550,0,2226,780) removes the detached left legend. The lossless transparent 1676 x 780 export preserves fine gray lines, shadows and red in-image numbers; algebraic white unmatting has a zero-error white-background reconstruction. Exact caption: East–west sectional perspective of the main hall. The 10 HTML English notes remain below it, in original 1-10 order, left aligned at .78rem. The separate team-credit line is removed as requested.

## Credits

Built photos in the introduction are credited to Bowen Hou on p.40. The essay's p.45 source note credits figure 2 to Qinghui Wu, figures 5/6/8 to Bowen Hou, and other images as photographed/provided by the author. The used figure 7 remains credited as supplied by Wei Chen. The page consolidates photographic credits near its two DOI links. Illustration credit remains with its caption.

## Original preservation and PDF publication

The complete original PDF remains local at `processing/source-documents/world-literature-salon/39-45世界文学客厅（南京）.pdf`. The existing `.gitignore` excludes `processing/`. There is no public PDF copy, PDF link, download or video file. Publication references use the two supplied DOI links.

Raw embedded original photos, the original illustration JPEG, original section image data and the normalized section-source PNG are retained under `processing/world-literature-salon/`. The joined full courtyard master is also retained. Their hashes are recorded and verified in `final-pass/preserved-source-hashes.json`. Replaced public WebP versions are derivatives, not the unique original sources.

## Current processing and verification

`processing/world-literature-salon/final-pass/build.py` reproducibly generates the final cropped photos and neutral illustration from preserved source files and established individual photo profiles. Existing photo grading recipes and the aerial-cover recipe remain as provenance. Temporary browser snapshots, old web exports, obsolete browser-check scripts and redundant preview images are removed after reference checks. The last requested actual-size cover comparison is retained at `processing/world-literature-salon/layout-refinement/cover-comparison.png`.

Final browser checks at 1536px and 390px cover actual response bytes for new files, full-column display widths, unchanged crop proportions on mobile, project lead / Wei Chen, Tea House, removal of the separate section credit, all 10 numbered notes, current home-card image and three entrances, DOI-link destinations, no local 404 or JavaScript errors, and Back to Projects. The final checker and its JSON audit remain in `processing/world-literature-salon/final-pass/`. Screenshots used for inspection are cleaned afterward.

The original filming/editing statement remains; no Watch the project film link appears until a genuine YouTube URL is supplied. Personal tea-house drawings and renderings were not present in the inspected repo; prior suggested flat-project filenames may still be used if supplied later.
