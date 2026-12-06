from pathlib import Path
p=Path('.preview/prepare-courtyard-images.py');s=p.read_text(encoding='utf8')
s=s.replace("originals=list(ROOT.glob('*.png'))+list(ROOT.glob('*.pdf'))","originals=[p for p in ROOT.glob('*.png') if not p.name.endswith('-web.png')]+list(ROOT.glob('*.pdf'))")
s=s.replace("'North-facing units'","'North-entry units'")
s=s.replace("(803,27,864,121)","(803,27,864,139)")
s=s.replace("for name,box in [('unit-types-a-web.png'", "# Preserve the unresolved Chinese B-1-2 note in its original position.\nraw_ab=Image.open(ROOT/'unit-types-AB.png').convert('RGB');scale=raw_ab.width/1200\nnote_box=tuple(round(v*scale) for v in (1094,95,1183,108))\nunits.paste(raw_ab.crop(note_box),note_box[:2])\n# Translate the confirmed external roller-shade callouts without changing leaders.\nfor box in [(200,311,226,322),(200,616,226,628),(921,310,947,322),(921,460,947,472)]:\n    label(units,box,['Roller shade'],3.7,fill='#744b40')\nfor name,box in [('unit-types-a-web.png'")
s=s.replace("(45,11,619,615)","(45,11,619,638)").replace("(634,11,1191,615)","(634,11,1191,638)")
p.write_text(s,encoding='utf8')
