"""Refresh public inputs for the Philadelphia reanalysis. Run from the repo root."""
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

cache = Path('.preview/phl')
cache.mkdir(parents=True, exist_ok=True)
city = 'https://services.arcgis.com/fLeGjb7u4uXqeF9q/arcgis/rest/services/'
def get(url, **params):
    with requests.Session() as session:
        session.mount('https://', HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1, status_forcelist=[429,502,503,504])))
        r = session.get(url, params=params, timeout=60)
        r.raise_for_status()
        return r

def download(args):
    name, layer, fields, where = args
    out = cache / (name + '.json')
    if out.exists():
        return
    url = city + layer + '/FeatureServer/0/query'
    features = []
    while True:
        result = get(url, where=where, outFields=fields, outSR=4326, f='geojson',
                     orderByFields='OBJECTID', resultOffset=len(features), resultRecordCount=2000).json()
        if 'features' not in result:
            raise ValueError(result)
        features.extend(result['features'])
        if not result.get('properties', {}).get('exceededTransferLimit') and len(result['features'])<2000:
            break
    count = get(url, where=where, returnCountOnly='true', f='json').json()['count']
    assert count == len(features), (name, count, len(features))
    print(name, count, flush=True)
    out.write_text(json.dumps(features))

tasks = [
    ('tracts','Census_Tracts_2020','GEOID','1=1'),
    ('stations','Fire_Dept_Facilities','objectid','1=1'),
    ('calls','stat360_neris_fire_incidents','objectid,alarm_date_time,incident_type_cat_1,incident_type_cat_2',
     "alarm_date_time >= TIMESTAMP '2026-03-01 00:00:00' AND alarm_date_time < TIMESTAMP '2026-12-01 00:00:00' AND (incident_type_cat_1='Fire' OR incident_type_cat_2='False Alarm')"),
    ('cert','BUILDING_CERTS','objectid,bin,inspectiondate,inspectionresult,expirationdate',
     "buildingcerttype='Fire Alarm Certification' AND inspectiondate >= DATE '2025-03-01' AND inspectiondate < DATE '2026-03-01'")
]
with ThreadPoolExecutor(4) as pool:
    list(pool.map(download, tasks))

def footprints(batch):
    ids = ','.join("'"+b+"'" for b in batch)
    result = get(city+'LI_BUILDING_FOOTPRINTS/FeatureServer/0/query', where=f"bin IN ({ids})",
                 outFields='bin', returnCentroid='true', returnGeometry='false', outSR=4326, f='json').json()
    assert not result.get('exceededTransferLimit')
    return result['features']

acs = {'Median_Household_Income':'B19049_001E','Educational_Attainment':'B15002_calc_pctGEBAE',
       'Employment_Status':'B23025_calc_pctUnempE','Race_and_Hispanic_Origin':'B03002_calc_pctBlackE'}
def census(n):
    url = f'https://services.arcgis.com/P3ePLMYs2RVChkJx/arcgis/rest/services/ACS_{n}_View_Boundaries/FeatureServer/2/query'
    r = get(url, where="GEOID LIKE '42101%'", outFields='GEOID,'+acs[n], returnGeometry='false', f='json').json()
    assert not r.get('exceededTransferLimit')
    return {x['attributes']['GEOID']: x['attributes'][acs[n]] for x in r['features']}

with ThreadPoolExecutor(6) as pool:
    if not (cache/'acs.json').exists():
        (cache/'acs.json').write_text(json.dumps(dict(zip(acs, pool.map(census,acs)))))
    if not (cache/'points.json').exists():
        bins = sorted(set(x['properties']['bin'] for x in json.loads((cache/'cert.json').read_text()) if x['properties']['bin']))
        points = [x for page in pool.map(footprints,[bins[i:i+100] for i in range(0,len(bins),100)]) for x in page]
        print('buildings',len(points))
        (cache/'points.json').write_text(json.dumps(points))

if not (cache/'weather.csv').exists():
    url = 'https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=PHL&data=tmpf&data=sknt&data=p01i&year1=2026&month1=3&day1=1&year2=2026&month2=12&day2=1&tz=Etc%2FUTC&format=onlycomma&report_type=3'
    (cache/'weather.csv').write_bytes(get(url).content)
import numpy as np
import pandas as pd
from shapely.geometry import shape, Point
from shapely import STRtree

def read(name):
    return json.loads((cache / (name+'.json')).read_text())

tracts = {f['properties']['GEOID']:shape(f['geometry']) for f in read('tracts')}
ids = list(tracts)
tree = STRtree(list(tracts.values()))
def tract(point):
    if point is None:
        return None
    matches = tree.query(point, predicate='intersects')
    return ids[min(matches)] if len(matches) else None

buildings = {x['attributes']['bin']:tract(Point(x['centroid']['x'],x['centroid']['y'])) for x in read('points')}
cert = pd.DataFrame([f['properties'] for f in read('cert')]).dropna(subset=['bin'])
cert = cert.sort_values(['inspectiondate','objectid']).drop_duplicates('bin',keep='last')
cert['tract'] = cert.bin.map(buildings)
cert['active'] = (cert.inspectionresult=='Certified') & (cert.expirationdate >= pd.Timestamp('2026-03-01').timestamp()*1000)
print('buildings, unmapped',len(cert),cert.tract.isna().sum())
context = pd.DataFrame(read('acs'))
context['active'] = cert.groupby('tract').active.mean()

calls = read('calls')
df = pd.DataFrame([f['properties'] for f in calls])
assert df.objectid.is_unique
df['false'] = (df.incident_type_cat_2=='False Alarm').astype(int)
df['time'] = pd.to_datetime(df.alarm_date_time,unit='ms',utc=True)
df['month'] = df.time.dt.month
points = [shape(f['geometry']) if f['geometry'] else None for f in calls]
df['tract'] = [tract(p) for p in points]
print('time range',df.time.min(),df.time.max(), 'false',df.false.sum(), 'unmatched',df.tract.isna().sum())
xy = np.array([[p.x,p.y] if p else [np.nan,np.nan] for p in points])
# Local equirectangular distance in km, centered on latitude 40.
def distance(pt):
    return np.linalg.norm((xy-pt)*[85.18,111.2],axis=1)
df['distance'] = distance([-75.1636,39.9526])
df['near'] = (np.min([distance(f['geometry']['coordinates'][:2]) for f in read('stations')],axis=0)<.2).astype(int)
local = df.time.dt.tz_convert('America/New_York')
df['weekend'] = (local.dt.weekday>=5).astype(int)
for q in [2,3,4]:
    df['q'+str(q)] = (local.dt.quarter==q).astype(int)
weather = pd.read_csv(cache/'weather.csv',na_values=['M']).replace({'T':0})
weather['time'] = pd.to_datetime(weather.valid,utc=True).astype(df.time.dtype)
weather = weather.drop_duplicates('time').sort_values('time')
df = pd.merge_asof(df.sort_values('time'),weather,on='time',direction='backward',tolerance=pd.Timedelta(minutes=90))
df = df.join(context,on='tract')
features = ['tmpf','p01i','sknt','active',*acs,'distance','near','weekend','q2','q3','q4']
print(df[features].isna().sum())
complete = df.dropna(subset=features+['tract'])
print('complete, positive',len(complete),complete.false.sum())
complete[['time','tract','false']+features].to_csv(cache/'model.csv',index=False)
def evaluate(train, test, columns):
    a,b = train[columns].to_numpy(float),test[columns].to_numpy(float)
    x,z = [np.column_stack([np.ones(len(v)),(v-a.mean(0))/a.std(0)]) for v in (a,b)]
    beta = np.zeros(x.shape[1])
    for _ in range(60):
        p = 1/(1+np.exp(-x@beta))
        delta = np.linalg.solve((x.T*(p*(1-p)))@x,x.T@(train.false.values-p))
        beta += delta
        if np.max(abs(delta)) < 1e-8:
            break
    else:
        raise RuntimeError('No convergence')
    ranks = pd.Series(z@beta).rank()
    y = test.false.to_numpy()
    n = y.sum()
    scores = pd.DataFrame(dict(score=z@beta, y=y)).groupby("score").y.agg(["size","sum"]).sort_index(ascending=False)
    roc.append(np.vstack([[0,0],np.column_stack([(scores["size"]-scores["sum"]).cumsum()/(len(y)-n),scores["sum"].cumsum()/n])]))
    return (ranks[y==1].sum()-n*(n+1)/2)/(n*(len(y)-n))

train,test = complete[complete.month<11],complete[complete.month==11]
print('train, test, test positives',len(train),len(test),test.false.sum())
roc = []
for k in [4,8,len(features)]:
    print('holdout AUC',k,evaluate(train,test,features[:k]))
monthly = df.groupby('month').false.agg(['size','sum','mean'])
stats = df.groupby('tract').false.agg(['size','sum','mean'])
print(monthly, stats[stats['size']>=20]['mean'].describe(),len(stats))
out = Path('assets/projects')
def canvas(w,h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Arial,sans-serif" fill="#503e36"><rect width="100%" height="100%" fill="#fffdf9"/>']
def label(x,y,t,size=17,anchor='start',color='#503e36',weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">{t}</text>')
def line(x,y,x2,y2,c='#ded4ca'):
    svg.append(f'<path d="M{x} {y}L{x2} {y2}" stroke="{c}"/>')
def save(n):
    (out/f'alarm-{n}.svg').write_text('\n'.join(svg+['</svg>']),encoding='utf8')
rust='#a54836'
svg=canvas(960,470)
colors=['#f5e3ce','#e9bb99','#d58c6e','#b85944','#803124','#dedbd5']
for g,polygon in tracts.items():
    row=stats.loc[g]
    color=colors[5 if row['size']<20 else int(np.searchsorted([.6,.7,.8,.9],row['mean'],side='right'))]
    parts=[]
    simple=polygon.simplify(.00018)
    for poly in getattr(simple,'geoms',[simple]):
        for ring in [poly.exterior,*poly.interiors]:
            parts.append('M'+' '.join(f'{510+(x+75.30)*1010:.1f},{20+(40.14-y)*1320:.1f}' for x,y in ring.coords)+'Z')
    svg.append(f'<path d="{"".join(parts)}" fill="{color}" fill-rule="evenodd" stroke="#fffdf9" stroke-width=".65"/>')
label(50,66,'PHILADELPHIA   /   MAR – NOV 2026',18,color=rust,weight=700)
label(48,122,'False alarms by tract',36,weight=700)
label(50,160,'Share of fire and false alarm records',21)
label(50,190,f'{int(stats["size"].sum()):,} incidents matched to a tract',20)
for i,name in enumerate(['Below 60%','60 to <70%','70 to <80%','80 to <90%','90 to 100%','Under 20 calls']):
    x,y=50+i//3*200,247+(i%3)*45
    svg.append(f'<rect x="{x}" y="{y-18}" width="28" height="22" fill="{colors[i]}"/>')
    label(x+38,y,name.replace('<','&lt;'),20)
label(50,425,'City of Philadelphia  ·  NERIS  /  2020 Census tracts',15)
save('tracts')

svg=canvas(760,390)
label(34,42,'False alarms as a share of fire and false alarm records',23,weight=700)
label(34,76,f'Philadelphia  /  March – November 2026  /  {len(df):,} incidents',18)
Y=lambda f: 310-(f-.70)*1000
for y in [.7,.75,.8,.85,.9]:
    line(80,Y(y),720,Y(y))
    label(67,Y(y)+5,f'{y:.0%}',16,'end')
for i,(month,f) in enumerate(monthly['mean'].items()):
    x,y=100+i*75,Y(f)
    if i:
        svg.append(f'<path stroke="{rust}" stroke-width="3" d="M{px} {py}L{x} {y}"/>')
    svg.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{rust}"/>')
    label(x,y-12,f'{f:.1%}',17,'middle',rust,700)
    label(x,344,'Mar Apr May Jun Jul Aug Sep Oct Nov'.split()[i],18,'middle')
    px,py=x,y
save('monthly')

svg=canvas(760,450)
label(35,40,'ROC curves  /  November 2026',24,weight=700)
label(35,73,f'Philadelphia  ·  {len(test):,} complete incidents held out for evaluation',18)
for t in np.arange(0,1.01,.25):
    x,y=86+290*t,385-290*t
    line(x,95,x,385)
    line(86,y,376,y)
    label(x,407,f'{t:.0%}',15,'middle')
    label(76,y+5,f'{t:.0%}',15,'end')
label(230,436,'False positive rate',17,'middle')
svg.append('<text transform="translate(20 240) rotate(-90)" text-anchor="middle">True positive rate</text>')
line(86,385,376,95,'#807268')
label(420,157,'Model inputs',19,weight=700)
label(717,157,'AUC',19,'end',weight=700)
for i,(arr,c,t) in enumerate(zip(roc,['#b7997e','#57514c',rust],['Weather + certificates','+ Neighborhood','+ Time and location'])):
    pts=' '.join(f'{86+290*x:.1f},{385-290*y:.1f}' for x,y in arr)
    svg.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.2"/>')
    y=210+i*55
    svg.append(f'<rect x="415" y="{y-14}" width="21" height="12" fill="{c}"/>')
    label(445,y,t,17)
    label(717,y,f'{np.trapezoid(arr[:,1],arr[:,0]):.3f}',18,'end')
save('roc')

