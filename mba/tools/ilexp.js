// lokaler Dry-Run fuer render_upload_v5 (I Love): node ildry.js cfg.json rows.tsv out.csv  [PREV_DIR env]
const {chromium}=require('playwright'); const fs=require('fs'); const crypto=require('crypto');
(async()=>{const b=await chromium.launch(); const p=await b.newPage(); await p.setContent('<html><body></body></html>');
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.addScriptTag({content:fs.readFileSync('/home/claude/pins/mba/run/2026-12-06/render_upload_v5.js','utf8')});
 const cfg=JSON.parse(fs.readFileSync(process.argv[2])); cfg.font_url='data:font/ttf;base64,'+fs.readFileSync('/tmp/kt/fonts/Caprasimo-Regular.ttf').toString('base64');
 const r=await p.evaluate(async([c,tsv,pv])=>{window.MBA_CFG=c; MBA.reset(); MBA.addChunk(tsv); const s=await MBA.build(); const csv=await window.__mba.csv.text(); const th=[]; const files=[]; for(const f of window.__mba.pngs){const ab=new Uint8Array(await f.arrayBuffer()); let s2='';for(let i=0;i<ab.length;i+=32768)s2+=String.fromCharCode.apply(null,ab.subarray(i,i+32768)); files.push([f.name,btoa(s2)]);}
   for(const f of window.__mba.pngs){ if(/_[a-z]+\.png$/.test(f.name)) continue; const bm=await createImageBitmap(f); const c1=document.createElement('canvas'); c1.width=225;c1.height=270; const g=c1.getContext('2d'); g.fillStyle='#f2c6d2'; g.fillRect(0,0,225,270); g.drawImage(bm,0,0,225,270); th.push([f.name,c1.toDataURL()]);
     if(pv){const W=1500,H=1800; const c2=document.createElement('canvas'); c2.width=W;c2.height=H; const g2=c2.getContext('2d'); g2.fillStyle='#D4D4D6'; g2.fillRect(0,0,W,H); g2.drawImage(bm,0,0,W,H); th.push(['JPG:'+f.name,c2.toDataURL('image/jpeg',0.85)]);} }
   return {s,csv,th,files};},[cfg,fs.readFileSync(process.argv[3],'utf8'),!!process.env.PREV_DIR]);
 fs.writeFileSync(process.argv[4],r.csv); const PD=process.argv[5]; fs.mkdirSync(PD,{recursive:true}); for(const [n,b] of r.files) fs.writeFileSync(PD+'/'+n,Buffer.from(b,'base64')); console.log(JSON.stringify(r.s)); console.log('sha',crypto.createHash('sha256').update(r.csv).digest('hex'));
 let th=r.th; if(process.env.PREV_DIR){ fs.mkdirSync(process.env.PREV_DIR,{recursive:true}); for(const [n,u] of th.filter(t=>t[0].startsWith('JPG:'))) fs.writeFileSync(process.env.PREV_DIR+'/IL_'+n.slice(4).replace(/\.png$/,'').replace(/[^A-Za-z0-9_-]+/g,'_')+'.jpg',Buffer.from(u.split(',')[1],'base64')); th=th.filter(t=>!t[0].startsWith('JPG:')); }
 fs.writeFileSync('thumbs.json',JSON.stringify(th)); await b.close();})();
