import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
im=Image.open('assets/projects/courtyard-housing/courtyard-clusters.png');s=im.width/1200
for name,b in [('a',(80,250,430,435)),('c',(985,90,1180,435)),('b',(125,510,430,765))]:
 p=im.crop(tuple(round(v*s) for v in b));p.thumbnail((1400,1600));p.save('.preview/raw-cluster-'+name+'.png')
