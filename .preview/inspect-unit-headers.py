import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
for file,b,name in [('unit-types-AB.png',(950,28,1190,132),'b-header'),('unit-types-C.png',(395,24,610,167),'c-header')]:
 im=Image.open('assets/projects/courtyard-housing/'+file);s=im.width/1200;p=im.crop(tuple(round(v*s) for v in b));p.thumbnail((1600,1400));p.save('.preview/'+name+'.png')
