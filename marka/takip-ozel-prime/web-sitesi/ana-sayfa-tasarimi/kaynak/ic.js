const Q=(s,k=document)=>[...k.querySelectorAll(s)],nav=$('nav'),ham=$('ham'),gen=matchMedia('(min-width:1021px)'),EM=Q('.em');
const ac=(e,v)=>EM.forEach(x=>{const a=x===e&&v;x.classList.toggle('ac',a);x.firstElementChild.setAttribute('aria-expanded',a)}),men=v=>{nav.classList.toggle('g',v);ham.setAttribute('aria-expanded',v)};
EM.forEach(e=>{e.firstElementChild.onclick=c=>ac(e,gen.matches&&c.detail?true:!e.classList.contains('ac'));e.onmouseenter=()=>gen.matches&&ac(e,true);e.onmouseleave=()=>gen.matches&&ac(e,false)});
ham.onclick=()=>men(!nav.classList.contains('g'));addEventListener('keydown',e=>{if(e.key==='Escape'){ac();men(false)}});
// sayfa geçişi: #/sayfa ; canlı sitede her biri ayrı adres olacak
const PG=Q('.pg'),af=$('af');
const sayfa=h=>{const k=(h||'').replace(/^#\/?/,''),p=PG.find(x=>x.dataset.p===k)||PG[0];PG.forEach(x=>x.hidden=x!==p);const f=p.dataset.form;af.hidden=!f;if(f)$('afb').innerHTML=f;document.title=(p.dataset.p?p.dataset.t+' | ':'')+'Takip Prime';
Q('nav#nav>a').forEach(a=>a.getAttribute('href')==='#/'+k.split('/')[0]&&k?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));EM.forEach(e=>{const b=e.firstElementChild;k&&e.dataset.k.split(' ').includes(k)?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current')});ac();men(false);scrollTo({top:0,behavior:'instant'})};
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#/"]');if(!a)return;e.preventDefault();if(a.dataset.h)$('g-hiz').value=a.dataset.h;const h=a.getAttribute('href');try{history.pushState(null,'',h)}catch(x){}sayfa(h);if(a.dataset.git)$(a.dataset.git).scrollIntoView();if(h==='#/on-kayit'&&a.dataset.h)af.scrollIntoView()});
addEventListener('popstate',()=>sayfa(location.hash));addEventListener('hashchange',()=>sayfa(location.hash));if(location.hash.startsWith('#/'))sayfa(location.hash);
Q('form').forEach(f=>f.onsubmit=e=>{e.preventDefault();const r=f.querySelector('[name=seans]:checked');f.querySelector('output').textContent=(r?r.value+' seansını seçtiniz. ':'')+'Bu bir tasarım örneği, bilgiler gönderilmedi.'});
// yön bulucu
const YB=[['Düzenli çalışamıyor','Koçluk','Haftalık program ve düzenli görüşmeyle başlayalım.','kocluk'],['Belirli bir derste eksiği var','Özel ders','Eksik konudan başlayan birebir ders daha hızlı sonuç verir.','ozel-ders'],['Tek başına motive olamıyor','8 kişilik sınıflar','Benzer seviyede küçük bir grubun temposu iyi gelir.','sinif'],['Çalışıyor ama neti artmıyor','Haftalık takip','Deneme, analiz ve etüt döngüsü sorunun yerini gösterir.','hafta']];
const yb=n=>{Q('button',$('yb')).forEach((b,i)=>b.setAttribute('aria-pressed',i===n));const y=YB[n];$('ybc').innerHTML=`<span>Önerimiz</span><h3>${y[1]}</h3><p>${y[2]}</p><a class="b" href="#/${y[3]}">Sayfaya git</a>`};
$('yb').innerHTML=YB.map(y=>`<button>${y[0]}</button>`).join('');Q('button',$('yb')).forEach((b,i)=>b.onclick=()=>yb(i));yb(0);
// galeri
Q('#flt button').forEach(b=>b.onclick=()=>{Q('#flt button').forEach(x=>x.setAttribute('aria-pressed',x===b));Q('#glr figure').forEach(f=>f.hidden=b.textContent!=='Tümü'&&f.dataset.g!==b.textContent)});
// sınava kalan gün; bitince başvuru kapanır (tarihler sinav.json'dan)
{const g=Math.ceil((new Date('@@BAS@@')-Date.now())/864e5),bit=new Date()>=new Date('@@BITIS@@');$('say').innerHTML=bit?'':g>0?`<div><b>${g} gün</b>sınava kaldı</div>`:'<div><b>Bugün</b>sınav günü</div>';if(bit){Q('.acik').forEach(x=>x.hidden=true);Q('.bitti').forEach(x=>x.hidden=false)}}
// Google haritası; yüklenemeyen yerde alttaki kendi haritamız görünür
{const G='https://maps.google.com/maps?hl=tr&z=16&output=embed&q='+encodeURIComponent('Karat Bakırköy, General Kani Elitez Sokak No:1, Bakırköy');document.addEventListener('securitypolicyviolation',e=>{if(/frame|child|default/.test(e.effectiveDirective))Q('[data-gm] iframe').forEach(x=>x.remove())});
if(navigator.onLine)Q('[data-gm]').forEach(k=>{const f=document.createElement('iframe');f.title='Takip Prime konumu, Google Haritalar';f.loading='lazy';f.referrerPolicy='no-referrer-when-downgrade';f.allowFullscreen=true;f.src=G;k.append(f)})}
