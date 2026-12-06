import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
for n in ['site-strategy-web.png','ventilation-strategy-web.png']:
 im=Image.open('assets/projects/courtyard-housing/'+n)
 print(n,im.mode,im.getpixel((0,0)),im.getpixel((im.width-1,0)),im.getpixel((10,im.height-1)),im.getextrema()[-1])
