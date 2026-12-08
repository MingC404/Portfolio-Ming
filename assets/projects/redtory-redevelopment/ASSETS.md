# Redtory Redevelopment

Published page: `blog-posts/redtory-redevelopment.html`. The homepage and sidebar use the shared entry in `js/project-list.js`.

The project display year is 2023, as supplied by Ming. Source study dates remain October 2022 (GCDI) and 14 October 2022 (Aedas). The displayed status is Under construction, as subsequently confirmed by Ming. Views are labeled as existing site, design study, or proposed view. Consultant work and Ming's contribution are described separately from consultant-produced images.

## Web images

All paths below are relative to the repository root. The nine unique web images total approximately 8.64 MB (decimal). Photographs and perspectives use high-quality WebP; context, street-scale and plan drawings use lossless WebP to preserve fine linework, labels and legends. Detail images open at their supplied web resolution and use native lazy loading below the hero.

| Published image | Source | Position |
| --- | --- | --- |
| `assets/thumbnails/redtory-thumbnail.webp` | Supplied `redtory-redevelopment.png`; existing-site brick walls and chimney | Homepage card |
| `assets/projects/redtory-redevelopment/redtory-hero.webp` | Supplied `view.png`; existing-site aerial | Wide hero |
| `assets/projects/redtory-redevelopment/redtory-site-context-en.webp` | GCDI spatial study, PDF p. 7; quieted background, original technical paths, English labels | Site & Industrial Heritage |
| `assets/projects/redtory-redevelopment/redtory-industrial-heritage.webp` | Left: supplied `picture3.png`; right: GCDI spatial study, PDF p. 14 | Site & Industrial Heritage |
| `assets/projects/redtory-redevelopment/redtory-street-scale-en.webp` | GCDI spatial study, PDF p. 18; quieted map/photos, English Main street / Lane / Alley key | Street Scale & Reuse |
| `assets/projects/redtory-redevelopment/redtory-site-plan-en.webp` | GCDI spatial study, PDF p. 39; muted, English-localized plan comparison, excluding the separate numerical tables | Street Scale & Reuse |
| `assets/projects/redtory-redevelopment/redtory-aedas-overall.webp` | Aedas PPTX, slide 105, embedded `image244.jpeg` (3485 x 2000 original) | Street Scale & Reuse; overall new / existing relationship |
| `assets/projects/redtory-redevelopment/redtory-aedas-public-space.webp` | Aedas PPTX, slide 104, embedded `image243.jpeg` (3088 x 2000 original) | Street Scale & Reuse; pedestrian-level public space |
| `assets/projects/redtory-redevelopment/redtory-existing-chimney.webp` | Supplied `redtory-redevelopment.png` (2157 x 1220 original), complete wide framing | First figure in Site & Industrial Heritage, following introduction |

Page references are one-based source PDF pages; slide references are one-based PowerPoint slide numbers. PDF pp. 40–42 contain reference examples and were not presented as Redtory designs. The former GCDI pp. 48-49 scheme views and Aedas slide 102 view have now been replaced by Aedas slides 105 and 104. Superseded unreferenced exports have been removed; the source documents remain preserved. The context and street-scale boards now have English annotations; the plan-comparison board has also been localized in place, with original dimensions, zone numbers and corresponding legend colors retained. Left-plan colors on p. 39: magenta = historic buildings retained; cyan = buildings with traditional character retained; orange = other buildings retained; gray = other buildings identified for removal.

The edited analysis boards are non-destructive exports from the preserved source documents. The plan-comparison board uses native PDF compositing for muted colors and native English text; the original complete PDF is retained. Built-in imagegen was used for muted photo backgrounds only; source PDF geometry and dimension paths were reused for the site diagram, and English text was typeset natively. The street map's original linework was retained with a translucent warm-neutral veil. Exact prompts and editable working PDFs are kept under `processing/redtory-redevelopment/`. No CSS image filter is applied on the published page.

The coordination text describes outreach, proposal/fee comparison, design-team presentations and review materials. Per Ming's subsequent confirmation, Benjamin Wood, SOM, Foster + Partners, OMA and Aedas are identified as firms that took part in the bid process. No selection or appointment is inferred. Both current Aedas views are explicitly credited "Design study by Aedas." Their context was verified against slide 98 (north-zone new complex / old factory area), slides 99-100 (program and circulation), and slide 107 (transition to central-west-zone design). Slides 101-106 are consistent views of the same proposed north-zone scheme. The separate reference-case material, including slides 120, 123 and 133, is not used. No whole-slide screenshot or case photograph is published.

The original embedded JPEGs were extracted individually. Native PDF color compositing lowers saturation slightly and adds a light warm-neutral veil without changing geometry or framing; the published versions are optimized WebP. The chimney body image preserves the entire original photograph; the homepage thumbnail remains unchanged.

The existing-site photographs supplied separately do not identify photographers. This uncertainty is stated on the project page rather than assigning an unsupported credit. Consultant illustrations are credited individually to GCDI or Aedas.

## Local originals and publication boundary

Per Ming's updated instruction, the complete source documents have been restored to their original asset directory:

- `assets/projects/redtory-redevelopment/221016 红专厂空间形态研究.pdf`
- `assets/projects/redtory-redevelopment/Aedas20221014越秀红专厂改造项目-final -发送 (1).pptx`
- `assets/projects/redtory-redevelopment/天河红专厂项目可研方案_20220420.pdf`

Seven original supplied PNGs are preserved in `processing/redtory-redevelopment/source-images/`, including the original thumbnail. The feasibility document was used only for background verification; no financial or quotation tables were exported. The consultant comparison table on the page contains generalized criteria only, without fees, rankings or internal scores.

The project-local `.gitignore` keeps PDF, PPT and PPTX documents local while preserving them in assets. They remain excluded from a Git-based site deployment, consistent with the original request not to publish complete source documents. The project page contains no PDF/PPTX/source-document links. Duplicate document copies formerly under `processing/` have been removed after SHA-256 comparison with these assets originals. A manual file-copy deployment must likewise exclude source documents and `processing/`.

Current asset-generation scripts, source hashes, the current image manifest, two extracted Aedas originals and two toned working backgrounds are retained in `processing/redtory-redevelopment/`. Unreferenced old exports, candidate previews, page renders, text extracts, intermediate PDFs, caches and temporary browser-check files have been removed. The retained scripts now read the original PDFs directly from assets.

Original supplied photographs not yet assigned to a page are deliberately retained under `processing/redtory-redevelopment/source-images/`: `history-picture.png`, `history-picture2.png`, `picture.png`, and `picture2.png`. Their future use remains to be decided.
