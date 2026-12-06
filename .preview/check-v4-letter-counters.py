import sys,json
from pathlib import Path
from collections import deque
sys.path.insert(0,'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image
out=[]
for width in [1536,390]:
 for code,expected in [('a',1),('b',2)]:
  im=Image.open(f'.preview/courtyard-v4-letter-{code}-{width}.png').convert('RGB');w,h=im.size;visited=set();holes=[]
  for y in range(h):
   for x in range(w):
    if (x,y) in visited or im.getpixel((x,y))!=(250,247,242):continue
    q=deque([(x,y)]);visited.add((x,y));component=[];edge=False
    while q:
     p=q.popleft();component.append(p);edge|=p[0] in [0,w-1] or p[1] in [0,h-1]
     for xx,yy in [(p[0]-1,p[1]),(p[0]+1,p[1]),(p[0],p[1]-1),(p[0],p[1]+1)]:
      if 0<=xx<w and 0<=yy<h and (xx,yy) not in visited and im.getpixel((xx,yy))==(250,247,242):visited.add((xx,yy));q.append((xx,yy))
    if not edge and len(component)>2:holes.append(len(component))
  assert len(holes)>=expected,(width,code,holes)
  assert not any(px==(255,255,255) for px in im.getdata())
  out.append({'width':width,'letter':code,'page_background_counter_components':holes,'pure_white_pixels':0})
print(json.dumps(out,indent=2));Path('.preview/courtyard-v4-letter-counter-checks.json').write_text(json.dumps(out,indent=2),encoding='utf8')
