import json,re
from pathlib import Path
manifest=json.loads(Path('.preview/courtyard-image-manifest.json').read_text())
p=Path('blog-posts/courtyard-housing.html');s=p.read_text(encoding='utf8')
for item in manifest['outputs']:
 pattern=r'(<img\b[^>]*src="[^"]*/'+re.escape(item['file'])+r'"[^>]*)(>)'
 def fix(m):
  tag=re.sub(r'\s(?:width|height)="[^"]*"','',m[1]);return tag+' width="'+str(item['width'])+'" height="'+str(item['height'])+'"'+m[2]
 s=re.sub(pattern,fix,s)
p.write_text(s,encoding='utf8')
