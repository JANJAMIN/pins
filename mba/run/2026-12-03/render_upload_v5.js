/* MBA I-Love Pipeline: render_upload.js (v5: optionale 12. Spalte mk = nur dieser Marktplatz, z.B. .de; v4: alle Produkttypen; art_kinds in config: mode top = Bekleidung oben ausgerichtet, mode fit = Motiv zentriert eingepasst, optional bg = Hintergrundfarbe)
   Laeuft im Merch-Tab (merch.amazon.com) via javascript_tool.
   1) window.MBA_CFG = <config.json>            (einmal)
   2) MBA.addChunk("<zeilen>")                  (beliebig oft, Zeilenformat s.u.)
   3) await MBA.build()                         -> erzeugt PNGs + CSV in window.__mba (Status in MBA.state)
   4) MBA.uploadCsv() / MBA.uploadPngs()        auf den jeweiligen Portalseiten
   Zeilenformat (eine Zeile pro Design, Felder mit TAB getrennt):
   cluster  art_text  kw_en  w_de  kw_de  w_fr  kw_fr  w_it  kw_it  w_es  kw_es  [mk]
   mk (optional) = Marktplatz-Schluessel aus config.markets (.de/.fr/.it/.es/.co.uk/.com): Design nur dort; leer = alle Maerkte
   art_text = exakter Shirt-Text, z.B. "I Love Sauna" oder "I Love My Treadmill"
   w_xx = Wort in Landessprache (leer = englisches Wort), kw_xx = kurze Keyword-Phrase in Landessprache */
window.MBA = (()=>{
const S = {rows:[], state:{phase:'idle'}};
const fold = s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^\x20-\x7E]/g,'');
const cut = (s,n)=>{ if(s.length<=n) return s; s=s.slice(0,n); const i=s.lastIndexOf(' '); return (i>n*0.6?s.slice(0,i):s).replace(/[ ,.;:-]+$/,''); };
const fill = (t,o)=>t.replace(/\{(\w)\}/g,(_,k)=>o[k]??'');
function addChunk(txt){
  for(const line of txt.split('\n')){ if(!line.trim()) continue;
    const f=line.split('\t'); if(f.length<3) throw new Error('Zeile kaputt: '+line);
    const [cluster,art,kw_en,w_de,kw_de,w_fr,kw_fr,w_it,kw_it,w_es,kw_es,mk]=f;
    S.rows.push({cluster,art,kw:{en:kw_en||'',de:kw_de||'',fr:kw_fr||'',it:kw_it||'',es:kw_es||''},w:{de:w_de,fr:w_fr,it:w_it,es:w_es},mk:(mk||'').trim()}); }
  return S.rows.length;
}
function parseArt(art){
  const m=/^i love my (.+)$/i.exec(art); if(m) return {segs:['I','♥','MY'],word:m[1]};
  const n=/^i love (.+)$/i.exec(art); return {segs:['I','♥'],word:n?n[1]:art};
}
async function build(){
  const C=window.MBA_CFG; if(!C) throw new Error('MBA_CFG fehlt');
  const L=C.layout, W=4500, CAP=L.cap, TOP=L.top, MAXW=Math.floor(W*L.maxw); let H=5400;
  const KINDS=Object.assign({"tee":{"w":4500,"h":5400,"mode":"top"},"hoodie":{"w":4500,"h":4050,"mode":"top"},"case":{"w":1800,"h":3200,"mode":"fit","bg":"#FFFFFF","pad":0.14},"pop":{"w":485,"h":485,"mode":"fit","bg":"#FFFFFF","pad":0.2},"square":{"w":2925,"h":2925,"mode":"fit","pad":0.12},"square_bg":{"w":2925,"h":2925,"mode":"fit","bg":"#FFFFFF","pad":0.12},"wrap":{"w":3000,"h":1400,"mode":"fit","pad":0.1},"travel":{"w":3213,"h":1571,"mode":"fit","pad":0.1},"mug":{"w":2700,"h":1050,"mode":"fit","pad":0.1},"journal":{"w":1050,"h":1950,"mode":"fit","bg":"#FFFFFF","pad":0.14},"mousepad":{"w":2400,"h":1950,"mode":"fit","bg":"#FFFFFF","pad":0.12},"hat":{"w":1500,"h":675,"mode":"fit","pad":0.06},"small":{"w":1200,"h":1200,"mode":"fit","pad":0.1},"crossbody":{"w":1200,"h":750,"mode":"fit","pad":0.08}},C.art_kinds||{});
  const out2=document.createElement('canvas'); const g2=out2.getContext('2d');
  const PRODUCTS=C.products||[{product:C.product,fits:C.fits,colors:C.colors,price:C.price,art:'tee',location:'Front'}];
  S.state={phase:'font'};
  const ff=new FontFace('MBACap',`url(${C.font_url})`); await ff.load(); document.fonts.add(ff);
  const cv=document.createElement('canvas'); cv.width=W; cv.height=H; const g=cv.getContext('2d');
  g.font='1000px MBACap'; const capRatio=g.measureText('H').actualBoundingBoxAscent/1000;
  const fnt=c=>`${c/capRatio}px MBACap`;
  const ink=(t,c)=>{g.font=fnt(c); const m=g.measureText(t); return {w:m.actualBoundingBoxLeft+m.actualBoundingBoxRight,l:m.actualBoundingBoxLeft}};
  const half=C.heart_half, hp=half.concat(half.slice().reverse().map(([x,y])=>[-x,y])), hpw=2*Math.max(...half.map(p=>p[0]));
  const capFor=ls=>{let c=CAP; while(c>200 && Math.max(...ls.map(l=>ink(l,c).w))>MAXW) c-=10; return c};
  const split=w=>{const p=w.split(' '); if(p.length<2) return [w]; let b=null; for(let i=1;i<p.length;i++){const a=[p.slice(0,i).join(' '),p.slice(i).join(' ')]; const s=Math.max(a[0].length,a[1].length); if(!b||s<b[0]) b=[s,a]} return b[1]};
  function drawBase(art,h){
    H=h; if(cv.height!==H){cv.height=H;}
    const {segs,word}=parseArt(art); g.clearRect(0,0,W,H);
    const hh=L.heart_h*CAP, hw=hpw*hh, gap=L.gap_i_heart*CAP;
    const ws=segs.map(s=>s==='♥'?hw:ink(s,CAP).w); let x=(W-(ws.reduce((a,b)=>a+b,0)+gap*(segs.length-1)))/2;
    segs.forEach((s,i)=>{
      if(s==='♥'){const ox=x+hw/2, oy=TOP+(CAP-hh)/2; g.fillStyle=C.heart_color; g.beginPath(); hp.forEach((p,j)=>{const X=ox+p[0]*hh,Y=oy+p[1]*hh; j?g.lineTo(X,Y):g.moveTo(X,Y)}); g.closePath(); g.fill();}
      else {g.font=fnt(CAP); g.fillStyle=C.text_color; g.fillText(s,x+ink(s,CAP).l,TOP+CAP);}
      x+=ws[i]+gap; });
    let lines=[word]; const sp=split(word);
    if(capFor(lines)<0.6*CAP && sp.length>1 && Math.min(...sp.map(s=>s.length))>=4 && capFor(sp)>capFor(lines)*1.15) lines=sp;
    const c2=capFor(lines); let y=TOP+CAP+L.gap_line*CAP;
    lines.forEach(l=>{const k=ink(l,c2); g.font=fnt(c2); g.fillStyle=C.text_color; g.fillText(l,(W-k.w)/2+k.l,y+c2); y+=c2*1.45});
    // QA: Inhalt innerhalb der Flaeche?
    const d=g.getImageData(0,0,W,H).data; let minx=W,maxx=0,maxy=0;
    for(let yy=0;yy<H;yy+=8) for(let xx=0;xx<W;xx+=8){ if(d[(yy*W+xx)*4+3]>0){ if(xx<minx)minx=xx; if(xx>maxx)maxx=xx; if(yy>maxy)maxy=yy; } }
    return {minx,maxx,maxy};
  }
  function bbox(){ const d=g.getImageData(0,0,W,H).data; let x0=W,x1=0,y0=H,y1=0;
    for(let yy=0;yy<H;yy+=4) for(let xx=0;xx<W;xx+=4){ if(d[(yy*W+xx)*4+3]>0){ if(xx<x0)x0=xx; if(xx>x1)x1=xx; if(yy<y0)y0=yy; if(yy>y1)y1=yy; } }
    return [Math.max(0,x0-4),Math.max(0,y0-4),Math.min(W,x1+8),Math.min(H,y1+8)]; }
  async function render(art,kind){
    const K=KINDS[kind]||KINDS.tee;
    if((K.mode||'top')==='top'){
      const b=drawBase(art,K.h);
      if(b.minx<40||b.maxx>W-40||b.maxy>H-80) throw new Error('Layout ausserhalb: '+art);
      return await new Promise(r=>cv.toBlob(r,'image/png'));
    }
    // mode fit: Motiv auf Basisflaeche zeichnen, zuschneiden, zentriert in Zielformat einpassen
    drawBase(art,5400); const [x0,y0,x1,y1]=bbox(); const bw=x1-x0, bh=y1-y0;
    out2.width=K.w; out2.height=K.h; g2.clearRect(0,0,K.w,K.h);
    if(K.bg){ g2.fillStyle=K.bg; g2.fillRect(0,0,K.w,K.h); }
    const pad=K.pad??0.12; const s=Math.min(K.w*(1-2*pad)/bw, K.h*(1-2*pad)/bh);
    const dw=bw*s, dh=bh*s; const dx=(K.w-dw)/2, dy=(K.h-dh)/2+(K.dy||0)*K.h;
    g2.imageSmoothingQuality='high'; g2.drawImage(cv,x0,y0,bw,bh,dx,dy,dw,dh);
    return await new Promise(r=>out2.toBlob(r,'image/png'));
  }
  const ids=new Set(), pngs=[], out=[];
  const head=['DESIGN ID','MARKETPLACE','PRODUCT TYPE','ARTWORK LOCATION 1','ARTWORK FILE NAME 1','ARTWORK LOCATION 2','ARTWORK FILE NAME 2','FIT TYPE 1','FIT TYPE 2','FIT TYPE 3','FIT TYPE 4',...Array.from({length:10},(_,i)=>'COLOR '+(i+1)),'LIST PRICE','BRAND','DESIGN TITLE','FEATURE BULLET 1','FEATURE BULLET 2','DESCRIPTION','SEARCHABILITY'];
  const q=v=>{v=String(v); return /[",\n]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v};
  out.push(head.map(q).join(','));
  let i=0;
  for(const r of S.rows){
    S.state={phase:'render',done:i++,total:S.rows.length};
    let id=fold(r.art.replace(/^i love (my )?/i,m=>m.toLowerCase().includes('my')?'My ':'')).trim().slice(0,50);
    while(ids.has(id)) id=id+'_2'; ids.add(id);
    const kinds=[...new Set(PRODUCTS.map(p=>p.art||'tee'))]; const fname={};
    for(const k of kinds){ const fn=id+(k==='tee'?'':'_'+k)+'.png'; const blob=await render(r.art,k); pngs.push(new File([blob],fn,{type:'image/png'})); fname[k]=fn; }
    const e=parseArt(r.art).word;
    for(const P of PRODUCTS) for(const [mk,lang] of Object.entries(C.markets)){
      if(P.markets && !P.markets.includes(mk)) continue;
      if(r.mk && r.mk!==mk) continue;
      const ascii=(lang==='en');
      const loc=(lang==='en'||!r.w[lang])?e:r.w[lang];
      const o={e, w:loc, k:r.kw[lang]||r.kw.en, a:r.art};
      o.t=(loc.toLowerCase()===e.toLowerCase())?'':loc;
      const ph=(o.k||'').split(',').map(x=>x.trim()).filter(Boolean);
      const cap1=x=>lang==='en'?x.replace(/(^|\s)(\S)/g,(m,a,b)=>a+b.toUpperCase()):x.charAt(0).toUpperCase()+x.slice(1);
      const A=v=>ascii?fold(v):v;
      // Titel: Phrasen anhaengen solange <= 60 Zeichen
      let title=A(fill(C.title_tpl[lang],{...o,K:''}).replace(/\s+/g,' ').trim());
      for(const x of ph){ const t2=title+' '+A(cap1(x)); if(t2.length<=60) title=t2; else break; }
      let t=C.text_tpl[lang+'|'+r.cluster]||C.text_tpl[lang+'|default'];
      // Bullets: Phrasen von hinten kuerzen bis <= 256
      const mk3=n=>{const oo={...o,k:ph.slice(0,n).join(', ')}; let tt=n?t:t.map(x=>x.replace(/\s*[^.]*\{k\}\.?/,'')); return tt.map(x=>A(fill(x,oo)));};
      let n=ph.length, bb=mk3(n); while(n>0 && (bb[0].length>256||bb[1].length>256)){ n--; bb=mk3(n); }
      let [b1,b2,ds]=bb;
      title=cut(title,60); b1=cut(b1,256); b2=cut(b2,256); if(ds.length<75) ds=ds+' '+fold(C.desc_pad||''); ds=cut(ds,2000);
      const brand=ascii?fold(C.brand[r.cluster]||C.brand.default):(C.brand[r.cluster]||C.brand.default);
      const pad=(a,n)=>a.concat(Array(n).fill('')).slice(0,n);
      out.push([id,mk,P.product,P.location||'Front',fname[P.art||'tee'],'','',...pad(P.fits,4),...pad(P.colors,10),P.price[mk]||P.price.default,brand,title,b1,b2,ds,'Searchable'].map(q).join(','));
    }
  }
  const csv=new File(['﻿'+out.join('\r\n')+'\r\n'],'mba_batch.csv',{type:'text/csv'});
  window.__mba={csv,pngs};
  S.state={phase:'built',designs:S.rows.length,pngs:pngs.length,products:out.length-1,csvKB:Math.round(csv.size/1024)};
  return S.state;
}
function setFiles(sel,files){const inp=document.querySelector(sel); if(!inp) throw new Error('Kein Upload-Feld: '+sel); const dt=new DataTransfer(); files.forEach(f=>dt.items.add(f)); inp.files=dt.files; inp.dispatchEvent(new Event('input',{bubbles:true})); inp.dispatchEvent(new Event('change',{bubbles:true}));}
function uploadCsv(){ setFiles('input[type=file][accept*="csv"]',[window.__mba.csv]); return 'csv gesetzt'; }
async function uploadPngs(chunk=20){
  const sleep=ms=>new Promise(r=>setTimeout(r,ms)), busy=()=>/\nUploading\n/.test(document.body.innerText);
  const P=window.__mba.pngs; S.state={phase:'upload',done:0,total:P.length};
  for(let i=0;i<P.length;i+=chunk){ setFiles('input[type=file][accept="image/png"]',P.slice(i,i+chunk)); await sleep(3000); while(busy()) await sleep(2000); S.state.done=Math.min(i+chunk,P.length); }
  const t=document.body.innerText; S.state.missing=t.includes('Missing artwork file')?t.split('Missing artwork file')[1].slice(0,500):'none'; S.state.phase='uploaded'; return S.state;
}
function reset(){S.rows=[]; S.state={phase:'idle'}; window.__mba=null;}
return {addChunk,build,uploadCsv,uploadPngs,reset,get state(){return S.state}, get count(){return S.rows.length}};
})(); 'MBA geladen'
