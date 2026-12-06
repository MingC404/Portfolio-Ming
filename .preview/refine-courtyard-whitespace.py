from pathlib import Path
p=Path('.preview/prepare-courtyard-images.py');s=p.read_text(encoding='utf8')
s=s.replace("from PIL import Image,ImageDraw,ImageFont,ImageChops","from PIL import Image,ImageDraw,ImageFont,ImageChops\nimport numpy as np")
s=s.replace("def save(im,name,source,box=None):\n", "def save(im,name,source,box=None):\n    if name in ['site-strategy-web.png','ventilation-strategy-web.png']:\n        rgb=np.asarray(im.convert('RGB'));white=np.all(rgb>=250,axis=2)\n        mask=Image.fromarray(np.where(white,255,0).astype('uint8'))\n        ImageDraw.floodfill(mask,(0,0),128)\n        rgba=np.dstack((rgb,np.where(np.asarray(mask)==128,0,255).astype('uint8')))\n        im=Image.fromarray(rgba)\n")
s=s.replace("vent=site.copy()","vent=site.copy()\nlabel(vent,(37,50,292,128),[],12)")
s=s.replace("(37,33,445,125)","(37,33,445,122)").replace("[37,33,445,125]","[37,33,445,122]")
p.write_text(s,encoding='utf8')
p=Path('.preview/verify-courtyard.cjs');s=p.read_text(encoding='utf-8-sig');s=s.replace("await p.getByRole('button',{name:'Architectural Design'", "if(width<900)await p.locator('#sidebar-toggle').click();await p.getByRole('button',{name:'Architectural Design'");p.write_text(s,encoding='utf8')
