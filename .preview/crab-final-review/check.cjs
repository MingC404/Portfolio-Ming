const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const {chromium}=require('C:/Users/Yiming/AppData/Local/npm-cache/_npx/420ff84f11983ee5/node_modules/@playwright/test');
const root=process.cwd();
const server=http.createServer((req,res)=>{let filename=path.join(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(fs.existsSync(filename)&&fs.statSync(filename).isDirectory())filename=path.join(filename,'index.html');if(!filename.startsWith(root+path.sep)){res.writeHead(403);return res.end();}if(process.argv.includes('--candidates')&&filename.includes(path.join('assets','projects','crab-field-transit-hub'))){const candidate=path.join(root,'.preview/crab-final-review/display-candidates',path.basename(filename));if(fs.existsSync(candidate))filename=candidate;}fs.readFile(filename,(err,data)=>{if(err){res.writeHead(404);return res.end();}res.setHeader('Content-Type',({'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.geojson':'application/json'})[path.extname(filename)]||'application/octet-stream');res.end(data);});});




(async()=>{
 const out='.preview/crab-final-review/';await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;
 const browser=await chromium.launch();const audit=[];
 for(const width of [1536,390]){
  const p=await browser.newPage({viewport:{width,height:1000}}),bad=[];
  p.on('response',r=>{if(r.url().startsWith(base)&&r.status()>=400)bad.push(r.url())});
  await p.goto(base+'/index.html#architecture-urban-design',{waitUntil:'networkidle'});
  const card=p.locator('[data-project="station-market"]');await card.scrollIntoViewIfNeeded();await card.locator('img').evaluate(e=>e.decode());
  assert((await card.locator('img').getAttribute('src')).endsWith('/assets/thumbnails/crab-field-transit-hub.webp'));
  await card.screenshot({path:out+'home-'+width+'.png'});await card.locator('.project-view').click();
  await p.waitForURL('**/blog-posts/crab-field-transit-hub.html');
  await p.locator('img').evaluateAll(es=>Promise.all(es.map(e=>{e.loading='eager';return e.decode()})));
  await p.evaluate(()=>document.fonts.ready);
  const sizes=await p.locator('.plan-figure,.circulation-figure').evaluateAll(es=>es.map(e=>{
   const r=e.getBoundingClientRect(),c=e.closest('md-block').getBoundingClientRect(),i=e.querySelector('img'),ir=i.getBoundingClientRect();
   return {file:i.src.split('/').pop(),width:r.width,center:r.x+r.width/2,bodyCenter:c.x+c.width/2,bodyWidth:c.width,ratio:ir.width/ir.height,nativeRatio:i.naturalWidth/i.naturalHeight};
  }));assert.equal(sizes.length,4);
  for(const r of sizes){assert(Math.abs(r.center-r.bodyCenter)<1);assert(Math.abs(r.ratio-r.nativeRatio)<.001);assert(Math.abs(r.width-Math.min(r.bodyWidth,r.file==='ground-floor.webp'?640:576))<1)}
  assert.equal(await p.locator('img').count(),14);assert(await p.locator('.transit-content > .plan-figure').evaluate(e=>e.nextElementSibling.matches('p')&&e.nextElementSibling.querySelector('a').getAttribute('href').endsWith('#architecture-urban-design')));assert.equal(await p.locator('section[aria-labelledby="site-circulation"] .circulation-figure').count(),3);assert.deepEqual(await p.locator('.transit-content h2').allTextContents(),['Site & Station Market','Transfers & Site Circulation','Structure & Space']);assert(!(await p.evaluate(()=>document.querySelector('.main').scrollWidth>document.querySelector('.main').clientWidth)));
  for(const [name,selector] of [['circulation','.circulation-figure']]){const el=p.locator(selector).first();await el.scrollIntoViewIfNeeded();await el.screenshot({path:out+name+'-'+width+'.png'})}
  await p.locator('.transit-content > p').scrollIntoViewIfNeeded();await p.screenshot({path:out+'end-'+width+'.png'});const hero=await p.locator('.title-img').getAttribute('src');assert(hero.endsWith('/hero.webp'));
  const link=p.locator('.plan-figure a');const popEvent=p.waitForEvent('popup');await link.click();const popup=await popEvent;await popup.waitForLoadState('load');await popup.locator('img').evaluate(e=>e.decode());await popup.close();
  assert.deepEqual(bad,[]);audit.push({width,sizes,hero,bad,sources:await p.locator('img').evaluateAll(es=>es.map(e=>({url:e.src,width:e.naturalWidth,height:e.naturalHeight})))});
  console.log(width,'PASS Plan and caption immediately before Back; Circulation unchanged; thumbnail, hero and 14 images load');await p.close();
 }
 fs.writeFileSync(out+'browser-audit.json',JSON.stringify(audit,null,2));await browser.close();server.close();
})().catch(e=>{console.error(e);server.close();process.exit(1)});
