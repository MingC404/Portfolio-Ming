const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const {chromium}=require('C:/Users/Yiming/AppData/Local/npm-cache/_npx/420ff84f11983ee5/node_modules/@playwright/test');
const root=process.cwd();
const server=http.createServer((req,res)=>{let filename=path.join(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(fs.existsSync(filename)&&fs.statSync(filename).isDirectory())filename=path.join(filename,'index.html');if(!filename.startsWith(root+path.sep)){res.writeHead(403);return res.end();}if(process.argv.includes('--candidates')){let rel=path.relative(root,filename);if(rel===path.join('assets','thumbnails','courtyard-housing.png'))rel=path.join('assets','thumbnails','courtyard-housing.webp');const candidate=path.join(root,'.preview/portfolio-image-review/candidates',rel);if(fs.existsSync(candidate))filename=candidate;}fs.readFile(filename,(err,data)=>{if(err){res.writeHead(404);return res.end();}res.setHeader('Content-Type',({'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.geojson':'application/json'})[path.extname(filename)]||'application/octet-stream');res.end(data);});});




(async()=>{
 const out='.preview/portfolio-image-review/';await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;const b=await chromium.launch();const audit=[];
 for(const [slug,id,count] of [['courtyard-housing','residential',17],['crab-field-transit-hub','station-market',14]])for(const width of [1536,390]){
  const p=await b.newPage({viewport:{width,height:1000}});const bad=[];p.on('response',r=>{if(r.url().startsWith(base)&&r.status()>=400)bad.push(r.url())});
  await p.goto(base+'/index.html#architecture-urban-design',{waitUntil:'networkidle'});const card=p.locator('[data-project="'+id+'"]');await card.scrollIntoViewIfNeeded();await card.locator('img').evaluate(e=>e.decode());await card.screenshot({path:out+slug+'-home-'+width+'.png'});await card.locator('.project-view').click();await p.waitForURL('**/blog-posts/'+slug+'.html');
  assert.equal(await p.locator('img').count(),count);assert(await p.locator('md-block img').evaluateAll(es=>es.every(e=>e.loading==='lazy')));
  await p.locator('img').evaluateAll(es=>Promise.all(es.map(e=>{e.loading='eager';return e.decode()})));await p.evaluate(()=>document.fonts.ready);
  const data=await p.locator('img').evaluateAll(es=>es.map(e=>{const r=e.getBoundingClientRect();return {file:e.src.split('/').pop(),native:[e.naturalWidth,e.naturalHeight],display:[r.width,r.height],objectFit:getComputedStyle(e).objectFit,objectPosition:getComputedStyle(e).objectPosition}}));
  assert(data.every(i=>i.native[0]>0));assert(!(await p.evaluate(()=>document.querySelector('.main').scrollWidth>document.querySelector('.main').clientWidth)));
  await p.screenshot({path:out+slug+'-hero-'+width+'.png'});
  const selectors=slug==='courtyard-housing'?['img[src$="/unit-types-b.webp"]','img[src$="/unit-types-c2.webp"]','img[src$="/cluster-a.webp"]']:['img[src$="/ground-floor.webp"]','img[src$="/vehicle-routes.webp"]'];
  for(const selector of selectors){const e=p.locator(selector);await e.scrollIntoViewIfNeeded();await e.screenshot({path:out+slug+'-'+selector.split('/').pop().split('.')[0]+'-'+width+'.png'})}
  const alpha=await p.locator(slug==='courtyard-housing'?'img[src$="/unit-types-c2.webp"]':'img[src$="/vehicle-routes.webp"]').evaluate(e=>{const c=document.createElement('canvas');c.width=e.naturalWidth;c.height=e.naturalHeight;const ctx=c.getContext('2d');ctx.drawImage(e,0,0);const data=ctx.getImageData(0,0,c.width,c.height).data;let transparent=0;for(let i=3;i<data.length;i+=4)if(data[i]===0)transparent++;return {transparent,total:data.length/4}});assert(alpha.transparent>0);
  if(slug==='courtyard-housing'){const scales=await p.locator('.cluster-scale img').evaluateAll(es=>es.map(e=>e.getBoundingClientRect().width/e.naturalWidth));assert(scales.every(s=>Math.abs(s-scales[0])<.00001));}
  assert.deepEqual(bad,[]);audit.push({slug,width,data,alpha,bad});console.log(slug,width,'PASS home thumbnail, hero crop, lazy images, fine drawings, alpha and no missing images');await p.close();
 }
 fs.writeFileSync(out+'browser-audit.json',JSON.stringify(audit,null,2));await b.close();server.close();
})().catch(e=>{console.error(e);server.close();process.exit(1)});
