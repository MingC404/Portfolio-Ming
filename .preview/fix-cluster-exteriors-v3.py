from pathlib import Path
p=Path('.preview/clear-courtyard-v3-refined.py');s=p.read_text(encoding='utf8');needle='for index,(x0,y0,x1,y1) in enumerate(protected[stem]):\n';s=s.replace(needle,needle+"   if stem.startswith('cluster-') and index >= (4 if stem=='cluster-a-web' else 3):continue\n")
p=Path('.preview/clear-cluster-exteriors-v3.py');p.write_text(s,encoding='utf8')
