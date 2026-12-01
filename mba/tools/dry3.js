// wie dry2.js, aber mit Browser-Konfiguration (browser_cfg.json) -> CSV identisch zum Browser-Upload; schreibt out_csv + thumbs.json
const {chromium}=require('playwright'); const fs=require('fs'); const crypto=require('crypto');
(async()=>{const b=await chromium.launch(); const p=await b.newPage(); await p.setContent('<html><body></body></html>');
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.addScriptTag({content:fs.readFileSync(__dirname+'/render_quotes.js','utf8')});
 const F='/tmp/kt/fonts/'; const m={Caprasimo:'Caprasimo-Regular.ttf',Bebas:'BebasNeue-Regular.ttf',Archivo:'ArchivoBlack-Regular.ttf',Pacifico:'Pacifico-Regular.ttf',LibreBaskerville:'LibreBaskerville.ttf'};
 const bc=JSON.parse(fs.readFileSync(__dirname+'/browser_cfg.json')); const cfg=Object.assign(bc.base,{products:bc.products}); cfg.fonts={}; for(const k in m) cfg.fonts[k]='data:font/ttf;base64,'+fs.readFileSync(F+m[k]).toString('base64');
 await p.evaluate(([c,pv])=>{window.MBAQ_CFG=c; window.__PREV=pv;},[cfg,!!process.env.PREV_DIR]);
 const rows=JSON.parse(fs.readFileSync(process.argv[2])); const chunk=+(process.argv[4]||rows.length);
 let tot=0, rem=[], thumbs=[], csvs=[];
 for(let i=0;i<rows.length;i+=chunk){ const ch=rows.slice(i,i+chunk);
  const r=await p.evaluate(async ch=>{MBAQ.reset(); MBAQ.addChunk(ch); const s=await MBAQ.build(); const csv=await window.__mbaq.csv.text();
    const th=[]; for(const f of window.__mbaq.pngs){ if(/_[a-z]+\.png$/.test(f.name)) continue; const bm=await createImageBitmap(f); const c=document.createElement('canvas'); c.width=225;c.height=270; const g=c.getContext('2d'); g.fillStyle=/ D\.png|ICON|STACK|BDAY|CANT/.test(f.name)&&!/ H\.png/.test(f.name)?'#222':'#f2c6d2'; g.fillRect(0,0,225,270); g.drawImage(bm,0,0,225,270); th.push([f.name,c.toDataURL()]); if(window.__PREV){ const W=1500,H=Math.round(1500*bm.height/bm.width); const c2=document.createElement('canvas'); c2.width=W;c2.height=H; const g2=c2.getContext('2d'); const dk=/ D\.png|ICON|STACK|BDAY|CANT/.test(f.name)&&!/ H\.png/.test(f.name); g2.fillStyle=dk?'#3A3A3C':'#D4D4D6'; g2.fillRect(0,0,W,H); g2.drawImage(bm,0,0,W,H); th.push(['JPG:'+f.name,c2.toDataURL('image/jpeg',0.85)]); } }
    return {s:{products:s.products,removed:s.removed},csv,th};},ch);
  tot+=r.s.products; rem.push(...r.s.removed); thumbs.push(...r.th); csvs.push(r.csv);
 }
 if(process.argv[3]){ fs.writeFileSync(process.argv[3],csvs[0]); csvs.forEach((c,i)=>{ if(csvs.length>1) fs.writeFileSync(process.argv[3].replace('.csv','_'+i+'.csv'),c); console.log('csv',i,crypto.createHash('sha256').update(c).digest('hex')); }); }
 console.log('products',tot,'designs',rows.length,'removed',JSON.stringify(rem));
 if(process.env.PREV_DIR){ fs.mkdirSync(process.env.PREV_DIR,{recursive:true}); for(const [n,u] of thumbs.filter(t=>t[0].startsWith('JPG:'))) fs.writeFileSync(process.env.PREV_DIR+'/'+n.slice(4).replace(/\.png$/,'').replace(/[^A-Za-z0-9_-]+/g,'_')+'.jpg',Buffer.from(u.split(',')[1],'base64')); thumbs=thumbs.filter(t=>!t[0].startsWith('JPG:')); }
 fs.writeFileSync('thumbs.json',JSON.stringify(thumbs)); await b.close();})();
