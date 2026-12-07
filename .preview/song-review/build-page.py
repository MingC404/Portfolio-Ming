from pathlib import Path
import sys,json,html
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image
root=Path.cwd();assets=root/'assets/projects/song';out=root/'.preview/song-review'
used=[]
def fig(name,alt,caption,cls='',extra=''):
 im=Image.open(assets/name);used.append(name);safe=html.escape(alt,quote=True)
 return f'''<figure class="{cls}">
 <a class="drawing-link" href="../assets/projects/song/{name}" target="_blank" rel="noopener" aria-label="Open {safe} at full resolution">
  <img src="../assets/projects/song/{name}" alt="{safe}" loading="lazy" decoding="async" width="{im.width}" height="{im.height}">
 </a>
 <figcaption>{caption}{extra}</figcaption>
</figure>'''

names=['Open Plain Hall','Quiet Sitting Pavilion','Hillside Hall','Sunset Tower & Wild Goose Hall','Laughter Pavilion & White Cloud Studio','Long Bridge']
poetry=[
'Looking north across the plain, I see wild waters and an empty bend.',
'Who sits at ease in the still mountains, with nothing to attend to?',
'Together we seek spring, with quick steps toward the hills.',
'Wild geese cross the evening light, heading home together.',
'As the wine takes hold, voices and laughter rise among the white clouds.',
'Lights flicker on the long bridge as the prefect returns.']
design=[
'The opening scene establishes the hill’s horizontal depth against an open view.',
'An early pause frames Sunset Tower and adds depth to the route.',
'A north-facing lake view links Quiet Sitting Pavilion and Sunset Tower.',
'The main building group opens southward around the tower.',
'Two facing stops frame buildings stepping down the contours and emphasize vertical distance.',
'The route crosses water again at its end and turns back toward the main view.']
scenes=[]
for n,name in enumerate(names,1):
 caption=f'<strong>{n}. {html.escape(name)}</strong> — {poetry[n-1]}'
 scenes.append(f'<li value="{n}">'+fig(f'poem-{n}.webp',f'Scene {n}: {name}, with its contour-map inset, landscape view and original Chinese poem.',caption,extra=f'<span class="design-note">{design[n-1]}</span>')+'</li>')

keys=[('1','Open Plain Hall'),('2','Quiet Sitting Pavilion'),('3','Hillside Hall'),('4a','Sunset Tower'),('4b','Wild Goose Hall'),('5a','Laughter Pavilion'),('5b','White Cloud Studio'),('G','Ceremonial Gate'),('A','Flying Step Pavilion'),('B','Gentle Breeze Studio'),('C','Fragrant Mist Pavilion')]
legend='<dl class="site-key">'+''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in keys)+'</dl>'
body=f'''
<section aria-labelledby="landscape-handscroll">
 <h2 id="landscape-handscroll">Landscape as a Handscroll</h2>
 <p>How can a building change the way we read a landscape? This project draws on landscape paintings from the Song dynasty (960–1279) to design a garden and a hilltop pavilion. We studied how buildings sit against mountains and along water in the paintings, then explored how those relationships could guide the garden layout and the views along its paths.</p>
 <h3>Reading the Site</h3>
 <div class="image-group site-photos">
 {fig('site-photo-1.webp','Site photograph showing the exposed hill and its surrounding vegetation.','The hill and its existing vegetation.')}
 {fig('site-photo-2.webp','View across the water with the original brown line marking the landscape profile.','The landscape profile seen from the causeway.')}
 {fig('site-photo-3.webp','Site photograph with shaded hill masses showing the landscape profile.','Reading the hill as a sequence of overlapping masses.','site-photo-wide')}
 </div>
 <h3>Shaping Hills and Water</h3>
 <div class="image-group">
 {fig('site-reading-1.webp','Layered-hill diagram retaining the original profiles and dashed viewing arrows.','<strong>Layered hills.</strong> Break the hill into layers to create depth.')}
 {fig('site-reading-2.webp','Diagram of horizontal distance with buildings on separate hill shoulders and directional arrows.','<strong>Horizontal distance.</strong> Outline the hill through its horizontal profile.')}
 {fig('site-reading-3.webp','Diagram of vertical distance retaining the original tower silhouette and vertical arrows.','<strong>Vertical distance.</strong> Emphasize the vertical height of the hill.')}
 {fig('site-reading-4.webp','Diagram of a route encircling the main view, retaining the original route and directional arrow.','<strong>Sequence.</strong> Circle the main view: conceal, then reveal.')}
 </div>
 {fig('site-plan.webp','Site plan with contour lines, paths, water, north arrow and numbered building keys.','The garden route links buildings, slopes and water. Numbers correspond to the named stops below; a/b distinguish paired buildings.','site-plan')}
 {legend}
</section>
<section aria-labelledby="walk-poem">
 <h2 id="walk-poem">A Walk Through the Poem</h2>
 <p>We placed the pavilion on one shoulder of the hill. Seen from the causeway, its roof shifts the apparent peak off center, giving the two slopes different profiles. From inside the pavilion, visitors can climb to different levels and walk around the upper gallery to see the landscape from changing angles.</p>
 <ol class="poem-scenes" aria-label="Six scenes in their original numbered order">{''.join(scenes)}</ol>
</section>
<section aria-labelledby="painting-studies">
 <h2 id="painting-studies">Pavilions in Landscape Paintings</h2>
 {fig('drawing-analysis.webp','Song landscape painting studies pairing building and water diagrams with their original paintings.','<strong>Buildings and Water.</strong> The studies compare how buildings face the water, how main and secondary buildings sit along the shore, and where covered walks connect them.')}
 {fig('drawing-analysis2.webp','Song landscape painting studies comparing building orientation, contours, slope and courtyard groupings.','<strong>Buildings and Terrain.</strong> The studies compare how buildings follow or cross contour lines, step up a slope, and cluster around courtyards.')}
 <h3>Precedent Study: Feiyun Tower</h3>
 <p>We studied the timber frame of Feiyun Tower (Tower of Soaring Clouds), a Ming dynasty (1368–1644) precedent, and used the <em>Yingzao Fashi</em><sup><a id="ref-yingzao" href="#note-yingzao" role="doc-noteref" aria-label="Note 1">1</a></sup> to size the timber members. We then built a 1:50 model with scaled joinery wherever possible. The model let us test which pieces had to go in first and how they supported the pieces that followed.</p>
 {fig('case-model-project.webp','Feiyun Tower precedent study showing timber framing, bracket sets and interior spaces.','Precedent Study: Feiyun Tower — bracket sets, posts and the spaces between them.','precedent-figure')}
</section>
<section aria-labelledby="pavilion-design">
 <h2 id="pavilion-design">Designing the Pavilion</h2>
 <h3>Sizing Timber Members</h3>
 {fig('explode-model.webp','Exploded pavilion timber-frame drawing with English labels for roof posts, cai grades, projecting bays, galleries and the level-one veranda.','<strong>Overall Timber Frame.</strong> Roof and continuous posts use cai grade 5; verandas, galleries and projecting bays use cai grade 6. Original structural leaders are retained.')}
 <h3>Timber Frame Assembly</h3>
 {fig('explode-model-picture.webp','Six model photographs showing the roof frame, bracket sets, structural bays and timber connections.','Timber Frame Assembly: scaled components, connections and the relationship between successive frame members.')}
 <h3>Building the 1:50 Model</h3>
 {fig('model-picture.webp','Complete 1:50 timber model with its base, projecting galleries, bracket sets and roof-frame members.','The complete 1:50 model retains the pavilion’s framing and projecting galleries.','model-figure')}
</section>
<section aria-labelledby="building-layout">
 <h2 id="building-layout">Building Layout</h2>
 {fig('master-plan.webp','Roof and building layout with paths, surrounding contours, planting and water.','Building Layout: the pavilion and adjoining buildings respond to the hill and water.')}
 {fig('1st-floor-plan.webp','First-floor drawing combining the pavilion layout and timber framing.','First-floor plan and timber framing.')}
 {fig('2nd-floor-plan.webp','Second-floor drawing showing the connecting gallery and timber framing.','Second-floor plan, connecting gallery and timber framing.')}
 {fig('3rd-floor-plan.webp','Third-floor drawing pairing the roof geometry with its timber frame.','Third-floor plan and roof framing.')}
 {fig('section-facade.webp','Complete section and elevation through the pavilion, galleries and adjoining hill landscape.','Section and elevation: the pavilion’s internal levels, projecting galleries and relationship to the terrain.')}
</section>
<aside class="project-notes" aria-labelledby="project-notes" role="doc-endnotes">
 <h2 id="project-notes">Note</h2>
 <ol><li id="note-yingzao" role="doc-endnote"><em>Yingzao Fashi</em> (Building Standards) is a Northern Song building manual compiled by Li Jie and published in 1103. It sets out standards for construction methods and materials. <a href="#ref-yingzao" aria-label="Return to note reference">↩</a></li></ol>
</aside>
<p><a href="../index.html#heritage-research-conservation">← Back to Projects</a></p>'''

hero=Image.open(assets/'title-img.webp');used.insert(0,'title-img.webp')
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
 <meta charset="utf-8">
 <meta name="viewport" content="width=device-width, initial-scale=1">
 <title>Building in the Song Style | Ming Cao</title>
 <meta name="description" content="A hilltop pavilion and garden design that draws on Song landscape paintings and traditional timber construction.">
 <meta name="theme-color" content="#A54836">
 <link rel="icon" href="../assets/m.svg" type="image/svg+xml">
 <link rel="preconnect" href="https://fonts.googleapis.com">
 <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
 <link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600;700&amp;display=swap" rel="stylesheet">
 <link rel="stylesheet" href="../css/styles.css">
 <link rel="stylesheet" href="../css/blog-post.css">
 <link rel="stylesheet" href="../css/sidebar.css">
 <style>
 .song-page .title-img-container {{ position: relative; height: auto; aspect-ratio: {hero.width} / {hero.height}; }}
 .song-page .title-img-container > a {{ display: block; width: 100%; height: 100%; }}
 .song-page .title-img {{ display: block; object-fit: contain; object-position: center; }}
 .song-page .main-blog {{ position: relative; top: auto; padding-bottom: 3rem; }}
 .song-page .blog-title {{ text-align: center; overflow-wrap: anywhere; font-weight: 400; }}
 .song-page .blog-subtitle {{ margin: 0 0 .5rem; color: var(--text-gray); font-size: 1.15rem; font-weight: 400; text-align: center; }}
 .song-page .info {{ max-width: 100%; margin: .5rem 0 1.25rem; }}
 .song-page .info-item {{ flex-wrap: wrap; text-align: center; }}
 .song-page .info-item dt {{ font-weight: 600; font-style: italic; }}
 .song-page .info-item dd {{ margin: 0; max-width: 100%; overflow-wrap: anywhere; }}
 .song-content {{ line-height: 1.8; text-align: left; }}
 .song-content p {{ margin: .75rem 0; }}
 .song-content h2 {{ color: var(--hero-reg); font-weight: 400; text-align: center; font-size: 1.35rem; margin: 1.75rem 0 .75rem; }}
 .song-content figure {{ margin: 1.5rem auto; width: 100%; min-width: 0; }}
 .song-content figure img {{ display: block; width: 100%; height: auto; margin: 0 auto; }}
 .song-content figcaption {{ color: var(--text-gray); font-size: .75rem; line-height: 1.7; margin-top: .65rem; }}
 .song-content .image-group {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1.5rem; margin: 1.5rem 0; align-items: start; }}
 .song-content .image-group figure {{ margin: 0; }}
 .song-content .site-photos .site-photo-wide {{ grid-column: 1 / -1; }}
 .song-content .site-plan {{ width: min(32rem, 100%); }}
 .song-content .precedent-figure {{ width: min(28rem, 100%); }}
 .song-content .model-figure {{ width: min(32rem, 100%); }}
 .song-content .site-key {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .4rem 1.5rem; margin: .5rem 0 1.5rem; font-size: .75rem; }}
 .song-content .site-key div {{ display: flex; gap: .5rem; }}
 .song-content .site-key dt {{ color: var(--hero-reg); min-width: 1.5rem; font-weight: 600; }}
 .song-content .site-key dd {{ margin: 0; }}
 .song-content .poem-scenes {{ list-style: none; margin: 0; padding: 0; }}
 .song-content .design-note {{ display: block; margin-top: .35rem; }}
 .song-content .drawing-link {{ display: block; }}
 .song-content .drawing-link:focus-visible {{ outline: 2px solid var(--hero-reg); outline-offset: .3rem; }}
 .song-content sup {{ font-size: .7em; line-height: 0; margin-left: .15rem; }}
 .song-content .project-notes {{ font-size: .75rem; }}
 .song-content .project-notes ol {{ padding-left: 1.5rem; }}
 @media(max-width: 530px) {{
  .song-page .blog-title {{ font-size: 1.65rem; }}
  .song-content .image-group {{ grid-template-columns: 1fr; }}
  .song-content .site-key {{ grid-template-columns: 1fr; }}
 }}
 </style>
</head>
<body class="song-page">
 <main class="main" id="main" title="Building in the Song Style">
  <section class="title-img-container" aria-label="Complete landscape handscroll">
   <a class="drawing-link" href="../assets/projects/song/title-img.webp" target="_blank" rel="noopener" aria-label="Open the complete Landscape as a Handscroll at full resolution">
    <img class="title-img" src="../assets/projects/song/title-img.webp" alt="Complete landscape handscroll with the hilltop pavilion, garden buildings, causeway, hills and water; original paper and ink tones retained." fetchpriority="high" decoding="async" width="{hero.width}" height="{hero.height}">
   </a>
  </section>
  <section class="gallery main-blog">
   <header class="title-block">
    <h1 class="blog-title">Building in the Song Style</h1>
    <p class="blog-subtitle" lang="zh">飞鸿落照</p>
    <dl class="info">
     <div class="info-item"><dt>year</dt><dd>2019</dd></div>
     <div class="info-item"><dt>type</dt><dd>Architectural History &amp; Design</dd></div>
     <div class="info-item"><dt>by</dt><dd>Ming Cao, Ziyu Liu, Yanru Gao</dd></div>
     <div class="info-item"><dt>role</dt><dd>Collaborative Design</dd></div>
    </dl>
   </header>
   <md-block class="song-content" aria-label="Project narrative">{body}</md-block>
  </section>
 </main>
 <nav class="sidebar" id="sidebar" aria-label="Main navigation">
  <button class="sidebar-toggle" id="sidebar-toggle" type="button" aria-label="Collapse sidebar" aria-expanded="true" aria-controls="sidebar-main"><span aria-hidden="true">&#9776;</span></button>
 </nav>
 <script type="module" src="../js/sidebar.js"></script>
</body>
</html>
'''
(root/'blog-posts/building-in-the-song-style.html').write_bytes(page.encode('utf8'))
files=[assets/n for n in dict.fromkeys(used)]+[root/'assets/thumbnails/song.webp']
manifest=[{'file':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'size':Image.open(p).size} for p in files]
(out/'published.json').write_text(json.dumps(manifest,indent=2),encoding='utf8');print('Published unique images:',len(manifest),'bytes:',sum(i['bytes'] for i in manifest),'hero:',hero.size)
