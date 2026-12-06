import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image,ImageDraw
from pathlib import Path
polys={'a':[(149,10),(379,10),(379,48),(459,48),(459,134),(300,134),(230,95),(149,95)],'b':[(132,10),(366,10),(366,48),(448,48),(448,144),(287,144),(287,105),(132,105)],'c':[(189,91),(331,91),(331,308),(188,308)]}
for name in 'abc':
 p=Path('assets/projects/courtyard-housing/households-'+name+'-web.webp');im=Image.open(p).convert('RGB');w,h=im.size;d=ImageDraw.Draw(im)
 # Remove only the long page-layout divider, outside the section and Area lettering.
 rows=[]
 for y in range(h):
  ink=[x for x in range(w) if 140<im.getpixel((x,y))[0]<245 and max(im.getpixel((x,y)))-min(im.getpixel((x,y)))<3]
  if len(ink)>.25*w and ink[0]<.02*w and ink[-1]>.98*w:rows.append(y)
 for y in rows:d.rectangle((0,max(0,y-1),w-1,min(h-1,y+1)),fill='white')
 mask=Image.new('L',im.size);mask.putdata([255 if min(rgb)>=250 else 0 for rgb in im.getdata()]);ImageDraw.floodfill(mask,(0,0),128)
 alpha=mask.point(lambda v:0 if v==128 else 255)
 # Preserve original white material fills inside the section's enclosing building profile.
 sx=w/600;sy=h/({'a':290,'b':324,'c':460}[name]);ImageDraw.Draw(alpha).polygon([(round(x*sx),round(y*sy)) for x,y in polys[name]],fill=255)
 im.putalpha(alpha);im.save(p,'WEBP',lossless=True,method=3,exact=True)
 print(name,'layout divider rows cleared',len(rows),'alpha range',alpha.getextrema())
