from pathlib import Path
import json
R=Path('assets/projects/courtyard-housing');V=Path('.preview/courtyard-final-review');plan=json.loads((V/'cleanup-plan.json').read_text());compression=json.loads((V/'compression.json').read_text())
roles=[('Hero','title-img.webp','title-img.png.pdf'),('Site Analysis, roads','site-analysis-roads.webp','site-analysis1.png'),('Site Analysis, context','site-analysis-context.webp','site-analysis1.png'),('Site planning concepts','site-strategy.webp','site-plan1.png.pdf'),('Exploded design strategy','design-strategy.webp','site-analysis.png'),('Household A','households-a.webp','site-plan1.png.pdf'),('Household B','households-b.webp','site-plan1.png.pdf'),('Household C','households-c.webp','site-plan1.png.pdf'),('Ventilation','ventilation-strategy.webp','site-plan1.png.pdf'),('Unit A','unit-types-a.webp','unit-types-AB.png / unit-types-AB.pdf'),('Unit B','unit-types-b.webp','unit-types-AB.png / unit-types-AB.pdf'),('Unit C, first panel','unit-types-c1.webp','unit-types-C.png'),('Unit C, second panel','unit-types-c2.webp','unit-types-C.png'),('Cluster A','cluster-a.webp','courtyard-clusters.png'),('Cluster B','cluster-b.webp','courtyard-clusters.png'),('Cluster C','cluster-c.webp','courtyard-clusters.png'),('Courtyard perspective','courtyard-view.webp','courtyard-clusters.png')]
s='''# Courtyard Housing assets

## Current references

The detail page uses exactly one canonical WebP per image below. The home card continues to use `assets/thumbnails/courtyard-housing.png` (the independent original thumbnail). The sidebar uses project data and the detail-page link; it does not load a separate project image.

All filenames in this table are relative to `assets/projects/courtyard-housing/`.

| Use | Published image | Original source |
| --- | --- | --- |
'''
for role,file,source in roles:s+=f'| {role} | `{file}` | `{source}` |\n'
s+='''
## Preserved original sources

'''+''.join('- `'+n+'`\n'for n in plan['sources'])+'''
Each original is retained once and unchanged. The AB PDF and PNG contain the same-sized raster but are **not pixel-identical**; both source formats are preserved. No source file is removed on an assumption that it is redundant.

## Final repairs

C-2 was rebuilt from the uncut `unit-types-C.png`. The lower-left model projection and complete base are restored, with a small transparent perimeter. The original Area C lettering is copied from the source rather than redrawn. The C-2 / Family edit is confined to its small label region, to the left of the C. The previously localized metric block and technical body are retained. The detail image uses `object-fit: contain` with its natural aspect ratio; its figure container does not crop it again.

Cluster A changes only the enclosed white triangle in the large A to alpha transparency. Its dimensions and existing shared 1:300 display calibration remain unchanged: A 1947px at 75.08677208%, B 2286px at 88.16043193%, C 2593px at 100% of the narrative column. The crops came from one original raster sheet at equal source pixel density.

## Web exports

Unit sheets are exported at 2160px width (three times the 720px desktop narrative column) and stored with lossless WebP encoding after resizing. Before/after comparisons rendered at 720px show mean channel differences below 0.3/255 for A, B and C-1, with fine linework checked in the actual page. C-2 is checked against its original model/header. The hero remains 2800px wide; the courtyard photograph is 1800px wide, both encoded from their PNG intermediates at photo quality 90.

| Image | Previous web bytes | Current web bytes |
| --- | ---: | ---: |
'''
for item in compression:s+=f"| `{item['file']}` | {item['before']:,} | {item['after']:,} |\n"
s+=f"\nSix optimized images total: {sum(x['before']for x in compression):,} → {sum(x['after']for x in compression):,} bytes.\n"
s+='''
## Cleanup ledger

Runtime references were audited across HTML, JS and CSS/JSON files, excluding tool previews. The new references were previewed before deleting superseded copies. The following old web exports and placeholder have been replaced and have no runtime references:

'''+''.join('- `'+Path(x['path']).name+'`\n'for x in plan['assetDeletes'])+'''
Related temporary Courtyard Housing exports and old preview files are also removed. Final checks and selected screenshots are kept under `.preview/courtyard-final-review/`.

## Retained content notes

Narrative order, narrow column, year 2018, authors, role, metrics, household labels and navigation are retained. The complete two-image Site Analysis group is used; environmental-calculation fragments are not mixed into it. Earlier unresolved source terminology (B-1-2 “提供两户对拼”) and the unspecified basis of Parking Ratio 1.87 are unchanged.
'''
(R/'ASSETS.md').write_text(s,encoding='utf8',newline='\n')
print('Canonical asset ledger and full deletion list written.')
