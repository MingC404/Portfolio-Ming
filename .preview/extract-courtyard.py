import sys
sys.path.insert(0,'.preview/python-libs')
import pymupdf
from pathlib import Path
for name in ['title-img.png.pdf','site-plan1.png.pdf']:
    doc=pymupdf.open(Path('assets/projects/courtyard-housing')/name)
    for img in doc[0].get_images():
        data=doc.extract_image(img[0]); dest=Path('.preview')/('courtyard-extracted-'+name.replace('.pdf','')+'.'+data['ext']);dest.write_bytes(data['image']);print(dest,data['width'],data['height'])
