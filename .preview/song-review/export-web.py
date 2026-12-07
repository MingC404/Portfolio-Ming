"""Rebuild the web exports from preserved sources. Run from the repo root."""
from pathlib import Path
import sys,json,math,runpy
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image
Image.MAX_IMAGE_PIXELS=400_000_000
R=Path('assets/projects/song');V=Path('.preview/song-review')
specs=[('title-img.jpg',4000,None),('case-model-project.png',1300,88),('model-picture.png',1500,90),('explode-model-picture.png',1800,91),('1st-floor-plan.png',2000,None),('2nd-floor-plan.png',2400,None),('3rd-floor-plan.png',2000,None),('section-facade.png',3000,None)]
for name,width,quality in specs:
 p=R/name;im=Image.open(p)
 if im.width>width:im=im.resize((width,math.floor(im.height*width/im.width+.5)),Image.Resampling.LANCZOS)
 if quality:im.save(p.with_suffix('.webp'),quality=quality,method=5,alpha_quality=100,exact=True)
 else:im.save(p.with_suffix('.webp'),lossless=True,quality=75,method=3,exact=False)
im=Image.open('assets/thumbnails/song.png');im.thumbnail((800,800),Image.Resampling.LANCZOS);im.save('assets/thumbnails/song.webp',quality=88,method=5)
runpy.run_path(str(V/'localize.py'))
for item in json.loads((V/'site-groups.json').read_text(encoding='utf8')):
 im=Image.open(R/item['source']).crop(tuple(item['crop']));size=tuple(item['size'])
 if im.size!=size:im=im.resize(size,Image.Resampling.LANCZOS)
 if item['source']=='site-picture.png':im.save(item['file'],quality=87,method=5,alpha_quality=100,exact=True)
 else:im.save(item['file'],lossless=True,quality=75,method=3,exact=False)
runpy.run_path(str(V/'build-page.py'))
# The full site-strategy derivative is an intermediate; published diagrams are
# separate readable tiles. Source PNGs are never removed by this script.
intermediate=R/'site-strategy.webp'
if intermediate.exists():intermediate.unlink()

# Apply the current project-only composition and transparent model exports.
import shutil
runpy.run_path('.preview/song-adjustment/process.py')
for name in ['hero-focused.webp','model-picture-restored.webp','assembly-transparent.webp','frame-transparent.webp']:
 shutil.copyfile(Path('.preview/song-adjustment')/name,R/name)
shutil.copyfile('.preview/song-adjustment/section-cover.webp','assets/thumbnails/song-section.webp')
runpy.run_path('.preview/song-adjustment/adjust-page.py')

runpy.run_path('.preview/song-cleanup/apply-current.py')
