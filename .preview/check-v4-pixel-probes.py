import sys,json
from pathlib import Path
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image
manifest=json.loads(Path('.preview/courtyard-image-manifest.json').read_text());boxes={Path(x['file']).stem:x['crop_in_1200px_preview'] for x in manifest['outputs']};records=[]
for code,points in {'a':[(220,230),(175,380),(335,335)],'b':[(783,230),(720,412),(940,290)],'c1':[(341,320),(125,420)],'c2':[(950,403),(836,585)]}.items():
 stem='unit-types-'+code+'-web';source=Image.open('assets/projects/courtyard-housing/'+stem+'.png').convert('RGB');old=Image.open('assets/projects/courtyard-housing/unit-types-'+code+'-clear.webp').convert('RGBA');new=Image.open('assets/projects/courtyard-housing/unit-types-'+code+'-alpha.webp').convert('RGBA');rgb=old.convert('RGB');sample=(int(old.width*.8),int(old.height*.5));matches=[]
 for dy in range(source.height-old.height+1):
  for dx in range(source.width-old.width+1):
   if source.getpixel((sample[0]+dx,sample[1]+dy))==rgb.getpixel(sample):
    if source.crop((dx,dy,dx+old.width,dy+old.height)).tobytes()==rgb.tobytes():matches.append((dx,dy))
 assert len(matches)==1;dx,dy=matches[0];b=boxes[stem];sx=source.width/(b[2]-b[0]);sy=source.height/(b[3]-b[1]);probes=[]
 for x,y in points:
  px,py=round((x-b[0])*sx-dx),round((y-b[1])*sy-dy);before=old.getpixel((px,py));after=new.getpixel((px,py));assert min(before[:3])>=253,(code,x,y,before);assert after[3]==0,(code,x,y,after);probes.append({'pixel':[px,py],'rgba':after})
 records.append({'file':'unit-types-'+code+'-alpha.webp','original_crop_offset':[dx,dy],'probes':probes})
Path('.preview/courtyard-v4-pixel-probes.json').write_text(json.dumps(records,indent=2),encoding='utf8')
print('Ten drawing-exterior screenshot-target probes transparent; source coordinates mapped to the actual published images.')
