import sys,json
from pathlib import Path
sys.path.insert(0,'.preview/python-libs')
from PIL import Image
src=Path('assets/projects/Budd Works Adaptive Reuse/title-img.png');im=Image.open(src);im.thumbnail((1200,900),Image.Resampling.LANCZOS)
dest=Path('assets/thumbnails/budd-works-adaptive-reuse-cover.webp');im.save(dest,'WEBP',quality=92,method=6)
print('Budd home cover',src.stat().st_size,'->',dest.stat().st_size,im.size)
Path('.preview/budd-cover-compression.json').write_text(json.dumps({'source':src.as_posix(),'output':dest.as_posix(),'before':src.stat().st_size,'after':dest.stat().st_size}),encoding='utf8')
