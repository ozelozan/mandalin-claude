{
const $=i=>document.getElementById(i);
if(new Date()>=new Date('2027-01-11T00:00:00+03:00'))document.querySelectorAll('[data-s]').forEach(a=>a.remove());
if($('sly')){const H=[['1. adım','Haftalık hedef','Öğrenci, haftanın konu ve soru hedefini koçuyla birlikte belirler.'],['2. adım','Haftalık tekrar','Geçen hafta öğrenilen konular kısa tekrarlarla pekiştirilir.'],['3. adım','Haftalık deneme','Öğrenci her hafta denemeye girer ve ne kadar ilerlediğini görür.'],['4. adım','Birebir etüt','Denemede zorlandığı konuları öğretmeniyle birebir çalışır.'],['5. adım','Koçluk görüşmesi','Koçuyla haftayı değerlendirir ve yeni haftanın planını yapar.']];
$('srt').innerHTML=Array(6).fill(['Koçluk','Özel ders','8 kişilik sınıflar','Haftalık deneme','Birebir etüt']).flat().map(x=>`<span>${x}</span>`).join('');
$('tab').innerHTML=H.map((h,i)=>`<button role="tab" id="t${i}"><small>${h[0]}</small>${h[1]}</button>`).join('');
const G=document.querySelectorAll('.gor img'),sec=n=>{H.forEach((h,i)=>{$('t'+i).setAttribute('aria-selected',i===n);G[i].classList.toggle('v',i===n)});$('gb').textContent=H[n][1];$('gm').textContent=H[n][2]};
H.forEach((h,i)=>$('t'+i).onclick=()=>sec(i));sec(0);
const sly=$('sly'),SL=[...sly.querySelectorAll('.sl')],SB=[...$('sec').children];let sn=0,dur=matchMedia('(prefers-reduced-motion:reduce)').matches,ust=false;
const git=n=>{sn=n;SL.forEach((x,i)=>{x.classList.toggle('v',i===n);x.inert=i!==n});SB.forEach((x,i)=>x.setAttribute('aria-pressed',i===n))};
if(new Date()>=new Date(SL[0].dataset.bitis)){SL.shift().remove();SB.shift().remove()}git(location.hash==='#tanitim'?SL.length-2:location.hash==='#koc'?SL.length-1:0);
SB.forEach((x,i)=>x.onclick=()=>{dur=true;git(i)});
sly.onmouseenter=sly.onfocusin=()=>ust=true;sly.onmouseleave=sly.onfocusout=()=>ust=false;setInterval(()=>{if(!dur&&!ust&&!document.hidden)git((sn+1)%SL.length)},8000)}
const Q=(s,k=document)=>[...k.querySelectorAll(s)],nav=$('nav'),ham=$('ham'),gen=matchMedia('(min-width:1021px)'),EM=Q('.em');
const ac=(e,v)=>EM.forEach(x=>{const a=x===e&&v;x.classList.toggle('ac',a);x.firstElementChild.setAttribute('aria-expanded',a)}),men=v=>{nav.classList.toggle('g',v);ham.setAttribute('aria-expanded',v)};
EM.forEach(e=>{e.firstElementChild.onclick=c=>ac(e,gen.matches&&c.detail?true:!e.classList.contains('ac'));e.onmouseenter=()=>gen.matches&&ac(e,true);e.onmouseleave=()=>gen.matches&&ac(e,false)});
ham.onclick=()=>men(!nav.classList.contains('g'));addEventListener('keydown',e=>{if(e.key==='Escape'){ac();men(false)}});
Q('form').forEach(f=>f.onsubmit=e=>{e.preventDefault();const r=f.querySelector('[name=seans]:checked');f.querySelector('output').textContent=(r?r.value+' seansını seçtiniz. ':'')+'Bu bir tasarım örneği, bilgiler gönderilmedi.'});
if($('yb')){const YB=[['Düzenli çalışamıyor','Koçluk','Haftalık bir program ve düzenli koçluk görüşmeleri, öğrencinizin çalışma alışkanlığı kazanmasına yardımcı olur.','/ogrenci-koclugu/'],['Belirli bir derste eksiği var','Özel ders','Birebir ders doğrudan eksik konudan başladığı için öğrenciniz en çok ihtiyaç duyduğu yerde destek alır.','/ozel-ders/'],['Tek başına motive olamıyor','8 kişilik sınıflar','Benzer seviyedeki arkadaşlarıyla küçük bir sınıfta çalışmak, öğrencinizin temposunu yükseltebilir.','/8-kisilik-siniflar/'],['Çalışıyor ama neti artmıyor','Haftalık takip','Her hafta yapılan deneme ve analiz sorunun nereden kaynaklandığını gösterir, etütlerle de o eksik kapatılır.','/haftalik-takip/']];
const yb=n=>{Q('button',$('yb')).forEach((b,i)=>b.setAttribute('aria-pressed',i===n));const y=YB[n];$('ybc').innerHTML=`<span>Önerimiz</span><h3>${y[1]}</h3><p>${y[2]}</p><a class="b" href="${y[3]}">Ayrıntıları inceleyin</a>`};
$('yb').innerHTML=YB.map(y=>`<button>${y[0]}</button>`).join('');Q('button',$('yb')).forEach((b,i)=>b.onclick=()=>yb(i));yb(0)}
Q('#flt button').forEach(b=>b.onclick=()=>{Q('#flt button').forEach(x=>x.setAttribute('aria-pressed',x===b));Q('#glr figure').forEach(f=>f.hidden=b.textContent!=='Tümü'&&f.dataset.g!==b.textContent)});
if($('say')){const g=Math.ceil((new Date('2027-01-09T10:00:00+03:00')-Date.now())/864e5),bit=new Date()>=new Date('2027-01-11T00:00:00+03:00');$('say').innerHTML=bit?'':g>0?`<div><b>${g} gün</b>sınava kaldı</div>`:'<div><b>Bugün</b>sınav günü</div>';if(bit){Q('.acik').forEach(x=>x.hidden=true);Q('.bitti').forEach(x=>x.hidden=false);$('say').closest('section').querySelector('h1+p').textContent='Yeni sınavımızın tarihi belli olduğunda bu sayfada duyuracağız.'}}
{const G='https://maps.google.com/maps?hl=tr&z=16&output=embed&q='+encodeURIComponent('Karat Bakırköy, General Kani Elitez Sokak No:1, Bakırköy');document.addEventListener('securitypolicyviolation',e=>{if(/frame|child|default/.test(e.effectiveDirective))Q('[data-gm] iframe').forEach(x=>x.remove())});
if(navigator.onLine)Q('[data-gm]').forEach(k=>{const f=document.createElement('iframe');f.title='Takip Prime konumu, Google Haritalar';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.allowFullscreen=true;f.src=G;k.append(f)})}

document.documentElement.classList.add('jh');const go=new IntersectionObserver(L=>L.forEach(x=>{if(x.isIntersecting){x.target.classList.add('g');go.unobserve(x.target)}}),{rootMargin:'0px 0px -8%'});document.querySelectorAll('.gz').forEach(x=>go.observe(x));
}
// hizmet sayfasından gelince formda o hizmet seçili olsun
{const h=new URLSearchParams(location.search).get('hizmet'),g=document.getElementById('g-hiz');if(h&&g&&[...g.options].some(o=>o.text===h))g.value=h}