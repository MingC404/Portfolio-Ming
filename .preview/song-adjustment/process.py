import sys,json,math
from pathlib import Path
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image,ImageDraw,ImageChops,ImageFilter
Image.MAX_IMAGE_PIXELS=400_000_000
R=Path('assets/projects/song');V=Path('.preview/song-adjustment');V.mkdir(exist_ok=True)
records=[]
def export(im,name,source,photo=False,quality=90):
 p=V/name
 if photo:im.save(p,quality=quality,method=5,alpha_quality=100,exact=True)
 else:im.save(p,lossless=True,quality=80,method=3,exact=False)
 decoded=Image.open(p).convert('RGBA');assert im.convert('RGBA').getchannel('A').tobytes()==decoded.getchannel('A').tobytes()
 records.append({'file':name,'source':source,'size':im.size,'bytes':p.stat().st_size})
 return p
def clear_outer_white(im,threshold=249,keep=None):
 im=im.convert('RGBA');r,g,b,a=im.split();low=ImageChops.darker(ImageChops.darker(r,g),b);high=ImageChops.lighter(ImageChops.lighter(r,g),b)
 chroma=ImageChops.subtract(high,low)
 white=ImageChops.multiply(low.point(lambda v:255 if v>=threshold else 0),chroma.point(lambda v:255 if v<=9 else 0))
 opaque=a.point(lambda v:255 if v>0 else 0)
 # Preserve near-white wood adjoining darker outlines, rather than erasing
 # highlights indiscriminately. Closed white fills cannot be reached by floodfill.
 foreground=ImageChops.lighter(low.point(lambda v:255 if v<235 else 0),chroma.point(lambda v:255 if v>12 else 0))
 foreground=ImageChops.multiply(foreground,opaque).filter(ImageFilter.MaxFilter(5))
 eligible=ImageChops.subtract(ImageChops.lighter(white,a.point(lambda v:255 if v==0 else 0)),foreground)
 if keep is not None:eligible=ImageChops.subtract(eligible,keep)
 for x in range(eligible.width):
  for y in [0,eligible.height-1]:
   if eligible.getpixel((x,y))==255:ImageDraw.floodfill(eligible,(x,y),127)
 for y in range(eligible.height):
  for x in [0,eligible.width-1]:
   if eligible.getpixel((x,y))==255:ImageDraw.floodfill(eligible,(x,y),127)
 removed=eligible.point(lambda v:255 if v==127 else 0)
 im.putalpha(ImageChops.subtract(a,removed));return im

# Retain the main pavilion, moon, causeway and central mountain group; only the
# distant right-hand end is cropped. The larger aspect makes the header taller.
im=Image.open(R/'title-img.jpg').crop((0,0,16000,4369));im=im.resize((3600,983),Image.Resampling.LANCZOS)
export(im,'hero-focused.webp','title-img.jpg')

# Transparent model: use original pixels and original silhouette, preserving all
# existing right-hand corner-beam pixels and adding only transparent edge margin.
source=Image.open(R/'model-picture.png').convert('RGBA');im=source.resize((2200,2532),Image.Resampling.LANCZOS)
canvas=Image.new('RGBA',(2232,2564));canvas.alpha_composite(im,(16,16));export(canvas,'model-picture-restored.webp','model-picture.png')
expected=im.getchannel('A');probe=(1854,575)
(V/'model-alpha.json').write_text(json.dumps({'source_size':source.size,'resized_size':im.size,'padding':16,'probe':probe,'note':'Source alpha retained without white-thresholding; new export uses lossless encoding.'},indent=2))

# Assembly montage and frame diagram: remove boundary-connected neutral paper;
# preserve all colored/gray outlines and enclosed white fills.
im=Image.open(R/'explode-model-picture.png').convert('RGBA');im=im.resize((1800,1916),Image.Resampling.LANCZOS)
keep=Image.new('L',im.size);kd=ImageDraw.Draw(keep);scale=1800/1100
# Explicit exterior envelopes protect bright wood at the first four cutouts.
# The last two tiles are interior photographs: their white walls/floors stay.
for polygon in [
 [(50,380),(205,283),(285,240),(285,62),(486,60),(552,34),(589,34),(589,435),(210,435)],
 [(674,238),(756,238),(756,312),(871,333),(1088,389),(1088,405),(1068,429),(658,380)],
 [(69,580),(143,569),(143,463),(225,463),(225,447),(611,447),(611,505),(639,505),(639,566),(737,580),(737,757),(88,757)],
 [(768,449),(971,449),(971,491),(1004,491),(1004,578),(1031,578),(1031,608),(982,608),(982,762),(774,762),(774,606),(744,606),(744,568),(768,568)],
 [(86,798),(579,798),(579,1136),(86,1136)],
 [(573,798),(984,798),(984,1127),(573,1127)]
]:kd.polygon([(round(x*scale),round(y*scale)) for x,y in polygon],fill=255)
assembly=clear_outer_white(im,235,keep);export(assembly,'assembly-transparent.webp','explode-model-picture.png',True,92)
diagram=clear_outer_white(Image.open(R/('explode-model.webp' if (R/'explode-model.webp').exists() else 'frame-transparent.webp')),250);export(diagram,'frame-transparent.webp','explode-model.webp')

# Trial card cover, reviewed at the actual card size before selecting it.
im=Image.open(R/'section-facade.png').convert('RGBA').crop((250,150,8200,5450));im=im.resize((900,600),Image.Resampling.LANCZOS)
export(im,'section-cover.webp','section-facade.png')
(V/'assets.json').write_text(json.dumps(records,indent=2),encoding='utf8')
for name in ['model-picture-restored.webp','assembly-transparent.webp','frame-transparent.webp']:
 im=Image.open(V/name).convert('RGBA');im.thumbnail((1100,1300));bg=Image.new('RGBA',im.size,'#FAF7F2');bg.alpha_composite(im);bg.convert('RGB').save(V/(Path(name).stem+'-review.jpg'),quality=96)
print(json.dumps(records,indent=2))
