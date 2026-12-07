from pathlib import Path
p=Path('blog-posts/building-in-the-song-style.html');s=p.read_text(encoding='utf8')
s=s.replace('aspect-ratio: 3600 / 983;', 'aspect-ratio: 4000 / 881;')
s=s.replace(' .song-page .title-img { display: block; object-fit: contain; object-position: center; }',' .song-page .title-img { display: block; object-fit: cover; object-position: left center; }')
rule=' .song-page:has(#sidebar-toggle[aria-expanded="true"]) .title-img-container { aspect-ratio: 14500 / 4369; }'
if rule not in s:s=s.replace(' .song-page .title-img-container > a',rule+'\n .song-page .title-img-container > a')
s=s.replace('hero-focused.webp','title-img.webp').replace('width="3600" height="983"','width="4000" height="881"')
s=s.replace('Landscape handscroll focused on the main pavilion, garden buildings, causeway, hills and water; original paper and ink tones retained.','Complete landscape handscroll of the pavilion, garden buildings, causeway, hills and water; the open sidebar focuses the display on the main pavilion.')
p.write_bytes(s.encode('utf8'))
# Explicit derived-file allowlist; never delete any PNG/JPG source.
root=Path.cwd().resolve();base=(root/'assets/projects/song').resolve()
assert base.is_relative_to(root)
names=['explode-model-picture.webp','explode-model.webp','hero-focused.webp','model-picture.webp']+[f'poem-{n}.webp' for n in range(1,7)]
for name in names:
 target=(base/name).resolve();assert target.parent==base and target.suffix=='.webp'
 if target.exists():target.unlink()
thumb=root/'assets/thumbnails/song-section.webp'
if thumb.exists():thumb.unlink()

import runpy
runpy.run_path('.preview/song-final-tweaks/apply-current.py')
