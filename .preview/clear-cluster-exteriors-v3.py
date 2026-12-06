import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image,ImageDraw,ImageChops
ROOT=Path('assets/projects/courtyard-housing');report=[]
manifest=json.loads(Path('.preview/courtyard-image-manifest.json').read_text())
boxes={Path(r['file']).stem:r.get('crop_in_1200px_preview') for r in manifest['outputs']}
# Protected original drawing interiors and photo panels, in the source inspection coordinates.
protected={
'cluster-a-web':[(80,56,223,240),(107,261,205,300),(107,324,205,370),(107,377,205,415),(244,171,374,236),(228,263,405,329),(228,350,405,412)],
'cluster-b-web':[(39,450,220,635),(52,652,207,693),(52,708,207,748),(230,454,408,520),(230,552,408,626),(239,671,422,747)],
'cluster-c-web':[(740,57,963,248),(744,272,964,339),(744,351,964,411),(1001,111,1150,150),(1001,175,1150,213),(1001,236,1150,277),(1001,297,1150,339),(995,366,1171,414)],
'unit-types-a-web':[(37,12,610,151),(70,204,225,326),(313,205,363,347),(70,353,200,472),(70,508,214,625),(219,508,363,625),(391,194,609,334),(391,343,609,481),(391,489,609,629)],
'unit-types-b-web':[(635,12,1191,151),(670,204,793,333),(821,254,952,334),(670,353,793,428),(821,352,952,471),(670,511,797,630),(827,511,952,630),(969,194,1190,334),(969,343,1190,481),(969,489,1190,629)],
'unit-types-c1-web':[(49,13,615,173),(49,173,274,184),(80,247,360,409),(80,447,360,566),(399,247,617,376),(399,437,617,569)],
'unit-types-c2-web':[(639,13,1188,173),(639,173,837,184),(681,247,965,376),(681,447,965,566),(975,247,1190,376),(975,437,1190,569)],
}
def remove_paper(im,keep=None):
 im=im.convert('RGBA');r,g,b,a=im.split();minimum=ImageChops.darker(ImageChops.darker(r,g),b)
 white=minimum.point(lambda v:255 if v>=253 else 0)
 mask=ImageChops.lighter(white,a.point(lambda v:255 if v==0 else 0)).copy()
 w,h=im.size;pixels=mask.load()
 for x in range(w):
  for y in [0,h-1]:
   if pixels[x,y]==255:ImageDraw.floodfill(mask,(x,y),128)
 for y in range(h):
  for x in [0,w-1]:
   if pixels[x,y]==255:ImageDraw.floodfill(mask,(x,y),128)
 remove=mask.point(lambda v:255 if v==128 else 0)
 if keep is not None:remove=ImageChops.multiply(remove,ImageChops.invert(keep))
 alpha=ImageChops.subtract(a,remove)
 # Every non-white line, label and colored pixel retains its original alpha.
 detail=minimum.point(lambda v:255 if v<253 else 0)
 assert ImageChops.difference(ImageChops.multiply(a,detail),ImageChops.multiply(alpha,detail)).getbbox() is None
 if keep is not None:assert ImageChops.difference(ImageChops.multiply(a,keep),ImageChops.multiply(alpha,keep)).getbbox() is None
 im.putalpha(alpha);return im

def save(im,name,source):
 bbox=im.getchannel('A').getbbox()
 if bbox:
  x0,y0,x1,y1=bbox;pad=6;im=im.crop((max(0,x0-pad),max(0,y0-pad),min(im.width,x1+pad),min(im.height,y1+pad)))
 out=ROOT/name;im.save(out,'WEBP',lossless=True,quality=65,method=1,exact=True)
 assert Image.open(out).convert('RGBA').tobytes()==im.tobytes()
 thumb=im.copy();thumb.thumbnail((1050,1500));bg=Image.new('RGBA',thumb.size,'#FAF7F2');bg.alpha_composite(thumb);bg.convert('RGB').save('.preview/v3-'+name.replace('.webp','.jpg'),quality=92)
 report.append({'file':name,'source':source,'width':im.width,'height':im.height,'bytes':out.stat().st_size,'exterior_alpha_min':im.getchannel('A').getextrema()[0]})
 print(name,'saved',out.stat().st_size,flush=True)
for stem in ['site-analysis-web','site-strategy-web','households-a-web','households-b-web','households-c-web','ventilation-strategy-web','unit-types-a-web','unit-types-b-web','unit-types-c1-web','unit-types-c2-web','cluster-a-web','cluster-b-web','cluster-c-web']:
 if len(sys.argv)>1 and stem not in sys.argv[1:]:continue
 src=ROOT/(stem+'.webp');im=Image.open(src).convert('RGBA');keep=None
 if stem in protected:
  box=boxes[stem];sx=im.width/(box[2]-box[0]);sy=im.height/(box[3]-box[1]);keep=Image.new('L',im.size);d=ImageDraw.Draw(keep)
  for index,(x0,y0,x1,y1) in enumerate(protected[stem]):
   if stem.startswith('cluster-') and index >= (4 if stem=='cluster-a-web' else 3):continue
   r=(round((x0-box[0])*sx),round((y0-box[1])*sy),round((x1-box[0])*sx),round((y1-box[1])*sy))
   photo_count=2 if stem.startswith('unit-types-c') else 3
   is_photo=stem.startswith('unit-types-') and index>=len(protected[stem])-photo_count
   if is_photo or (stem.startswith('unit-types-') and index==0):
    d.rectangle(r,fill=255);continue
   # Protect a silhouette inferred from the original ink rather than a white rectangle.
   # White inside the drawing remains opaque; the blank exterior is excluded.
   region=im.crop(r).convert('RGB');channels=region.split();ink=ImageChops.darker(ImageChops.darker(channels[0],channels[1]),channels[2]).point(lambda v:255 if v<250 else 0)
   points=[]
   for yy in range(ink.height):
    row=ink.crop((0,yy,ink.width,yy+1));bounds=row.getbbox()
    if bounds is None:continue
    if sum(row.getdata())/255 > ink.width*.8:continue
    points.extend([(bounds[0]+r[0],yy+r[1]),(bounds[2]-1+r[0],yy+r[1])])
   points=sorted(set(points))
   def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
   if len(points)>=3:
    lower=[]
    for pt in points:
     while len(lower)>=2 and cross(lower[-2],lower[-1],pt)<=0:lower.pop()
     lower.append(pt)
    upper=[]
    for pt in reversed(points):
     while len(upper)>=2 and cross(upper[-2],upper[-1],pt)<=0:upper.pop()
     upper.append(pt)
    d.polygon(lower[:-1]+upper[:-1],fill=255)
 elif stem.startswith('households-'):
  # The existing household copies already preserve model fills; do not erase their interiors.
  # Only remove boundary-connected white outside the original section body and lettering.
  keep=Image.new('L',im.size);d=ImageDraw.Draw(keep);w,h=im.size
  if stem.endswith('a-web'):points=[(.24,.02),(.64,.02),(.64,.16),(.78,.16),(.78,.48),(.50,.48),(.38,.34),(.24,.34)]
  elif stem.endswith('b-web'):points=[(.21,.02),(.62,.02),(.62,.15),(.76,.15),(.76,.46),(.47,.46),(.47,.34),(.21,.34)]
  else:points=[(.30,.18),(.58,.18),(.58,.69),(.30,.69)]
  d.polygon([(round(x*w),round(y*h)) for x,y in points],fill=255)
 save(remove_paper(im,keep),stem.replace('-web','-clear')+'.webp',src.name)
# Two complementary, tightly framed source details. Do not publish the full source sheet.
src=ROOT/'site-analysis1.png';full=Image.open(src).convert('RGBA');s=full.width/1500
for name,box in [('site-context-detail.webp',(1255,316,1465,482)),('site-daylight-detail.webp',(1352,520,1468,648))]:
 im=full.crop(tuple(round(v*s) for v in box));keep=Image.new('L',im.size);d=ImageDraw.Draw(keep)
 if 'context' in name:
  # The map plane includes meaningful white streets.
  d.rectangle((round((1267-box[0])*s),round((324-box[1])*s),round((1453-box[0])*s),round((478-box[1])*s)),fill=255)
 else:
  # Preserve the grayscale study plane and the original hours legend.
  d.rectangle((round((1355-box[0])*s),round((524-box[1])*s),round((1456-box[0])*s),round((646-box[1])*s)),fill=255)
 save(remove_paper(im,keep),name,src.name)
record=Path('.preview/courtyard-v3-clear-assets.json');previous=json.loads(record.read_text(encoding='utf8')) if record.exists() else [];combined={r['file']:r for r in previous};combined.update({r['file']:r for r in report});record.write_text(json.dumps(list(combined.values()),indent=2),encoding='utf8')
