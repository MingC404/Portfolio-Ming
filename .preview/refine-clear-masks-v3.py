from pathlib import Path
p=Path('.preview/clear-courtyard-v3.py');s=p.read_text(encoding='utf-8-sig')
s=s.replace("'unit-types-c1-web':[(49,13,615,173),(49,13,274,184)","'unit-types-c1-web':[(49,13,615,173),(49,173,274,184)")
s=s.replace("'unit-types-c2-web':[(639,13,1188,173),(639,13,837,184)","'unit-types-c2-web':[(639,13,1188,173),(639,173,837,184)")
s=s.replace("for x0,y0,x1,y1 in protected[stem]:d.rectangle((round((x0-box[0])*sx),round((y0-box[1])*sy),round((x1-box[0])*sx),round((y1-box[1])*sy)),fill=255)",'''for index,(x0,y0,x1,y1) in enumerate(protected[stem]):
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
    d.polygon(lower[:-1]+upper[:-1],fill=255)''')
s=s.replace(" src=ROOT/(stem+'.webp');im=", " if len(sys.argv)>1 and stem not in sys.argv[1:]:continue\n src=ROOT/(stem+'.webp');im=")
s=s.replace("Path('.preview/courtyard-v3-clear-assets.json').write_text(json.dumps(report,indent=2),encoding='utf8')", "record=Path('.preview/courtyard-v3-clear-assets.json');previous=json.loads(record.read_text(encoding='utf8')) if record.exists() else [];combined={r['file']:r for r in previous};combined.update({r['file']:r for r in report});record.write_text(json.dumps(list(combined.values()),indent=2),encoding='utf8')")
p=Path('.preview/clear-courtyard-v3-refined.py');p.write_text(s,encoding='utf8')
