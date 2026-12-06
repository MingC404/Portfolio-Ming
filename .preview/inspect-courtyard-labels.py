import sys
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
im=Image.open('.preview/courtyard-extracted-site-plan1.png.jpeg')
im.crop((80,160,2600,1980)).resize((1512,1092)).save('.preview/courtyard-strategy-labels.png')
Image.open('assets/projects/courtyard-housing/unit-types-AB.png').crop((230,40,4000,1000)).resize((1508,384)).save('.preview/courtyard-ab-labels.png')
Image.open('assets/projects/courtyard-housing/unit-types-C.png').crop((300,60,4100,1150)).resize((1520,436)).save('.preview/courtyard-c-labels.png')
