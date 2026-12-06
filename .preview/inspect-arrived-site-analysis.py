import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
im=Image.open('assets/projects/courtyard-housing/site-analysis.png');print(im.size);im.thumbnail((1300,1500));im.save('.preview/courtyard-site-analysis-source.png')
