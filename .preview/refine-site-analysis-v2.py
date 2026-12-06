import sys,json,re,hashlib
from pathlib import Path
sys.path.insert(0,'.preview/python-libs')
from PIL import Image,ImageDraw,ImageFont
root=Path('assets/projects/courtyard-housing');src=root/'site-analysis.png';sha=hashlib.sha256(src.read_bytes()).hexdigest()
im=Image.open(src).convert('RGB');d=ImageDraw.Draw(im);font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',29)
for box,lines in [((110,5,305,185),['Water &','Landscape']),((110,390,295,580),['Green Space','System']),((110,805,275,990),['Road','System']),((110,1215,305,1415),['Housing Type','Distribution'])]:
 d.rectangle(box,fill='white');y=box[1]+12
 for line in lines:d.text((box[0]+8,y),line,font=font,fill='#795d53');y+=38
# Remove only connected pure-white paper. Preserve every nonwhite fine line.
mask=Image.new('L',im.size);mask.putdata([255 if rgb==(255,255,255) else 0 for rgb in im.getdata()]);ImageDraw.floodfill(mask,(0,0),128);im.putalpha(mask.point(lambda x:0 if x==128 else 255))
dest=root/'site-analysis-web.webp';im.save(dest,'WEBP',lossless=True,method=3,exact=True)
assert Image.open(dest).convert('RGBA').tobytes()==im.tobytes()
assert hashlib.sha256(src.read_bytes()).hexdigest()==sha
p=Path('blog-posts/courtyard-housing.html');s=p.read_text(encoding='utf8');needle='            <!-- Pending: insert assets/projects/courtyard-housing/site-analysis.png here once supplied. -->'
# Figure is already inserted on a repeated image-only pass.
s=s.replace(needle,'''            <figure id="site-analysis-figure">
              <img src="../assets/projects/courtyard-housing/site-analysis-web.webp" width="1070" height="2268" alt="Layered site analysis showing water and landscape, green space, road connections and the distribution of housing Areas A, B and C." loading="lazy" decoding="async">
              <figcaption>Water and landscape, green space, roads and housing type distribution. The original Area A, B and C relationships are retained.</figcaption>
            </figure>''')
p.write_text(s,encoding='utf8')
r={'source':src.as_posix(),'output':dest.as_posix(),'before':src.stat().st_size,'after':dest.stat().st_size,'original_sha256':sha};Path('.preview/site-analysis-compression.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(r)
preview=im.copy();preview.thumbnail((650,1500));bg=Image.new('RGBA',preview.size,'#FAF7F2');bg.alpha_composite(preview);bg.convert('RGB').save('.preview/courtyard-site-analysis-final.jpg',quality=92)
p=root/'ASSETS.md';s=p.read_text(encoding='utf8');start=s.index('## Pending site analysis');end=s.index('## Metrics transcription',start)
s=s[:start]+'''## Site analysis

Original source: `assets/projects/courtyard-housing/site-analysis.png`, now supplied. The page uses `site-analysis-web.webp` after the site introduction and before the strategy diagram. Four confirmed headings are localized as Water & Landscape, Green Space System, Road System and Housing Type Distribution. Original Area A/B/C positions and gray linework are retained. Only connected pure-white paper is made transparent; source file unchanged.

'''+s[end:]
s+=f"\nNew site analysis: {r['before']:,} → {r['after']:,} bytes (lossless WebP after localization).\n"
s+='\nThe three household diagrams also remove the source page divider and exterior white paper, while retaining white fills inside the building profiles.\n'
p.write_text(s,encoding='utf8')

