from pathlib import Path
import re
p=Path('.preview/clear-cluster-exteriors-v3.py');s=p.read_text(encoding='utf8')
new={
'cluster-a-web':[(84,57,141,239),(143,57,204,119),(143,177,204,239),(107,261,205,300),(107,324,205,370),(107,377,205,415)],
'cluster-b-web':[(51,452,210,514),(51,576,210,634),(52,652,207,693),(52,708,207,748)],
'cluster-c-web':[(750,103,845,163),(875,62,962,147),(750,177,845,242),(875,169,962,240),(744,289,856,339),(869,272,964,320),(744,367,856,411),(869,351,964,400)]}
for key,rects in new.items():s=re.sub(r"^'"+key+r"':\[.*\],$", "'"+key+"':"+str(rects)+',',s,flags=re.M)
s=s.replace("   if stem.startswith('cluster-') and index >= (4 if stem=='cluster-a-web' else 3):continue\n",'')
p=Path('.preview/clear-cluster-floorprints-v3.py');p.write_text(s,encoding='utf8')
