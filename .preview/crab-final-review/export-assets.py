import sys, json, hashlib, math
from collections import Counter
from pathlib import Path
sys.path.insert(0, 'C:/Users/Yiming/AppData/Local/uv/cache/archive-v0/70ZBrgAzSzUsKcFb7e22G')
from PIL import Image, ImageDraw, ImageFont, ImageChops
Image.MAX_IMAGE_PIXELS = 120_000_000
ROOT = Path('assets/projects/crab-field-transit-hub')
OUT = Path('.preview/crab-final-review')
records = []

def save(im, name, source, width=None, photo=False, notes=''):
    if width and im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.Resampling.LANCZOS)
    dest = ROOT / name
    if photo:
        im.convert('RGB').save(dest, quality=91, method=5)
    else:
        im.save(dest, lossless=True, method=3, exact=True)
        assert Image.open(dest).convert('RGBA').tobytes() == im.convert('RGBA').tobytes()
    records.append(dict(file=name, source=source, width=im.width, height=im.height,
                        bytes=dest.stat().st_size, notes=notes))
    prev = im.convert('RGBA')
    prev.thumbnail((1100,1100))
    bg = Image.new('RGBA',prev.size,'#FAF7F2'); bg.alpha_composite(prev)
    bg.convert('RGB').save(OUT/(Path(name).stem+'-review.jpg'), quality=94)
    return im

def clear_paper(im, protected=None):
    im = im.convert('RGBA')
    r,g,b,a = im.split()
    minimum = ImageChops.darker(ImageChops.darker(r,g),b)
    # Only neutral near-white paper is removed. Darker lines retain their exact pixels.
    paper = minimum.point(lambda v:255 if v>=253 else 0)
    if protected is not None: paper = ImageChops.subtract(paper, protected)
    im.putalpha(ImageChops.subtract(a,paper))
    return im

def localize_colored(im, part_y, labels, color):
    im=im.convert('RGBA'); scale=3570/1600
    r,g,b,a=im.split()
    high=ImageChops.lighter(ImageChops.lighter(r,g),b)
    low=ImageChops.darker(ImageChops.darker(r,g),b)
    chroma=ImageChops.subtract(high,low).point(lambda v:255 if v>5 else 0)
    for poly, text, angle, size in labels:
        points=[(round(x*scale),round(y*scale+part_y)) for x,y in poly]
        mask=Image.new('L',im.size);ImageDraw.Draw(mask).polygon(points,fill=255)
        selected=ImageChops.multiply(mask,chroma)
        bbmask=mask.getbbox()
        pixels=im.crop(bbmask).getdata()
        # Keep the original semantic route colors for each translated label.
        pixels=list(pixels)
        saturation=max(max(p[:3])-min(p[:3]) for p in pixels)
        colors=Counter(p[:3] for p in pixels if max(p[:3])-min(p[:3])>=saturation*.85)
        label_color=colors.most_common(1)[0][0] if colors else color
        # Select only the colored label, never gray CAD lines, route dots or leaders.
        im.paste((255,255,255,255),(0,0),selected)
        font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',size)
        bb=font.getbbox(text); label=Image.new('RGBA',(bb[2]-bb[0]+8,bb[3]-bb[1]+8))
        ImageDraw.Draw(label).text((4-bb[0],4-bb[1]),text,font=font,fill=label_color)
        label=label.rotate(angle,resample=Image.Resampling.BICUBIC,expand=True)
        # Original label's center, retaining the existing relationship with its route.
        cx=sum(p[0] for p in points)/len(points);cy=sum(p[1] for p in points)/len(points)
        im.alpha_composite(label,(round(min(p[0] for p in points)+3*scale),round(cy-label.height/2)))
    return im

src=Image.open(ROOT/'title-img1.png')
save(src,'hero.webp','title-img1.png',photo=True,notes='Complete panoramic model photograph; no scene or base crop.')
save(Image.open(ROOT/'site-plan.png'),'site-model.webp','site-plan.png',width=1800,photo=True,notes='Overall site-model photograph, not a technical site plan.')
save(Image.open(ROOT/'structure-model.png'),'structure-model.webp','structure-model.png',width=1800,photo=True)
for n in [2,3]:
    im=Image.open(ROOT/f'title-img{n}.png')
    # Remove only the plain outer scan frame; model and base remain untouched.
    if n==3: im=im.crop((18,18,im.width-18,im.height-18))
    save(im,f'market-space-{n-1}.webp',f'title-img{n}.png',width=1500,photo=True)
im=Image.open(ROOT/'detail-model.png')
for name,box in [('column',(18,20,1610,1120)),('front',(1680,1215,3272,2312))]:
    save(im.crop(box),f'detail-{name}.webp','detail-model.png',width=1200,photo=True,notes='Photo cropped from original four-view sheet; complete model and base retained.')
im=Image.open(ROOT/'design-strategy.png')
for n,box in [(1,(80,4240,3180,6150)),(2,(80,6350,3180,8290))]:
    save(clear_paper(im.crop(box)),f'site-strategy-{n}.webp','design-strategy.png',width=1500,notes='Complete diagram; existing English labels/icons and arrows preserved.')

labels=[
 [([(1180,294),(1262,269),(1269,294),(1186,322)],'Light rail',15,58),
  ([(591,842),(708,947),(695,964),(583,860)],'Coach departures',-43,47),
  ([(472,1103),(511,1090),(514,1117),(476,1134)],'Maintenance',16,40),
  ([(556,1205),(599,1191),(601,1227),(558,1243)],'Layover',12,42),
  ([(613,1135),(737,1242),(726,1259),(607,1152)],'Coach drop-off',-43,45),
  ([(880,1185),(998,1167),(1005,1199),(884,1213)],'Market deliveries',10,47),
  ([(845,1000),(982,1108),(969,1128),(837,1020)],'Car pick-up',-42,44),
  ([(950,997),(1041,1073),(1025,1093),(943,1018)],'Car parking',-42,44),
  ([(915,926),(1027,1013),(1016,1032),(906,947)],'Bus drop-off',-40,44),
  ([(1126,973),(1219,1044),(1205,1060),(1119,995)],'Bus parking',-35,44)],
 [([(472,475),(580,440),(584,468),(471,503)],'Rail platform',16,51),
  ([(473,669),(582,638),(587,666),(473,696)],'Rail concourse',16,49),
  ([(586,741),(690,710),(696,735),(589,764)],'Coach tickets',16,45),
  ([(594,798),(697,771),(701,799),(594,826)],'Coach waiting',16,45),
  ([(1214,744),(1318,718),(1321,749),(1213,773)],'Cycleway',12,52),
  ([(918,831),(1023,920),(1010,938),(908,849)],'City buses',-43,46),
  ([(821,930),(909,1003),(895,1022),(813,950)],'Car pick-up',-42,43),
  ([(626,1061),(741,1158),(726,1176),(617,1082)],'Coach drop-off',-43,45)],
 [([(1225,662),(1328,638),(1333,668),(1227,693)],'Landscape walk',12,51),
  ([(916,786),(1042,749),(1047,779),(917,817)],'Crab specialties',16,49),
  ([(616,828),(660,812),(664,842),(618,858)],'Dining',15,52),
  ([(913,912),(966,899),(971,930),(914,944)],'Market',12,53),
  ([(1208,939),(1312,910),(1317,940),(1209,967)],'Crab Field Park',15,48),
  ([(927,1080),(1032,1060),(1037,1090),(927,1112)],'Riverside walk',10,51)]
]
im=Image.open(ROOT/'circulation-analysis.png')
for n,(y,box,color) in enumerate([(0,(140,280,3460,3060),'#A32630'),(3000,(140,3110,3460,5920),'#274A91'),(6000,(140,5940,3460,8730),'#53A5CF')]):
    localized=localize_colored(im,y,labels[n],color)
    save(clear_paper(localized.crop(box)),['vehicle-routes.webp','transfer-routes.webp','pedestrian-routes.webp'][n],
         'circulation-analysis.png',width=2000,notes='Complete exploded diagram, localized colored labels; near-white paper removed, including enclosed negative space.')

# The ground-floor plan contains the station, market and road layout together.
im=Image.open(ROOT/'plan.png').convert('RGBA')
# Localized enlargement of the market, with leaders and fine linework left intact.
market=im.crop((1100,2400,3100,3500)).convert('RGBA')
draw=ImageDraw.Draw(market)
market_labels=[((290,140,353,174),'Electrical'),((981,126,1115,160),'Coach drop-off'),
((551,330,590,365),'Office'),((796,330,837,365),'Office'),((985,330,1056,365),'Management'),
((1480,330,1561,365),'Parcel pick-up'),((1718,330,1766,365),'Tickets'),
((287,438,353,471),'Waste'),((266,674,353,707),'Dry storage'),((280,864,367,898),'Market office'),
((675,863,746,898),'Fruit'),((910,863,981,898),'Vegetables'),((1145,863,1216,898),'Prepared food'),
((1381,863,1454,898),'Snacks'),((1625,863,1705,902),'Seating')]
for box,text in market_labels:
    draw.rectangle(box,fill=(255,255,255,255))
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',32)
    draw.text(((box[0]+box[2])/2,(box[1]+box[3])/2),text,font=font,fill='#4B4540',anchor='mm')
# The detail contains indoor public floor space; white room/floor fills are meaningful.
# Its open exterior paper is removed without changing the stall interiors or CAD lines.
keep=Image.new('L',market.size);d=ImageDraw.Draw(keep)
# Preserve enclosed support-room floors; the open stall area remains transparent.
d.rectangle((180,80,420,990),fill=255)
d.rectangle((420,245,1830,435),fill=255)
save(clear_paper(market,keep),'market-plan-detail.webp','plan.png',notes='Enlarged market-plan detail with English labels; original leader lines and stall outlines retained.')

ground=im.crop((0,0,5530,7464));ground.alpha_composite(market,(1100,2400))
draw=ImageDraw.Draw(ground)
# Coordinates were checked against the uncropped drawing; patches cover lettering only,
# ending above each original underlined leader. Long technical labels use concise terms.
ground_labels=[
 ((499,200,534,208),'Coach layover'),
 ((831,239,845,248),'Storage'),((868,231,889,240),'Fire pump'),
 ((943,220,969,229),'Retail power'),((878,258.7,915,270.4),'Brake control'),
 ((837,275,852,284),'LV'),((842,290,858,299),'HV'),
 ((888,306,934,315),'HV/DC switchgear'),((951,264,968,273),'HV'),((956,284,973,293),'LV'),
 ((868,366,886,375),'Rectifier'),((917,367,938,375),'Control'),
 ((925,409,964,417),'0.4 kV switchgear'),((935,473,961,482),'Tools'),((964,465.5,994,477),'Lighting power'),
 ((1010,228,1021,236),'Retail'),((1019.7,276.8,1032.5,285.5),'Retail'),
 ((1037,335,1048,343),'Retail'),((1051,386,1064,394),'Retail'),
 ((1067,438,1079,446),'Retail'),((1082,487,1097,496),'Retail'),
 ((1023,248,1046,258),'Open arcade'),
 ((831,456,850,466),'Maintenance'),((771,513,798,523),'Maintenance store'),
 ((1050,644,1077,652),'Foyer / waiting'),((262,949,290,957),'Market entry'),
 ((345,1005,373,1014),'Market office'),((347,1061,369,1071),'Chilled store'),
 ((347,1115,371,1125),'Frozen store'),((347,1174,373,1183),'Electrical'),
 ((494,1062,521,1071),'Seafood'),((613,1062,639,1071),'Seafood'),((730,1062,757,1071),'Seafood'),
 ((414,1115,435,1123),'Produce'),((533,1115,553,1123),'Produce'),((651,1115,671,1123),'Produce'),
 ((496,1154,522,1163),'Seafood'),((614,1154,640,1163),'Seafood'),
 ((830,1152,896,1162),'Car / taxi pick-up'),((840,1265,900,1275),'Car / taxi parking'),
 ((839,1381,892,1390),'Local bus drop-off'),((839,1529,892,1539),'Local bus parking'),
 ((1113,1007,1143,1017),'Crab specialties'),
 ((1176,1208,1211,1218),'Prepared food / crab dining'),
 ((1234,1410,1264,1421),'Crab specialties'),
]
scale=5530/1400
for box,text in ground_labels:
    b=tuple(round(v*scale) for v in box)
    draw.rectangle(b,fill=(255,255,255,255))
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',25)
    while draw.textbbox((0,0),text,font=font)[2]>max(b[2]-b[0],110) and font.size>12:
        font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',font.size-1)
    draw.text(((b[0]+b[2])/2,(b[1]+b[3])/2),text,font=font,fill='#4B4540',anchor='mm')
# The original stair annotation intersects its actual stair treads. Preserve that
# inseparable source region, placing the English translation in clear floor space.
draw.text((3395,1318),'Stairs',font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',25),fill='#4B4540',anchor='mm')
keep=Image.new('L',ground.size);d=ImageDraw.Draw(keep)
def protect(points):d.polygon([(round(x*scale),round(y*scale)) for x,y in points],fill=255)
protect([(328,635),(742,635),(742,715),(385,715),(385,850),(328,850)])
protect([(328,985),(352,985),(352,1190),(328,1190)])
protect([(801,222),(996,214),(1082,516),(953,552)])
protect([(1118,1040),(1158,1030),(1175,1085),(1135,1098)])
protect([(1182,1282),(1227,1270),(1243,1335),(1200,1345)])
save(clear_paper(ground,keep),'ground-floor.webp','plan.png',width=2400,notes='Ground-floor composition with English room, market and transport labels. White interior floors retained; paper outside the station/market made transparent. Original colored direction arrows preserved.')

thumb=Image.open(ROOT/'structure-model.png').convert('RGB')
thumb.thumbnail((1100,1100));thumb.save('assets/thumbnails/crab-field-transit-hub.webp',quality=91,method=5)
records.append(dict(file='../../thumbnails/crab-field-transit-hub.webp',source='structure-model.png',width=thumb.width,height=thumb.height,bytes=Path('assets/thumbnails/crab-field-transit-hub.webp').stat().st_size,notes='Thumbnail pixels match the retained structure-model.png source.'))
(OUT/'exports.json').write_text(json.dumps(records,indent=2),encoding='utf8')
print(json.dumps(records,indent=2))
