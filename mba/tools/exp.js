const {chromium}=require('playwright'); const fs=require('fs');
(async()=>{const b=await chromium.launch(); const p=await b.newPage(); await p.setContent('<html><body></body></html>');
 p.on('pageerror',e=>console.log('ERR',e.message));
 await p.addScriptTag({content:fs.readFileSync('render_quotes.js','utf8')});
 const F='/tmp/kt/fonts/'; const m={Caprasimo:'Caprasimo-Regular.ttf',Bebas:'BebasNeue-Regular.ttf',Archivo:'ArchivoBlack-Regular.ttf',Pacifico:'Pacifico-Regular.ttf',LibreBaskerville:'LibreBaskerville.ttf'};
 const cfg=JSON.parse(fs.readFileSync('quotes_config.json')); cfg.fonts={}; for(const k in m) cfg.fonts[k]='data:font/ttf;base64,'+fs.readFileSync(F+m[k]).toString('base64');
 await p.evaluate(c=>{window.MBAQ_CFG=c;},cfg);
 const rows=JSON.parse(fs.readFileSync(process.argv[2]||'extra_rows.json'));
 const OUT=process.argv[3]; fs.mkdirSync(OUT+'/png',{recursive:true}); let HEAD=null, BODY=[]; let tot=0, rem=[], per={}, thumbs=[];
 for(let i=0;i<rows.length;i+=20){ const ch=rows.slice(i,i+20);
  const r=await p.evaluate(async ch=>{MBAQ.reset(); MBAQ.addChunk(ch); const s=await MBAQ.build(); const csv=await window.__mbaq.csv.text(); const lines=csv.trim().split('\r\n').slice(1);
    const cnt={}; lines.forEach(l=>{const id=l.split(',')[0]; cnt[id]=(cnt[id]||0)+1;});
    const files=[]; for(const f of window.__mbaq.pngs){ const ab=new Uint8Array(await f.arrayBuffer()); let s='';for(let i=0;i<ab.length;i+=32768)s+=String.fromCharCode.apply(null,ab.subarray(i,i+32768)); files.push([f.name,btoa(s)]);} const th=[]; for(const f of window.__mbaq.pngs){ if(/_[a-z]+\.png$/.test(f.name)) continue; const bm=await createImageBitmap(f); const c=document.createElement('canvas'); c.width=225;c.height=270; const g=c.getContext('2d'); g.fillStyle=/ D\.png|ICON|STACK|BDAY|CANT/.test(f.name)&&!/ H\.png/.test(f.name)?'#222':'#f2c6d2'; g.fillRect(0,0,225,270); g.drawImage(bm,0,0,225,270); th.push([f.name,c.toDataURL()]); }
    return {s:{products:s.products,removed:s.removed},cnt,th,csv,files};},ch);
  tot+=r.s.products; const L=r.csv.replace(/^\ufeff/,'').trim().split('\r\n'); if(!HEAD)HEAD=L[0]; BODY.push(...L.slice(1)); for(const [n,b] of r.files) fs.writeFileSync(OUT+'/png/'+n,Buffer.from(b,'base64')); rem.push(...r.s.removed); Object.assign(per,r.cnt); thumbs.push(...r.th);
 }
 console.log('products',tot,'designs',rows.length,'removed',JSON.stringify(rem));
 console.log(JSON.stringify(per));
 fs.writeFileSync(OUT+'/upload.csv','\ufeff'+[HEAD,...BODY].join('\r\n')+'\r\n'); fs.writeFileSync('thumbs.json',JSON.stringify(thumbs)); await b.close();})();
