import sys,json,re
from pathlib import Path
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
page=Path('blog-posts/courtyard-housing.html');text=page.read_text(encoding='utf8')
for match in list(re.finditer(r'<img[^>]+src="([^"]+)"',text)):
    relative=match.group(1);im=Image.open(page.parent/relative)
    needle='src="'+relative+'"';text=text.replace(needle,needle+' width="'+str(im.width)+'" height="'+str(im.height)+'"')
page.write_text(text,encoding='utf8')
print('Added intrinsic image dimensions to',len(list(re.finditer('<img ',text))),'images')
