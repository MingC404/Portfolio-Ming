from pathlib import Path
import sys,re,json
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image
p=Path('blog-posts/courtyard-housing.html');s=p.read_text(encoding='utf8');sizes={c:Image.open('assets/projects/courtyard-housing/households-'+c+'-diagram-alpha.webp').size for c in 'abc'};reference=max(h for w,h in sizes.values());records={}
for c,(w,h) in sizes.items():
 rem=8*w/reference;records[c]={'source_dimensions':[w,h],'source_pixels_per_css_pixel':reference/128,'display_width_rem':rem}
 pattern=r'(<img[^>]*src="[^"]*/households-'+c+r'-diagram-alpha.webp"[^>]*>)'
 s=re.sub(pattern,'<div class="household-drawing" style="--household-display-width: '+f'{rem:.10f}'+'rem;">'+r'\1'+'</div>',s)
css='''      .courtyard-content .household-drawing { height: 8rem; display: flex; align-items: center; justify-content: center; }
      .courtyard-content .household-grid .household-drawing img { width: var(--household-display-width); max-width: 100%; height: auto; object-fit: contain; }
'''
s=s.replace('      .courtyard-content .household-type-label {',css+'      .courtyard-content .household-type-label {')
s=s.replace('minmax(min(100%, 11rem), 1fr)','minmax(min(100%, 12rem), 1fr)')
p.write_text(s,encoding='utf8',newline='\n');Path('.preview/courtyard-v4-household-calibration.json').write_text(json.dumps(records,indent=2),encoding='utf8')
print('Household graphics retain a common source-pixel display scale; HTML letter size remains identical.')
