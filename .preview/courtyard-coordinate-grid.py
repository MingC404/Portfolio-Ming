import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image,ImageDraw,ImageFont
im=Image.open('assets/projects/courtyard-housing/courtyard-clusters.png');im.thumbnail((1800,1800));d=ImageDraw.Draw(im)
s=im.width/1200
for y in range(0,850,25):d.line((0,round(y*s),im.width,round(y*s)),fill='#efb8b8',width=1);d.text((0,round(y*s)),str(y),fill='red',font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15))
for x in range(0,1200,100):d.line((round(x*s),0,round(x*s),im.height),fill='#efb8b8',width=1);d.text((round(x*s),0),str(x),fill='red',font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',15))
im.save('.preview/courtyard-clusters-coordinates.jpg')
