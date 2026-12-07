from pathlib import Path
import re,json,html
root=Path.cwd();V=root/'.preview/song-adjustment';page=root/'blog-posts/building-in-the-song-style.html';s=page.read_text(encoding='utf8')
if 'id="precedent-studies"' in s:
 print('Latest page structure already applied.');raise SystemExit(0)
(V/'before.html').write_bytes(s.encode('utf8'))
oldkeys=re.search(r'<dl class="site-key">[\s\S]*?</dl>',s).group()
removed=re.search(r'<section aria-labelledby="walk-poem">[\s\S]*?</section>',s).group()
(V/'preserved-content.json').write_text(json.dumps({'site_key':oldkeys,'removed_walk':removed},indent=2),encoding='utf8')
s=s.replace('Building in the Song Style','From Song Paintings to Timber Frames')
s=re.sub(r'\s*<p class="blog-subtitle"[^>]*>.*?</p>','',s)
s=s.replace('aspect-ratio: 4000 / 881','aspect-ratio: 3600 / 983')
s=s.replace('../assets/projects/song/title-img.webp','../assets/projects/song/hero-focused.webp')
s=s.replace('width="4000" height="881"','width="3600" height="983"')
s=s.replace('aria-label="Complete landscape handscroll"','aria-label="Landscape handscroll"').replace('Open the complete Landscape as a Handscroll','Open Landscape as a Handscroll')
s=s.replace('Complete landscape handscroll with the hilltop pavilion, garden buildings, causeway, hills and water; original paper and ink tones retained.','Landscape handscroll focused on the main pavilion, garden buildings, causeway, hills and water; original paper and ink tones retained.')
# All eleven key texts and numbers are retained verbatim; only their wrapper changes.
mapblock=re.search(r'<figure class="site-plan">[\s\S]*?</figure>\s*<dl class="site-key">[\s\S]*?</dl>',s).group()
s=s.replace(mapblock,'<div class="site-plan-layout">'+mapblock+'</div>')
s=s.replace('Numbers correspond to the named stops below;','Numbers correspond to the named stops in the key;')
# Reuse the figure/caption pairs as four rows; CSS positions captions at left.
m=re.search(r'(<h3>Shaping Hills and Water</h3>\s*)<div class="image-group">([\s\S]*?)</div>',s)
assert m and m[2].count('<figure')==4
s=s[:m.start()]+m[1]+'<div class="site-reading-rows">'+m[2].replace('<figure class="">','<figure class="site-reading-row">')+'</div>'+s[m.end():]
# Preserve source materials; remove this entire section only from the page.
s=s.replace(removed,'')
# Place the existing painting and Feiyun Tower studies in one parent module.
m=re.search(r'<section aria-labelledby="painting-studies">([\s\S]*?)</section>',s);content=m[1]
content=content.replace('<h2 id="painting-studies">Pavilions in Landscape Paintings</h2>','<section aria-labelledby="painting-studies"><h3 id="painting-studies">Pavilions in Landscape Paintings</h3>')
content=content.replace('<h3>Precedent Study: Feiyun Tower</h3>','</section><section aria-labelledby="feiyun-tower"><h3 id="feiyun-tower">Precedent Study: Feiyun Tower</h3>')
new='<section aria-labelledby="precedent-studies"><h2 id="precedent-studies">Precedent Studies</h2>'+content+'</section></section>'
s=s[:m.start()]+new+s[m.end():]
for name,cls in [('1st-floor-plan.webp','floor-plan'),('2nd-floor-plan.webp','floor-plan'),('3rd-floor-plan.webp','floor-plan'),('section-facade.webp','section-elevation')]:
 s=re.sub(r'<figure class="">(?=\s*<a[^>]+href="../assets/projects/song/'+re.escape(name)+r'")','<figure class="'+cls+'">',s)
s=s.replace('../assets/projects/song/model-picture.webp','../assets/projects/song/model-picture-restored.webp')
s=s.replace('width="1500" height="1726"','width="2232" height="2564"')
s=s.replace('The complete 1:50 model retains the pavilion’s framing and projecting galleries.','The 1:50 physical model is approximately 1.24 m tall and is archived in the department library.')
s=s.replace('../assets/projects/song/explode-model-picture.webp','../assets/projects/song/assembly-transparent.webp')
s=s.replace('../assets/projects/song/explode-model.webp','../assets/projects/song/frame-transparent.webp')
# Scoped rules override the existing project-only layout, without touching shared CSS.
css='''
 .song-content .site-photos > figure:not(.site-photo-wide) img { aspect-ratio: 3 / 1; object-fit: cover; object-position: center; }
 .song-content .site-reading-rows { display: flex; flex-direction: column; gap: 1.25rem; margin: 1.5rem 0; }
 .song-content .site-reading-row { display: grid; grid-template-columns: minmax(0, 1fr) 17rem; gap: 1.5rem; align-items: center; min-height: 11rem; margin: 0; }
 .song-content .site-reading-row .drawing-link { grid-column: 2; grid-row: 1; }
 .song-content .site-reading-row figcaption { grid-column: 1; grid-row: 1; margin: 0; }
 .song-content .site-plan-layout { display: grid; grid-template-columns: minmax(0, 1fr) 14.5rem; gap: 1.5rem; align-items: center; margin: 1.5rem 0; }
 .song-content .site-plan-layout .site-plan { width: 100%; margin: 0; }
 .song-content .site-plan-layout .site-key { display: flex; flex-direction: column; gap: .65rem; margin: 0; font-size: .75rem; }
 .song-content .floor-plan { width: min(40rem, 100%); }
 @media (min-width: 1300px) {
  .song-content .section-elevation { --drawing-width: min(56rem, calc(100vw - var(--sidebar-width) - 6rem)); width: var(--drawing-width); margin-left: calc((100% - var(--drawing-width)) / 2); margin-right: 0; }
 }
 @media (max-width: 700px) {
  .song-content .site-plan-layout { grid-template-columns: 1fr; }
  .song-content .site-plan-layout .site-plan { width: min(32rem, 100%); margin: 0 auto; }
 }
 @media (max-width: 530px) {
  .song-content .site-photos > figure:not(.site-photo-wide) img { aspect-ratio: auto; object-fit: contain; }
  .song-content .site-reading-row { grid-template-columns: minmax(0, 1fr) 8.5rem; gap: 1rem; min-height: 8rem; }
 }
'''
s=s.replace('</style>',css+'\n </style>')
assert re.search(r'<dl class="site-key">[\s\S]*?</dl>',s).group()==oldkeys
assert 'A Walk Through the Poem' not in s and 'poem-1.webp' not in s and 'blog-subtitle"' not in s
page.write_bytes(s.encode('utf8'));print('Applied project-only title, layout, study grouping and restored-image references.')
