import sys,json
sys.path.insert(0,'.preview/python-libs')
import fitz
from pathlib import Path
for source in Path('assets/projects/courtyard-housing').glob('*.pdf'):
    doc=fitz.open(source)
    print(source.name,'pages',len(doc))
    for i,p in enumerate(doc):
        print('page',i,'size',p.rect,'images',len(p.get_images()),'text',p.get_text()[:6500])
        pix=p.get_pixmap(matrix=fitz.Matrix(1400/p.rect.width,1400/p.rect.width))
        pix.save('.preview/courtyard-pdf-'+source.stem+'-'+str(i)+'.png')
        Path('.preview/'+source.stem+'-text.json').write_text(json.dumps(p.get_text('dict',flags=0),ensure_ascii=False,indent=2),encoding='utf8')

