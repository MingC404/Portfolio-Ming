import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image,ImageDraw
import numpy as np
im=Image.new('L',(10,10),255);ImageDraw.floodfill(im,(0,0),128);print(im.getextrema())
im=Image.open('assets/projects/courtyard-housing/site-strategy-web.png');a=np.asarray(im.convert('RGB'));mask=Image.fromarray(np.where(np.all(a>=250,axis=2),255,0).astype('uint8'));print(mask.getpixel((0,0)));ImageDraw.floodfill(mask,(0,0),128);print(mask.getpixel((0,0)),np.unique(np.asarray(mask),return_counts=True))
