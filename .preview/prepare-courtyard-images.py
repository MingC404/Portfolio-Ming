import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,'.preview/python-libs')
import pymupdf
from PIL import Image,ImageDraw,ImageFont,ImageChops
import numpy as np
ROOT=Path('assets/projects/courtyard-housing')
originals=[p for p in ROOT.glob('*.png') if not p.name.endswith('-web.png')]+list(ROOT.glob('*.pdf'))
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in originals}
font='C:/Windows/Fonts/arial.ttf'
manifest=[]
def save(im,name,source,box=None):
    if name in ['site-strategy-web.png','ventilation-strategy-web.png']:
        rgb=np.asarray(im.convert('RGB'));white=np.all(rgb>=250,axis=2)
        mask=Image.fromarray(np.where(white,255,0).astype('uint8')).copy()
        ImageDraw.floodfill(mask,(0,0),128)
        rgba=np.dstack((rgb,np.where(np.asarray(mask)==128,0,255).astype('uint8')))
        im=Image.fromarray(rgba)
    if im.width>2800: im=im.resize((2800,round(im.height*2800/im.width)),Image.Resampling.LANCZOS)
    im.save(ROOT/name,optimize=True)
    preview=im.copy();preview.thumbnail((1100,1600));preview.convert('RGB').save('.preview/courtyard-final-'+name.replace('.png','.jpg'),quality=90)
    manifest.append({'file':name,'source':source,'crop_in_1200px_preview':box,'width':im.width,'height':im.height})
def crop(im,box):
    scale=im.width/1200
    return im.crop(tuple(round(v*scale) for v in box))
def label(im,box,lines,size=12,fill='#666666',background='white'):
    s=im.width/1200;coords=tuple(round(v*s) for v in box)
    draw=ImageDraw.Draw(im);draw.rectangle(coords,fill=background)
    f=ImageFont.truetype(font,round(size*s));y=coords[1]
    for line in lines:
        draw.text((coords[0]+round(s),y),line,font=f,fill=fill)
        y+=round(size*1.25*s)
# Extract the original embedded bitmap, avoiding a PDF page render/resampling.
with pymupdf.open(ROOT/'title-img.png.pdf') as doc:
    pix=pymupdf.Pixmap(doc,doc[0].get_images()[0][0]);hero=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    save(hero,'title-img-web.png','title-img.png.pdf')
with pymupdf.open(ROOT/'site-plan1.png.pdf') as doc:
    data=doc.extract_image(doc[0].get_images()[0][0]);import io
    site=Image.open(io.BytesIO(data['image'])).convert('RGB')
# Diagram crops remove the page title, student names, building statistics and model-photo overlap.
# All coordinates refer to a 1200px-wide inspection copy of the original.
planning=site.copy()
label(planning,(40,143,183,184),['Site Planning Strategy'],14,fill='#454545')
# Clear only caption strips in the source; retain all diagram strokes.
label(planning,(35,227,445,249),[],11)
label(planning,(35,325,445,354),[],11)
# Six captions retain the original two-row hierarchy and diagram positions.
for box,text in [((42,229,176,247),'Shaded arcades'),((173,229,335,247),'Staggered courtyards'),((335,229,444,247),'Building massing'),((42,328,169,349),'Open garden pool'),((173,328,335,349),'Historic water street'),((335,328,444,349),'Water network')]:
    label(planning,box,[text],11)
save(crop(planning,(35,140,445,351)),'site-strategy-web.png','site-plan1.png.pdf',[35,140,445,351])
vent=site.copy()
label(vent,(37,50,292,128),[],12)
label(vent,(42,52,148,120),['Courtyard','Ventilation'],12,fill='#454545')
label(vent,(151,52,285,78),['Stack ventilation'],12,fill='#454545')
label(vent,(151,78,287,125),['Warm air rises','through the courtyard.'],10)
save(crop(vent,(37,33,445,122)),'ventilation-strategy-web.png','site-plan1.png.pdf',[37,33,445,122])
clusters=Image.open(ROOT/'courtyard-clusters.png').convert('RGB')
# Localized plan/elevation captions. No drawing strokes or scale values are erased.
for box,text in [
 ((137,241,211,253),'Ground floor 1:300'),((137,303,211,316),'Second floor 1:300'),((137,420,211,432),'Top floor 1:300'),
 ((347,241,425,253),'Section 1:300'),((343,332,425,344),'South elevation 1:300'),((347,420,425,432),'North elevation 1:300'),
 ((135,636,212,648),'Ground floor 1:300'),((135,694,212,706),'Second floor 1:300'),((135,751,212,763),'Top floor 1:300'),
 ((345,525,425,538),'North elevation 1:300'),((345,636,425,649),'South elevation 1:300'),((345,751,425,764),'Section 1:300'),
 ((886,246,975,259),'Ground floor 1:300'),((890,420,978,433),'Third floor 1:300'),
 ((1055,152,1182,166),'C-1 South elevation 1:300'),((1055,216,1182,230),'C-1 North elevation 1:300'),
 ((1055,276,1182,290),'C-2 South elevation 1:300'),((1055,340,1182,354),'C-2 North elevation 1:300'),((1080,420,1182,433),'Section 1:300')]:
    label(clusters,box,[text],6.5)
label(clusters,(72,360,94,433),[],6.5)
for name,box in [('cluster-a-web.png',(72,44,430,435)),('cluster-b-web.png',(33,446,430,768)),('cluster-c-web.png',(725,48,1184,437)),('courtyard-view-web.png',(728,450,1170,748))]:
    save(crop(clusters,box),name,'courtyard-clusters.png',box)
# Split the two-page unit spreads into separate, readable A/B/C panels.
units=Image.open(ROOT/'unit-types-AB.png').convert('RGB')
dark='#474747'
label(units,(207,27,290,120),['Living model','','A-1: Family','','A-2: Seniors'],8.5,fill='white',background=dark)
label(units,(390,27,606,139),['A-1   200 m²','4 bedrooms / 2 living rooms / 3 baths','A-2   100 m²','2 bedrooms / 1 living room / 1 bath','A-1-2   190 + 75 m² (top floor)','4 bedrooms / 2 living rooms / 3 baths'],8.8,fill='white',background=dark)
label(units,(803,27,864,139),['Living model','','B-2: Family','','B-1: Family'],8,fill='white',background=dark)
label(units,(963,27,1188,139),['B-1   210 m²','5 bedrooms / 2 living rooms / 2 baths','B-2   190 m²','4 bedrooms / 2 living rooms / 2 baths','B-1-2   125 + 70 m² (top floor)','3 bedrooms / 2 living rooms / 1 bath'],8.8,fill='white',background=dark)
# Preserve the unresolved Chinese B-1-2 note in its original position.
raw_ab=Image.open(ROOT/'unit-types-AB.png').convert('RGB');scale=raw_ab.width/1200
note_box=tuple(round(v*scale) for v in (1094,95,1183,108))
units.paste(raw_ab.crop(note_box),note_box[:2])
# Translate the confirmed external roller-shade callouts without changing leaders.
for box in [(200,311,226,322),(200,616,226,628),(921,310,947,322),(921,460,947,472)]:
    label(units,box,['Roller shade'],3.7,fill='#744b40')
for name,box in [('unit-types-a-web.png',(32,10,611,635)),('unit-types-b-web.png',(630,10,1192,635))]:
    save(crop(units,box),name,'unit-types-AB.png',box)
units=Image.open(ROOT/'unit-types-C.png').convert('RGB')
label(units,(217,25,296,113),['Living model','','C-1: Family'],8.5,fill='white',background=dark)
label(units,(399,24,612,169),['C-1-1 / C-1-2   260 + 65 m²','5 bedrooms / 3 living rooms / 3 baths','','C-2-1 / C-2-2   260 + 105 m²','North-entry units','5 bedrooms / 3 living rooms / 3 baths'],8.8,fill='white',background=dark)
label(units,(830,42,874,112),['C-2','Family'],8.5,fill='white',background=dark)
label(units,(961,24,1186,169),['C-1-3 / C-1-4   225 + 60 m²','6 bedrooms / 3 living rooms / 3 baths','','C-2-3 / C-2-4   225 + 60 m²','North-entry units','5 bedrooms / 3 living rooms / 3 baths'],8.8,fill='white',background=dark)
for name,box in [('unit-types-c1-web.png',(45,11,619,638)),('unit-types-c2-web.png',(634,11,1191,638))]:
    save(crop(units,box),name,'unit-types-C.png',box)
for p in originals: assert hashlib.sha256(p.read_bytes()).hexdigest()==hashes[p.name],p
Path('.preview/courtyard-image-manifest.json').write_text(json.dumps({'original_sha256':hashes,'outputs':manifest},indent=2),encoding='utf8')
print(json.dumps(manifest,indent=2))
