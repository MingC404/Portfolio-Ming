import sys
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image
im=Image.open('assets/projects/courtyard-housing/site-analysis1.png');s=im.width/1500
for n,b in [('context',(1255,316,1465,482)),('wind',(802,23,959,159)),('daylight',(1303,492,1468,655))]:
 p=im.crop(tuple(round(x*s) for x in b));p.save('.preview/site-'+n+'-source.png')
