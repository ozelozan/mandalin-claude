// site/ klasörünü yerel sunucuda dener. Kullanım:
//   node denetim.js                                  tüm sayfalar, 3 genişlik: kırık bağlantı, taşma, kod hatası, başlık/açıklama
//   node denetim.js CIKTI 'yol|gen|yuk|ad|seçici' …  ekran görüntüsü (seçici boşsa tam sayfa)
const N='/Users/ozanmini/tools/npm-cache/_npx/f0a362733743bae2/node_modules/playwright-core';
const {chromium}=require(process.env.PW||N),fs=require('fs'),http=require('http'),path=require('path');
const R=path.resolve(__dirname,'../../site'),[S,...I]=process.argv.slice(2);
const T={html:'text/html; charset=utf-8',css:'text/css',js:'text/javascript',webp:'image/webp',svg:'image/svg+xml',png:'image/png'};
const sv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);let f=path.join(R,u);if(u.endsWith('/'))f+='index.html';if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':T[f.split('.').pop()]||'text/plain'});r.end(fs.readFileSync(f))});
sv.listen(0,'127.0.0.1',async()=>{const B='http://127.0.0.1:'+sv.address().port,b=await chromium.launch({executablePath:process.env.HOME+'/tools/chromium/browsers/chromium-1148/chrome-mac/Chromium.app/Contents/MacOS/Chromium'});
const yeni=async(w,h)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.route(/maps\.google|google\.com\/maps/,r=>r.abort());await p.emulateMedia({reducedMotion:'reduce'});return p};
if(S)await Promise.all(I.map(async x=>{const [u,w,h,n,q]=x.split('|'),p=await yeni(+w,+h);await p.goto(B+u);await p.evaluate(()=>document.querySelectorAll('img').forEach(x=>x.loading='eager'));await p.waitForTimeout(900);q?await(await p.$(q)).screenshot({path:`${S}/${n}.png`}):await p.screenshot({path:`${S}/${n}.png`,fullPage:true});await p.close()}));
else{const L=['/'],H=[],ti={},de={};(function g(d,y){for(const x of fs.readdirSync(d,{withFileTypes:true}))if(x.isDirectory()&&x.name!='assets'){if(fs.existsSync(path.join(d,x.name,'index.html')))L.push(y+x.name+'/');g(path.join(d,x.name),y+x.name+'/')}})(R,'/');
await Promise.all([[1440,900],[1040,800],[390,844]].map(async([w,h])=>{const p=await yeni(w,h),say=(...a)=>H.push([w,...a].join(' '));let y='';p.on('pageerror',e=>say(y,'KOD',e.message));p.on('response',r=>{if(r.status()>=400&&r.url().startsWith(B))say(y,r.status(),r.url())});
for(y of [...L,'/404.html']){await p.goto(B+y,{waitUntil:'load'});const o=await p.evaluate(()=>({t:document.title,d:document.querySelector('meta[name=description]')?.content||'',h1:document.querySelectorAll('h1').length,sw:document.documentElement.scrollWidth,alt:document.querySelectorAll('main img:not([alt]),main img[alt=""]').length,x:/hidden>|<em>|\bundefined\b|@@/.test(document.body.innerText),b:[...document.querySelectorAll('a[href^="/"]')].map(a=>a.getAttribute('href'))}));
if(o.sw>w)say(y,'taşma',o.sw);if(o.x)say(y,'kod sızıntısı');if(w!=1440)continue;if(o.h1!=1)say(y,'h1',o.h1);if(o.alt)say(y,'boş alt',o.alt);if(y!='/404.html'){if(ti[o.t]||de[o.d])say(y,'aynı başlık/açıklama');ti[o.t]=de[o.d]=1;if(o.t.length>62||o.d.length<110||o.d.length>162)say(y,'uzunluk',o.t.length,o.d.length)}
for(const u of new Set(o.b)){const f=u.split(/[?#]/)[0],k=u.split('#')[1];if(!L.includes(f))say(y,'kırık',u);else if(k&&!fs.readFileSync(path.join(R,f,'index.html'),'utf8').includes(`id="${k}"`))say(y,'çapa yok',u)}}}));
console.log(L.length,'sayfa. HATA:',H.length?'\n'+H.join('\n'):'yok')}
await b.close();sv.close()});
