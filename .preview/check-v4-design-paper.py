import sys
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image,ImageChops
im=Image.open('assets/projects/courtyard-housing/design-strategy-alpha.webp').convert('RGBA');r,g,b,a=im.split();m=ImageChops.darker(ImageChops.darker(r,g),b);h=m.histogram(mask=a)
print('opaque bright minima',[(i,h[i]) for i in range(240,256)])
for x,y in [(433,433),(447,873),(474,1354),(339,1570),(500,1200),(400,1350),(300,450)]:print(x,y,im.getpixel((x,y)))
