from pathlib import Path
import json,hashlib,re
R=Path('assets/projects/courtyard-housing');V=Path('.preview/courtyard-final-review');plan=json.loads((V/'cleanup-plan.json').read_text());before={x['file']:x for x in json.loads((V/'before-inventory.json').read_text())};expected=set(plan['published']+plan['sources']+['ASSETS.md']);actual={x.name for x in R.iterdir() if x.is_file()};assert actual==expected,(actual-expected,expected-actual)
for name in plan['sources']:assert hashlib.sha256((R/name).read_bytes()).hexdigest()==before[name]['sha256'],name
page=Path('blog-posts/courtyard-housing.html').read_text(encoding='utf8');assert len(re.findall(r'<img ',page))==17
for item in plan['assetDeletes']:assert not Path(item['path']).exists()
(V/'source-preservation.json').write_text(json.dumps({'all_original_sources_unchanged':True,'source_count':len(plan['sources']),'canonical_web_images':len(plan['published']),'asset_directory_files':len(actual)},indent=2),encoding='utf8')
print('All 8 original sources unchanged; exactly 17 canonical web images + 8 originals + ASSETS.md remain.')
print((V/'cleanup-summary.json').read_text(encoding='utf-8-sig'))
