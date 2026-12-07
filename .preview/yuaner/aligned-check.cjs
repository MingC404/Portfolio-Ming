const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const {chromium}=require('C:/Users/Yiming/AppData/Local/npm-cache/_npx/420ff84f11983ee5/node_modules/@playwright/test');
const root=process.cwd();
const server=http.createServer((req,res)=>{let filename=path.join(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(fs.existsSync(filename)&&fs.statSync(filename).isDirectory())filename=path.join(filename,'index.html');if(!filename.startsWith(root+path.sep)){res.writeHead(403);return res.end();}fs.readFile(filename,(err,data)=>{if(err){res.writeHead(404);return res.end();}res.setHeader('Content-Type',({'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.geojson':'application/json'})[path.extname(filename)]||'application/octet-stream');res.end(data);});});

(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;const b=await chromium.launch();const audit=[];
 for(const width of [1536,390]){
 const p=await b.newPage({viewport:{width,height:1000}});const bad=[];p.on('response',r=>{if(r.url().startsWith(base)&&r.status()>=400)bad.push(r.url())});await p.goto(base+'/blog-posts/yuaner-courtyard-life.html',{waitUntil:'networkidle'});await p.locator('img').evaluateAll(es=>Promise.all(es.map(e=>e.decode())));await p.evaluate(()=>document.fonts.ready);
 const info=await p.evaluate(()=>{const box=e=>{const r=e.getBoundingClientRect();return {x:r.x,y:r.y,w:r.width,h:r.height,bottom:r.bottom}};return {frames:[...document.querySelectorAll('.title-img-container >a')].map(box),images:[...document.querySelectorAll('.title-img-container img')].map(e=>({...box(e),nw:e.naturalWidth,nh:e.naturalHeight,fit:getComputedStyle(e).objectFit,position:getComputedStyle(e).objectPosition,src:e.src})),band:box(document.querySelector('.title-img-container')),title:box(document.querySelector('h1')),overflow:document.documentElement.scrollWidth>innerWidth}});
 assert(!info.overflow);assert.equal(info.frames.length,3);assert.deepEqual(info.images.map(x=>x.src.split('/').pop()),['courtyard-overview.webp','courtyard-relationship.webp','courtyard-detail.webp']);
 if(width>530){for(const f of info.frames){assert(Math.abs(f.y-info.frames[0].y)<.1);assert(Math.abs(f.bottom-info.frames[0].bottom)<.1);assert(Math.abs(f.w-info.frames[0].w)<.1);assert(Math.abs(f.w/f.h-.7)<.001)}assert(Math.abs(info.frames[1].x-info.frames[0].x-info.frames[0].w-8)<.1);assert(Math.abs(info.frames[2].x-info.frames[1].x-info.frames[1].w-8)<.1);assert(info.images.every(i=>i.fit==='cover'))}else{assert(info.images.every(i=>i.fit==='contain'&&Math.abs(i.w/i.h-i.nw/i.nh)<.001));assert(info.frames[1].y>info.frames[0].bottom);assert(info.frames[2].y>info.frames[1].bottom)}
 assert(info.title.y>=info.band.bottom);assert.deepEqual(bad,[]);await p.screenshot({path:'.preview/yuaner/aligned-'+width+'.png'});audit.push({width,...info});console.log(width,'PASS aligned desktop frames / complete mobile sequence, original files loaded');await p.close();
 }
 fs.writeFileSync('.preview/yuaner/aligned-audit.json',JSON.stringify(audit,null,2));await b.close();server.close();
})().catch(e=>{console.error(e);server.close();process.exit(1)});

