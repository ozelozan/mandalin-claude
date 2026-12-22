// node kaynak/kontrol.js <cikti-klasoru>  -> ekran görüntüleri + taşma ölçümü + favicon/paylaşım PNG'leri
const {chromium}=require(process.env.HOME+'/tools/npm-cache/_npx/f0a362733743bae2/node_modules/playwright');
const path=require('path'),S=path.join(__dirname,'../site'),C=process.argv[2],U='file://'+S+'/index.html';
(async()=>{
  const b=await chromium.launch();
  const ac=async(w,h,o={})=>{const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:o.s||1,reducedMotion:o.r||'reduce'});const p=await c.newPage();p.on('console',m=>console.log('konsol:',m.text()));p.on('pageerror',e=>console.log('HATA',e.message));await p.goto(U);await p.evaluate(()=>document.fonts.ready);return p};
  for(const [w,h] of [[320,568],[375,812],[812,375],[768,1024],[1024,768],[1440,900],[1920,1080]]){
    const p=await ac(w,h);await p.screenshot({path:`${C}/${w}x${h}.png`});
    console.log(w,h,JSON.stringify(await p.evaluate(()=>{const r=s=>{const a=document.querySelector(s).getBoundingClientRect();return [a.left,a.top,a.right,a.bottom].map(Math.round)};return{tasmaX:document.documentElement.scrollWidth-innerWidth,tasmaY:document.documentElement.scrollHeight-innerHeight,logo:r('.logo'),daire:r('.daire'),yazi:r('p'),font:document.fonts.check('600 20px "Open Sans"')}})));
    await p.context().close();
  }
  // animasyon kareleri
  let p=await ac(700,460,{r:'no-preference'});
  await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
  for(const t of [300,700,1000,1300,1500,1750,2100,3200]){
    await p.evaluate(t=>document.getAnimations().forEach(a=>a.currentTime=t),t);
    await p.screenshot({path:`${C}/an-${String(t).padStart(4,'0')}.png`});
  }
  // gerçek zamanlı oynat, bitişte maske kalkmalı ve hareketsiz hâlle aynı olmalı
  const a=await ac(1000,700,{r:'no-preference'});await a.waitForTimeout(3600);
  const x=await a.screenshot({path:C+'/bitis.png'}),d=await ac(1000,700),z=await d.screenshot({path:C+'/duragan.png'});
  console.log('maske kalktı:',await a.evaluate(()=>!document.querySelector('.gulus').hasAttribute('mask')),'| bitiş = durağan:',x.equals(z));
  await d.evaluate(()=>document.querySelector('.gulus').setAttribute('mask','url(#m)'));
  console.log('maskeli son kare = maskesiz:',z.equals(await d.screenshot()));
  const og=await ac(1200,630);await og.addStyleTag({content:':root{--w:760px!important}'});await og.screenshot({path:S+'/paylasim.png'});
  const f=await b.newPage();
  for(const [n,k,r] of [['favicon-48.png',48,1],['apple-touch-icon.png',180,0]]){
    await f.setViewportSize({width:k,height:k});let s=require('fs').readFileSync(S+'/favicon.svg','utf8');if(!r)s=s.replace(' rx="16"','');
    await f.setContent(`<style>*{margin:0}svg{display:block;width:${k}px}</style>`+s);await f.screenshot({path:S+'/'+n,omitBackground:true});
  }
  await b.close();
})();
