from pathlib import Path
p=Path('.preview/prepare-courtyard-images.py');s=p.read_text(encoding='utf8').replace("mask=Image.fromarray(np.where(white,255,0).astype('uint8'))","mask=Image.fromarray(np.where(white,255,0).astype('uint8')).copy()")
p.write_text(s,encoding='utf8')
