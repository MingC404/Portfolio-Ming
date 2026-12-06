import sys
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image,ImageDraw,ImageFont
im=Image.open('assets/projects/courtyard-housing/unit-types-C.png');print(im.size);s=im.width/1200;b=(595,0,1197,200);p=im.crop(tuple(round(v*s)for v in b));d=ImageDraw.Draw(p);f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',38)
for x in range(600,1200,20):xx=round((x-b[0])*s);d.line((xx,0,xx,p.height),fill='#ecaaaa',width=2);d.text((xx,0),str(x),font=f,fill='red')
for y in range(20,201,20):yy=round(y*s);d.line((0,yy,p.width,yy),fill='#ecaaaa',width=2);d.text((0,yy),str(y),font=f,fill='red')
p.thumbnail((1600,1200));p.save('.preview/c2-original-header-grid.png')
