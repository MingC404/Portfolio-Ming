import sys,json,math,textwrap
from pathlib import Path
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image,ImageDraw,ImageFont,ImageChops
Image.MAX_IMAGE_PIXELS=400_000_000
R=Path('assets/projects/song');V=Path('.preview/song-review');records=[]
def font(n,bold=False):return ImageFont.truetype('C:/Windows/Fonts/arial'+('bd' if bold else '')+'.ttf',n)
def clear_paper(im,keep=None):
 im=im.convert('RGBA');r,g,b,a=im.split();white=ImageChops.darker(ImageChops.darker(r,g),b).point(lambda v:255 if v>=253 else 0)
 if keep is not None:white=ImageChops.subtract(white,keep)
 im.putalpha(ImageChops.subtract(a,white));return im
def save(im,name,source,width=None):
 if width and im.width>width:im=im.resize((width,math.floor(im.height*width/im.width+.5)),Image.Resampling.LANCZOS)
 dest=R/name;im.save(dest,lossless=True,method=3,quality=75,exact=False)
 records.append({'file':dest.as_posix(),'source':source,'size':im.size,'bytes':dest.stat().st_size,'encoding':'lossless WebP','localized':True})
 preview=im.convert('RGBA');preview.thumbnail((1200,1400));bg=Image.new('RGBA',preview.size,'#FAF7F2');bg.alpha_composite(preview);bg.convert('RGB').save(V/(dest.stem+'-localized.jpg'),quality=95)
def holes(im):
 # Protect meaningful white pools/roof interiors enclosed by the diagram outline.
 im=im.convert('RGB');r,g,b=im.split();solid=ImageChops.darker(ImageChops.darker(r,g),b).point(lambda v:255 if v<245 else 0)
 for x in range(solid.width):
  for y in [0,solid.height-1]:
   if solid.getpixel((x,y))==0:ImageDraw.floodfill(solid,(x,y),127)
 for y in range(solid.height):
  for x in [0,solid.width-1]:
   if solid.getpixel((x,y))==0:ImageDraw.floodfill(solid,(x,y),127)
 return solid.point(lambda v:255 if v==0 else 0)

# Six complete scenes, preserving Chinese poetic inscriptions. Remove only the
# separate horizontal title/analysis block; translate that block and summarize it below.
titles=['Open Plain Hall','Quiet Sitting Pavilion','Hillside Hall','Sunset Tower & Wild Goose Hall','Laughter Pavilion & White Cloud Studio','Long Bridge']
poems=Image.open(R/'poems.png').convert('RGBA')
for n,title in enumerate(titles):
 x=(n%2)*2342;y=(n//2)*803;im=poems.crop((x,y,x+2342,min(y+803,poems.height)))
 d=ImageDraw.Draw(im);d.rectangle((0,0,700,172),fill=(255,255,255,255));size=42
 while d.textbbox((0,0),f'{n+1} {title}',font=font(size,True))[2]>680:size-=1
 d.text((15,18),f'{n+1} {title}',font=font(size,True),fill='#805B3D')
 keep=Image.new('L',im.size);kd=ImageDraw.Draw(keep)
 # Preserve the paper and ink of the painted view and its original vertical poem.
 kd.rectangle((770,0,im.width,im.height),fill=255)
 mini=im.crop((0,175,700,im.height));keep.paste(holes(mini),(0,175))
 save(clear_paper(im,keep),f'poem-{n+1}.webp','poems.png',1400)

# Preserve painting paper as opaque; remove only the diagram's external paper.
for name,paintings in [('drawing-analysis',[(525,40,1056,534),(522,592,1060,1105),(1720,41,2259,535),(1720,582,2259,1100)]),('drawing-analysis2',[(540,18,1074,498),(537,588,1076,1077),(1738,18,2274,516),(1737,586,2270,1076)])]:
 im=Image.open(R/(name+'.png')).convert('RGBA');keep=Image.new('L',im.size);d=ImageDraw.Draw(keep)
 for index,box in enumerate(paintings):
  if name=='drawing-analysis' and index in [1,2]:d.ellipse(box,fill=255)
  else:d.rectangle(box,fill=255)
 # Enclosed white roof planes stay opaque; whitespace surrounding diagrams clears.
 for x,y,w,h in [(0,0,510,560),(0,565,510,im.height-565),(1145,0,555,560),(1145,565,555,im.height-565)]:
  keep.paste(ImageChops.lighter(keep.crop((x,y,x+w,y+h)),holes(im.crop((x,y,x+w,y+h)))),(x,y))
 save(clear_paper(im,keep),name+'.webp',name+'.png')

# Four simple site-reading diagrams. The original arrows and geometry start to
# the right of this blank label column and are not erased.
im=Image.open(R/'site-strategy.png').convert('RGBA');d=ImageDraw.Draw(im);d.rectangle((0,0,420,im.height),fill=(0,0,0,0))
labels=[(12,'Layered hills','Break the hill into layers to create depth.'),(492,'Horizontal distance','Outline the hill through its horizontal profile.'),(980,'Vertical distance','Emphasize the vertical height of the hill.'),(1470,'Sequence','Circle the main view: conceal, then reveal.')]
for y,title,desc in labels:
 d.multiline_text((12,y),'\n'.join(textwrap.wrap(title,18)),font=font(36,True),fill='#873B2E',spacing=6)
 d.multiline_text((12,y+110),'\n'.join(textwrap.wrap(desc,24)),font=font(27),fill='#62564F',spacing=8)
save(im,'site-strategy.webp','site-strategy.png')

# Site labels become compact numbered/lettered keys so long English names do
# not hide contour lines. The matching English legend is rendered in HTML.
im=Image.open(R/'site-plan.png').convert('RGBA');d=ImageDraw.Draw(im);boxes=json.loads((V/'map-label-boxes.json').read_text())
for box,label in zip(boxes,['G','1','2','3','4a','5b','5a','4b']):
 x0,y0,x1,y1=box['bbox'];d.rectangle((x0,y0,x1-1,y1-1),fill='#855C3A');size=28 if len(label)==1 else 20;d.text(((x0+x1)/2,(y0+y1)/2),label,font=font(size,True),fill='white',anchor='mm')
# Three additional pavilion/studio names are separate brown lettering. Delete
# colored lettering only; neutral contour lines crossing the same areas survive.
for box,label in [((1083,3194,1110,3264),'A'),((1163,3200,1194,3274),'B'),((1381,3634,1410,3700),'C')]:
 crop=im.crop(box);r,g,b,a=crop.split();colored=ImageChops.multiply(ImageChops.subtract(r,g).point(lambda v:255 if v>3 else 0),ImageChops.subtract(g,b).point(lambda v:255 if v>2 else 0));a=ImageChops.subtract(a,colored);crop.putalpha(a);im.paste(crop,box);d=ImageDraw.Draw(im);d.text((box[0],box[1]+12),label,font=font(31,True),fill='#855C3A')
save(clear_paper(im),'site-plan.webp','site-plan.png',2236)

# The only Chinese title in this roof plan is cut by the source's bottom edge.
# Replace that tiny title area without touching the drawing, then clear paper.
im=Image.open(R/'master-plan.png').convert('RGBA');d=ImageDraw.Draw(im);d.rectangle((3440,1590,3584,1633),fill=(0,0,0,0));d.text((2970,1580),'Building Layout',font=font(30),fill='#62564F')
keep=Image.new('L',im.size);kd=ImageDraw.Draw(keep);kd.rectangle((1350,650,1750,1065),fill=255);kd.rectangle((1280,1200,1690,1425),fill=255)
save(clear_paper(im,keep),'master-plan.webp','master-plan.png',3584)

# Localize free-standing technical annotations in the exploded frame. The
# annotation boxes were checked against the original; leaders and frame stay.
im=Image.open(R/'explode-model.png').convert('RGBA');im=im.resize((2400,1409),Image.Resampling.LANCZOS);d=ImageDraw.Draw(im);scale=2400/1400
def erase(box):d.rectangle(tuple(round(v*scale) for v in box),fill=(255,255,255,0))
erase((1057,230,1335,301));d.text((1818,402),'Overall Timber Frame',font=font(34,True),fill='#805B3D');d.multiline_text((1818,449),'Verandas, galleries and projecting bays\ncai grade 6',font=font(28),fill='#62564F',spacing=6)
erase((1057,328,1220,367));d.multiline_text((1818,567),'Level 3 bay and gallery\nLevel 2 bay and gallery',font=font(28),fill='#62564F',spacing=6)
erase((1227,514,1335,540));d.text((2103,889),'Level 1 veranda',font=font(28),fill='#805B3D')
erase((574,712,745,741));d.multiline_text((985,1225),'Roof and\ncontinuous posts\ncai grade 5',font=font(26),fill='#62564F',spacing=5)
im=clear_paper(im).crop((500,0,2400,1409));save(im,'explode-model.webp','explode-model.png')

(V/'localized.json').write_text(json.dumps(records,indent=2),encoding='utf8');print('Localized web bytes',sum(r['bytes'] for r in records));print(json.dumps([{ 'file':r['file'],'bytes':r['bytes']} for r in records],indent=2))
