import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
im=Image.open('assets/projects/courtyard-housing/unit-types-AB.png');s=im.width/1200
for name,b in [('a-callout',(175,300,220,328)),('b-callout',(895,451,945,485))]:
 p=im.crop(tuple(round(v*s) for v in b));p.resize((p.width*3,p.height*3)).save('.preview/'+name+'.png')
