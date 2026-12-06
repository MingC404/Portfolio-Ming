import sys
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image,ImageDraw,ImageFont
im=Image.open('assets/projects/courtyard-housing/unit-types-AB.png');s=im.width/1200;b=(45,175,380,485);p=im.crop(tuple(round(v*s)for v in b));d=ImageDraw.Draw(p);f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',30)
for x in range(50,381,10):xx=round((x-b[0])*s);d.line((xx,0,xx,p.height),fill='#efb8b8',width=1);d.text((xx,0),str(x),font=f,fill='red')
for y in range(180,486,10):yy=round((y-b[1])*s);d.line((0,yy,p.width,yy),fill='#efb8b8',width=1);d.text((0,yy),str(y),font=f,fill='red')
p.thumbnail((1450,1500));p.save('.preview/v4-unit-a-coordinates.png')
