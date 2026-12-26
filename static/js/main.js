const {images:I,titles:T,groups:G,info:INFO,tabs:TABS,videos}=window.DATA;
const [L1,L2]=videos;
const $=s=>document.querySelector(s),el=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e};
function modal(h){dlg.innerHTML='<button class="x" aria-label="Tutup">×</button>'+h;dlg.querySelector('.x').onclick=()=>dlg.close();dlg.open||dlg.showModal()}
const zoom=k=>modal(`<img src="${I[k]}" alt="${T[k]}"><h3>${T[k]}</h3>${['daulat','h1'].includes(k)?`<p><a href="${L1}" target="_blank" rel="noopener">Tonton video ↗</a></p>`:''}${['ph','ig_ph','ngomong','asset','proses'].includes(k)?`<p><a href="${L2}" target="_blank" rel="noopener">Tonton video ↗</a></p>`:''}`);
dlg.onclick=e=>{if(e.target===dlg)dlg.close()};
document.addEventListener('click',e=>{const k=e.target.dataset&&e.target.dataset.z;if(k)zoom(k)});
prof.onclick=()=>modal(`<img src="${I.kartun}" style="max-height:30vh" alt=""><h3>I'm Alif Dwi — Developer, Designer, Content Creator</h3><p>Bergerak di bidang digital kreatif: konten dan desain untuk branding dan media sosial, serta video editing untuk promosi, dokumentasi, dan konten edukasi.</p><h3>Skills</h3><p>Photoshop · Canva · Affinity · Illustrator · CapCut · Alight Motion · Figma UI/UX · Web Dev (Basic)</p><h3>Contact</h3><p><a href="mailto:alifdwinurrahman@gmail.com">alifdwinurrahman@gmail.com</a><br><a href="https://wa.me/6281248043775" target="_blank" rel="noopener">+62 812-4804-3775</a><br>@mindsetcreativee</p>`);
if(document.getElementById('home')){
/* desktop icons: [img,x%,y%,xm%,ym%] */
[['daulat',23,13,13,14],['h1',33,12,37,12],['calon',40,20,62,16],['otel',59,11,86,12],['logo_mondokin',68,8,12,25],['fitur',21,24,36,23],['urusan',28,28,86,24],['cari',26,34,61,28],['creative',47,27,13,37],['ig_creative',39,33,38,35],['halaqah_utama',56,33,85,36],['halaqah_nara',62,22,62,41],['wisuda',54,42,12,48],['isra',44,41,87,48],['haflah',19,44,36,46],['pelantikan',29,44,63,53],['wisudawan',37,47,12,59],['h3',25,55,88,60],['frame',39,53,38,57],['blur1',79,26,13,70],['istifarin',85,28,37,68],['blur2',92,34,63,65],['mata',73,44,87,71],['bingkai',82,48,12,80],['ph',51,57,37,79],['ig_ph',58,56,62,77],['ngomong',65,54,87,81],['asset',75,59,25,89],['proses',86,61,50,88],['videosmile',15,58,75,89],['aiorb',47,66,50,62],['cover',56,67,50,49],['kartun',67,69,0,0]].forEach(([k,x,y,a,b])=>{
 const m=innerWidth<600&&innerHeight>innerWidth;if(m&&!a)return;
 const e=el('button','ic',`<img src="${I[k]}" alt=""><span>${T[k]}</span>`);
 e.style.left=(m?a:x)+'%';e.style.top=(m?b*.93:y*1.1)+'%';
 let d,moved;e.onpointerdown=v=>{d=[v.clientX-e.offsetLeft,v.clientY-e.offsetTop,v.clientX,v.clientY];moved=0;e.setPointerCapture(v.pointerId)};
 e.onpointermove=v=>{if(!d)return;if(Math.hypot(v.clientX-d[2],v.clientY-d[3])>6)moved=1;if(moved){e.style.left=v.clientX-d[0]+'px';e.style.top=v.clientY-d[1]+'px'}};
 e.onpointerup=e.onpointercancel=()=>d=null;e.onclick=()=>moved||zoom(k);home.append(e)});


}
if(document.getElementById('work')){
/* carousel */
let cards=[],pos=0,drag=null,hold=0;
function tab(n){cards.forEach(c=>c.remove());cards=TABS[n][2].map(k=>{const c=el('div','card',`<img src="${I[k]}" alt="${T[k]}">`);c.dataset.k=k;car.append(c);return c});
 [...cols.children].forEach((b,i)=>b.classList.toggle('cur',i==n));
 list.innerHTML=TABS[n][3].map(g=>`<div class="row"><div><h4>${INFO[g][0]}</h4><p>${INFO[g][1]}</p><div class="th">${G[g].map(k=>`<img src="${I[k]}" data-z="${k}" alt="${T[k]}">`).join('')}</div></div></div>`).join('')}
TABS.forEach((t,i)=>{const b=el('button','',`<h3>${t[0]}</h3><p>${t[1]}</p>`);b.onclick=()=>tab(i);cols.append(b)});tab(0);
function frame(){if(!drag&&Date.now()>hold)pos+=.003;const n=cards.length,w=cards[0].offsetWidth;cards.forEach((c,i)=>{let o=((i-pos)%n+n*1.5)%n-n/2;c.style.transform=`translateX(${o*w*1.08}px) translateZ(${Math.min(o*o*26,300)}px) rotateY(${-o*13}deg)`;c.style.visibility=Math.abs(o)>3.6?'hidden':''});requestAnimationFrame(frame)}
car.onpointerdown=e=>{drag={x:e.clientX,p:pos,t:e.target.closest('.card'),m:0};car.setPointerCapture(e.pointerId)};
car.onpointermove=e=>{if(!drag)return;const dx=e.clientX-drag.x;if(Math.abs(dx)>6)drag.m=1;pos=drag.p-dx/cards[0].offsetWidth};
car.onpointerup=()=>{if(drag&&!drag.m&&drag.t)zoom(drag.t.dataset.k);drag=null;hold=Date.now()+2500};car.onpointercancel=()=>drag=null;

frame();
}
if(document.getElementById('tv')){
/* tv */
[['blur1',14,22],['logo_mondokin',31,14],['ig_ph',50,12],['fitur',69,15],['wisudawan',86,24],['otel',9,38],['pelantikan',91,41],['videosmile',12,62],['ig_creative',89,60],['haflah',20,76],['istifarin',40,79],['halaqah_utama',62,80],['cari',82,75]].forEach(([k,x,y],i)=>{const m=el('img','fl');m.src=I[k];m.alt=T[k];m.style.cssText=`left:${x}%;top:${y}%;animation-delay:-${i*.7}s`;m.onclick=()=>show(CH.indexOf(k));tv.append(m)});
const CH=Object.values(G).flat();let ch=-1,timer,boot,turn=0;
function loading(){clearInterval(timer);clearTimeout(boot);auto.textContent='AUTO';ch=-1;scr.innerHTML='<div id="load">Loading...<small>@Mindsetcreativee</small><div id="bar"></div></div>';cap.textContent='Tekan tombol TV untuk ganti channel';boot=setTimeout(()=>show(0),2600)}
function show(n){clearTimeout(boot);ch=(n+CH.length)%CH.length;const k=CH[ch];scr.innerHTML=`<img src="${I[k]}" alt="${T[k]}" data-z="${k}">`;cap.textContent=`CH ${ch+1}/${CH.length} · ${T[k]}`}
function step(d){show(ch<0?0:ch+d);turn+=d*45;k1.style.rotate=k2.style.rotate=turn+'deg'}
prev.onclick=k1.onclick=()=>step(-1);next.onclick=k2.onclick=()=>step(1);pw.onclick=loading;
auto.onclick=()=>{if(auto.textContent=='STOP'){clearInterval(timer);auto.textContent='AUTO'}else{step(1);timer=setInterval(()=>step(1),2000);auto.textContent='STOP'}};
const store={get(){try{return localStorage.saved=='1'}catch{return false}},set(v){try{localStorage.saved=v?'1':'0'}catch{}}};let saved=store.get();
const paint=()=>save.textContent=saved?'✅ Tersimpan':'🔖 Save for later';save.onclick=()=>{saved=!saved;store.set(saved);paint()};paint();

loading();
}
if(document.getElementById('book')){
/* books: x,w,h,bg,text color,title,size,group */
const B=[[69,24,308,'linear-gradient(#f1eee8 35%,#ee2b2b 50%,#ff9ecb 75%)','#e3242b','Flou   ·   MMXXIII AD',13,'foto',"600 'Instrument Sans'"],
[93,23,279,'#f5a8e4','#111','ASSET EDITING',9,'konten'],[117,22,301,'linear-gradient(#5fd0c0 5%,#1e4fd8 6% 55%,#171a6b 56% 78%,#1b1238 79%)','#fff','Proses Desain',10,'konten'],
[140,26,282,'#eef0ee','#0e9f4f','KREATIF',16,'konten'],[167,21,258,'#f4501e','#fff','Daulat Budaya',12,'budaya'],
[189,56,301,'#e6e6e2','#0e9f5a','PONPES',38,'ponpes'],[245,32,279,'#6b4a3c','#d8cfc6','S A N T R I',19,'halaqah'],
[278,32,290,'linear-gradient(#e9e6dc 46%,#f7782a 46%)','#111','HALAQAH 2025',17,'halaqah'],[310,24,333,'#1b2a8c','#fff','MONDOKIN  ·  Pesantren',11,'mondok'],
[336,25,333,'#f3f3f0','#1b2a8c','MONDOKIN  ·  Maps',11,'mondok'],
[386,38,320,'#f6f23a','#111','PORTFOLIO',36,'brand'],[442,22,284,'#3b3b39','#eee','Fotografi  Motion Blur',12,'foto'],
[464,20,267,'#f2ead6','#3a2a16','Istifarin  Editorial',10,'foto'],[484,27,296,'#0f7f78','#eee','AOTELLIGENT',11,'brand'],
[511,30,256,'#efe6cc','#111','Wisuda',14,'foto'],[541,29,280,'linear-gradient(#f28ac8 40%,#eceae4 40%)','#111','Creative Idea',14,'konten'],
[570,23,312,'linear-gradient(#666 21%,#19e63c 21% 80%,#666 80%)','#123','Haflah',15,'ponpes'],[594,22,293,'#5a2a1d','#f0e8e0','Visual Identity',13,'brand'],
[617,27,284,'#e8622c','#3a160a','PELANTIKAN',14,'ponpes'],[645,24,285,'#0c0c0c','#fff','Budaya Nusantara',11,'budaya']];
B.forEach(([x,w,h,bg,c,t,s,g,f],i)=>{const b=el('button','bk',`<span style="top:10px;font-size:${s}px;font-weight:700">${t}</span>`);b.style.cssText=`left:${x}px;width:${w-1}px;height:${h}px;background:${bg};color:${c}`;if(i==10)b.style.cssText+=';rotate:4deg;box-shadow:0 0 0 1px #000';b.setAttribute('aria-label',INFO[g][0]);
 b.onclick=()=>{shelf.querySelectorAll('.cur').forEach(e=>e.classList.remove('cur'));b.classList.add('cur');book_(g);$('#open').scrollIntoView({behavior:'smooth'})};shelf.append(b)});
function book_(g){$('#open').innerHTML=`<h3>${INFO[g][0]}</h3><p>${INFO[g][1]}</p><div class="grid">${G[g].map(k=>`<img src="${I[k]}" data-z="${k}" alt="${T[k]}">`).join('')}</div>`}
function fit(){const s=Math.min(1.4,Math.max(innerWidth/736,.53));shelf.style.zoom=s;const w=$('#wrap');w.scrollLeft=(w.scrollWidth-w.clientWidth)/2}
book_('brand');

onresize=fit;fit();
const s=document.getElementById('open').dataset.slug;if(s)book_(s);
}

menu.onclick=()=>modal(document.getElementById('menu-tpl').innerHTML);
/* typewriter (P03) */
const ty=document.querySelector('[data-type]');
if(ty){const words=JSON.parse(ty.dataset.type);let i=0,n=0,dir=1;
 (function tick(){const s=words[i];n+=dir;ty.textContent=s.slice(0,n)||'\u00a0';let ms=dir>0?70:35;
 if(n>=s.length){dir=-1;ms=1500}else if(n<=0){dir=1;i=(i+1)%words.length}setTimeout(tick,ms)})()}
/* fetch + async/await (P07) */
const wx=document.getElementById('cuaca');
if(wx)(async()=>{try{const r=await fetch(wx.dataset.url);const d=await r.json();if(!r.ok)throw 0;wx.textContent=`Cuaca Yogyakarta: ${d.suhu}°C, angin ${d.angin} km/jam`}catch{wx.textContent='Cuaca sedang tidak tersedia.'}})();
