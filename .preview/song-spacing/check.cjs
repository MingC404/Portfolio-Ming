const fs=require('fs'),path=require('path'),http=require('http'),assert=require('assert/strict');
const {chromium}=require('C:/Users/Yiming/AppData/Local/npm-cache/_npx/420ff84f11983ee5/node_modules/@playwright/test');
const root=process.cwd();
const server=http.createServer((req,res)=>{let filename=path.join(root,decodeURIComponent(new URL(req.url,'http://localhost').pathname));if(fs.existsSync(filename)&&fs.statSync(filename).isDirectory())filename=path.join(filename,'index.html');if(!filename.startsWith(root+path.sep)){res.writeHead(403);return res.end();}fs.readFile(filename,(err,data)=>{if(err){res.writeHead(404);return res.end();}res.setHeader('Content-Type',({'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.svg':'image/svg+xml','.geojson':'application/json'})[path.extname(filename)]||'application/octet-stream');res.end(data);});});

(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));const base='http://127.0.0.1:'+server.address().port;const b=await chromium.launch();const audits=[];
 for(const width of [1536,390]){
 const p=await b.newPage({viewport:{width,height:1000}});await p.goto(base+'/blog-posts/building-in-the-song-style.html',{waitUntil:'networkidle'});await p.locator('img').evaluateAll(es=>Promise.all(es.map(e=>{e.loading='eager';return e.decode()})));await p.evaluate(()=>document.fonts.ready);
 const metrics=await p.evaluate(()=>{const rows=[...document.querySelectorAll('.site-reading-row')].map(e=>{const s=getComputedStyle(e);return {gap:s.columnGap,height:e.getBoundingClientRect().height,imageWidth:e.querySelector('img').getBoundingClientRect().width,title:getComputedStyle(e.querySelector('strong')).display}});return {rows,rowGap:getComputedStyle(document.querySelector('.site-reading-rows')).gap,floors:[...document.querySelectorAll('.floor-plan img')].map(e=>{const r=e.getBoundingClientRect();return {w:r.width,h:r.height,nw:e.naturalWidth,nh:e.naturalHeight,fit:getComputedStyle(e).objectFit}}),overflow:document.documentElement.scrollWidth>innerWidth}});
 assert(!metrics.overflow);assert.equal(metrics.rowGap,'8px');assert(metrics.rows.every(r=>r.gap==='12px'&&r.title==='block'&&r.imageWidth===(width>530?224:112)));assert(Math.abs(metrics.floors[0].w-metrics.floors[1].w)<1);assert(Math.abs(metrics.floors[2].w/metrics.floors[1].w-.575)<.001);assert(metrics.floors.every(f=>Math.abs(f.w/f.h-f.nw/f.nh)<.001));if(width>1000)assert.equal(metrics.floors[0].w,640);
 await p.locator('.site-reading-rows').screenshot({path:'.preview/song-spacing/strategies-'+width+'.png'});for(let i=0;i<3;i++)await p.locator('.floor-plan').nth(i).screenshot({path:'.preview/song-spacing/floor-'+(i+1)+'-'+width+'.png'});audits.push({width,...metrics});console.log(width,'PASS compact rows, original diagram sizes, unchanged first/second plans, 57.5% third plan and native aspect ratios');await p.close();
 }
 fs.writeFileSync('.preview/song-spacing/browser-audit.json',JSON.stringify(audits,null,2));await b.close();server.close();
})().catch(e=>{console.error(e);server.close();process.exit(1)});

