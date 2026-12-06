import sys
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image,ImageDraw,ImageFont
for name,file,box in [('a-bottom','unit-types-AB.png',(50,495,380,640)),('b','unit-types-AB.png',(650,175,965,640)),('c1','unit-types-C.png',(65,200,385,620)),('c2','unit-types-C.png',(650,200,975,620))]:
 im=Image.open('assets/projects/courtyard-housing/'+file);s=im.width/1200;p=im.crop(tuple(round(v*s)for v in box));d=ImageDraw.Draw(p);f=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',35)
 for x in range((box[0]//20+1)*20,box[2],20):xx=round((x-box[0])*s);d.line((xx,0,xx,p.height),fill='#efb8b8',width=1);d.text((xx,0),str(x),font=f,fill='red')
 for y in range((box[1]//20+1)*20,box[3],20):yy=round((y-box[1])*s);d.line((0,yy,p.width,yy),fill='#efb8b8',width=1);d.text((0,yy),str(y),font=f,fill='red')
 p.thumbnail((1250,1500));p.save('.preview/v4-unit-'+name+'-coordinates.png')
