(()=>{
const H=document.documentElement,D=document,$=(s,e=D)=>e.querySelector(s),$$=(s,e=D)=>[...e.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const COL=['#ff85b8','#2b46f2','#2ad196','#ff8038','#7a3ff2','#62cbff','#e0126f'],SPR='cubic-bezier(.3,1.7,.5,1)',rnd=(a,b)=>a+Math.random()*(b-a),wait=ms=>new Promise(r=>setTimeout(r,ms));
/* ---- dil: yalnızca adreste taşınır, tarayıcıya kayıt yazılmaz ---- */
const NAMES={en:'English',tr:'Türkçe',de:'Deutsch',zh:'中文',hi:'हिन्दी',es:'Español',fr:'Français',ar:'العربية',pt:'Português',ru:'Русский'};
const docs=$$('[data-d]'),have=docs.length?docs.map(d=>d.dataset.d):['en','tr'],box=$('.lang');let chosen=false;
const carry=l=>$$('a[href]').forEach(a=>{const h=a.getAttribute('href');if(/^(#|[a-z]+:)/i.test(h))return;const [b,f]=h.split('#'),[u,q]=b.split('?'),p=new URLSearchParams(q);p.set('lang',l);a.setAttribute('href',u+'?'+p+(f?'#'+f:''))});
const tr=()=>H.dataset.ui==='tr';
function set(l,save){
  if(!have.includes(l))l=have.includes('en')?'en':have[0];
  const ui=l==='tr'?'tr':'en',k=ui==='tr'?'Tr':'En';H.dataset.ui=ui;H.lang=l;H.dir=l==='ar'?'rtl':'ltr';docs.forEach(d=>d.hidden=d.dataset.d!==l);
  if(H.dataset['title'+k])D.title=H.dataset['title'+k];
  $$('[data-ph-tr]').forEach(e=>{e.placeholder=e.dataset['ph'+k];e.setAttribute('aria-label',e.placeholder)});
  if(box){$$('button',box).forEach(b=>b.setAttribute('aria-pressed',b.value===l));const s=$('select',box);if(s)s.value=l}
  if(save){chosen=true;const u=new URL(location);u.searchParams.set('lang',l);history.replaceState(null,'',u)}
  if(chosen)carry(l);dispatchEvent(new Event('cx-lang'));
}
if(box&&have.length>2){box.innerHTML='<select aria-label="Language">'+have.map(l=>`<option value="${l}">${NAMES[l]||l}</option>`).join('')+'</select>';box.firstChild.onchange=e=>set(e.target.value,true)}
else if(box)$$('button',box).forEach(b=>b.onclick=()=>set(b.value,true));
const q=new URLSearchParams(location.search).get('lang'),norm=v=>(v||'').toLowerCase().split('-')[0];chosen=!!q;set(norm(q)||norm(navigator.language));
/* ---- kaydırma çubuğu: 1'den 7'ye sayı çubukları ---- */
const rods=$('.rods');
if(rods){[1,2,3,4,5,6,7].forEach((n,i)=>rods.insertAdjacentHTML('beforeend',`<i style="--n:${n};--k:${COL[i]}"></i>`));const R=[...rods.children],E=[0,1,3,6,10,15,21,28];let on;
  const f=()=>{on=0;const m=H.scrollHeight-innerHeight,u=m>200?Math.min(1,scrollY/m)*28:0;R.forEach((r,i)=>r.style.transform=`scaleX(${Math.max(0,Math.min(1,(u-E[i])/(i+1)))})`)};addEventListener('scroll',()=>on||(on=requestAnimationFrame(f)),{passive:true});addEventListener('resize',f);f()}
/* ---- parça saçılması ---- */
const SH=['<circle cx="8" cy="8" r="8"/>','<rect width="16" height="16" rx="3"/>','<path d="M8 0l8 16H0z"/>','<rect y="5" width="16" height="6" rx="3"/>'];
function burst(x,y,n=12,far=110){if(calm)return;for(let i=0;i<n;i++){const s=D.createElement('div');s.className='bit';s.innerHTML=`<svg viewBox="0 0 16 16" width="16" height="16" fill="${COL[i%7]}">${SH[i%4]}</svg>`;D.body.append(s);const a=i/n*6.283+rnd(-.3,.3),d=rnd(.5,1)*far;s.animate([{transform:`translate(${x-8}px,${y-8}px) scale(.2)`},{transform:`translate(${x-8+Math.cos(a)*d}px,${y-8+Math.sin(a)*d}px) scale(${rnd(.8,1.7)}) rotate(${rnd(-200,200)}deg)`,offset:.55},{transform:`translate(${x-8+Math.cos(a)*d*1.15}px,${y+40+Math.sin(a)*d*1.15}px) scale(0) rotate(${rnd(-400,400)}deg)`}],{duration:rnd(600,950),easing:'cubic-bezier(.15,.8,.4,1)'}).onfinish=()=>s.remove()}}
const mid=e=>{const b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]};
D.addEventListener('click',e=>{const b=e.target.closest('.btn,.filters button,.lang button,.go,.nim .more button,.tour button');if(b){const p=e.clientX?[e.clientX,e.clientY]:mid(b);burst(...p,b.matches('.btn,.go')?14:8,b.matches('.btn,.go')?120:70)}});
/* ---- sayfa geçişi: tıklanan yerden gidilen sayfanın rengi açılır ---- */
let cover;const clear=()=>{cover?.remove();cover=null};addEventListener('pageshow',e=>{if(e.persisted){clear();$('.enter')?.remove()}});
$('.enter')?.addEventListener('animationend',e=>e.target.remove());
D.addEventListener('click',e=>{const a=e.target.closest('a[href]');if(!a||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||a.target==='_blank'||calm)return;const u=new URL(a.href,location.href);
  if(u.protocol!==location.protocol||u.host!==location.host||(u.pathname===location.pathname&&u.hash))return;e.preventDefault();if(cover)return;
  const host=a.closest('.tile,.app'),here=a.closest('.doc,.legal,.crumb,.links')&&$('.top'),c=[...((host||here||D.body).classList)].find(k=>k.startsWith('c-'))||'c-yellow',[x,y]=e.clientX?[e.clientX,e.clientY]:mid(a),r=Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y));
  cover=D.createElement('div');cover.className='cover '+c;D.body.append(cover);cover.animate([{clipPath:`circle(0px at ${x}px ${y}px)`},{clipPath:`circle(${r+10}px at ${x}px ${y}px)`}],{duration:460,easing:'cubic-bezier(.6,0,.3,1)',fill:'forwards'}).onfinish=()=>{location.href=u.href;setTimeout(clear,4000)}});
/* ---- şekiller ---- */
const N=(e,k)=>+e.getAttribute(k),anim=(T,f)=>new Promise(res=>{let t0;const s=n=>{t0??=n;const u=Math.min(1,(n-t0)/T);const stop=f(u);if(u<1&&stop!==false)requestAnimationFrame(s);else res()};requestAnimationFrame(s)}),pop=(e,d=0,k=[.0,1])=>e.animate([{transform:`scale(${k[0]})`},{transform:`scale(${k[1]})`}],{duration:520,delay:d,easing:SPR,fill:'backwards'});
let audio;const beep=(f,v=.12)=>{audio??=new (window.AudioContext||window.webkitAudioContext)();audio.resume();const o=audio.createOscillator(),g=audio.createGain(),t=audio.currentTime;o.type='triangle';o.frequency.value=f;g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+.28);o.connect(g).connect(audio.destination);o.start(t);o.stop(t+.3)};
function trace(v,T,ball){const l=$('.hot',v),P=l._p??=l.getAttribute('points').trim().split(/\s+/).map(p=>p.split(',').map(Number)),n=P.length-1,id=v._id=(v._id||0)+1;return anim(T,u=>{if(v._id!==id)return false;const k=Math.min(n-1e-6,u*n),i=Math.floor(k),f=k-i,s=f*f*(3-2*f),q=[P[i][0]+(P[i+1][0]-P[i][0])*s,P[i][1]+(P[i+1][1]-P[i][1])*s];l.setAttribute('points',P.slice(0,i+1).concat([q]).map(p=>p.join(',')).join(' '));if(ball){ball.setAttribute('cx',q[0]);ball.setAttribute('cy',q[1])}})}
const FIG={
 hanoi:v=>trace(v,4200,$('.ball',v)),
 trace:v=>trace(v,$('.hot',v).getAttribute('points').split(' ').length>20?6500:2600),
 async lights(v){const L=$$('.lamp',v),n=7,id=v._id=(v._id||0)+1;L.forEach(l=>l.classList.remove('on'));for(const p of v.dataset.press.split(' ')){await wait(330);if(v._id!==id)return;press(v,+p)}},
 async dice(v,user){const dots=$$('.dot,.ful',v),t=$('text',v),id=v._id=(v._id||0)+1;if(!user){dots.forEach((d,i)=>d.animate([{transform:'translateY(-420px)'},{transform:'none'}],{duration:620,delay:i*28,easing:'cubic-bezier(.3,1.35,.6,1)',fill:'backwards'}));return}
  let a,b;for(let i=0;i<9;i++){a=1+Math.floor(Math.random()*6);b=1+Math.floor(Math.random()*6);t.textContent=`${a} + ${b} = ${a+b}`;await wait(60+i*12);if(v._id!==id)return}
  t.animate([{transform:'scale(1.7)'},{transform:'none'}],{duration:500,easing:SPR});dots.filter(d=>N(d,'cx')===30+(a+b-2)*30).forEach((d,i)=>d.animate([{transform:'none'},{transform:'translateY(-46px) scale(1.25)'},{transform:'none'}],{duration:620,delay:i*55,easing:'ease-in-out'}))},
 rhythm(v,user){const h=$('.hand',v),id=v._id=(v._id||0)+1;let last=-1;return anim(6800,u=>{if(v._id!==id)return false;const k=u*34;h.style.transformBox='view-box';h.style.transformOrigin='180px 180px';h.style.transform=`rotate(${k/34*360}deg)`;const i=Math.floor(k);if(i!==last&&i<34){last=i;$$('.b'+i,v).forEach(d=>{const F=d.classList.contains('dot');d.animate([{transform:'scale(2.3)'},{transform:'none'}],{duration:520,easing:'ease-out'});if(user)beep(F?[262,330,392,523,659,784,880,1047][[1,2,3,5,8,13,21,34].indexOf(i+1)]:131,F?.13:.09)})}})},
 cable(v){const l=$('.hot',v),P=l._p??=l.getAttribute('points').trim().split(/\s+/).map(p=>p.split(',').map(Number)),L=$$('line',v).filter(x=>N(x,'x1')===N(x,'x2')&&N(x,'x1')>70&&N(x,'x1')<570),C=$$('.dot',v);[...L,...C].forEach(e=>e._y??=N(e,e.tagName==='line'?'y1':'cy'));const top=P[0][1],id=v._id=(v._id||0)+1;return anim(2600,u=>{if(v._id!==id)return false;const k=u===1?1:1-Math.exp(-7*u)*Math.cos(20*u),y=q=>top+(q-top)*k;l.setAttribute('points',P.map(p=>p[0]+','+y(p[1])).join(' '));L.forEach(e=>e.setAttribute('y1',y(e._y)));C.forEach(e=>e.setAttribute('cy',y(e._y)))})},
 stack(v){const B=$$('.blk',v),x0=N(B[0],'x');B.forEach((b,i)=>b.animate([{transform:`translate(${x0-N(b,'x')}px,-${260+i*20}px)`},{transform:`translate(${x0-N(b,'x')}px,0)`,offset:.45,easing:'cubic-bezier(.5,0,.2,1)'},{transform:'none'}],{duration:1700,delay:i*110,easing:'cubic-bezier(.3,0,.5,1)',fill:'backwards'}))}
};
function press(v,p){const L=$$('.lamp',v),n=7,r=Math.floor(p/n),c=p%n;[[0,0],[1,0],[-1,0],[0,1],[0,-1]].forEach(([a,b],i)=>{const y=r+a,x=c+b;if(y<0||x<0||y>=n||x>=n)return;const e=L[y*n+x];e.classList.toggle('on');calm||e.animate([{transform:'scale(.2)'},{transform:'none'}],{duration:480,delay:i?50:0,easing:SPR})})}
const see=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){see.unobserve(e.target);calm||FIG[e.target.dataset.fig]?.(e.target)}}),{threshold:.45});
$$('[data-fig]').forEach(v=>{if(!v.dataset.fig)return;setTimeout(()=>see.observe(v),350);const b=v.closest('.touch');
  if(v.dataset.fig==='lights'){v.addEventListener('click',e=>{const l=e.target.closest('.lamp');if(!l)return;v._id=(v._id||0)+1;press(v,$$('.lamp',v).indexOf(l));if(!$('.lamp.on',v)){burst(...mid(v),30,260)}});return}
  b?.addEventListener('click',e=>{if(calm&&v.dataset.fig!=='dice')return;FIG[v.dataset.fig](v,true);burst(...(e.clientX?[e.clientX,e.clientY]:mid(v)),10,90)})});
/* büyük formül: parçalar tek tek gelir */
$$('.eq').forEach(q=>{const W=[...q.childNodes].flatMap(n=>n.nodeType===3?n.data.split(/( )/).filter(Boolean).map(t=>{if(t===' ')return D.createTextNode(' ');const b=D.createElement('b');b.textContent=t;return b}):(()=>{const b=D.createElement('b');b.append(n.cloneNode(true));return [b]})());q.replaceChildren(...W);const go=()=>calm||$$('b',q).forEach((b,i)=>b.animate([{transform:`translateY(${i%2?70:-70}px) rotate(${i%2?25:-25}deg) scale(0)`},{transform:'none'}],{duration:640,delay:i*75,easing:SPR,fill:'backwards'}));setTimeout(go,480);q.style.cursor='pointer';q.addEventListener('click',e=>{go();burst(e.clientX,e.clientY,12,130)})});
/* ---- katalog: satırlar yeni yerine kayar ---- */
const cat=$('[data-cat]');
if(cat){const I=[...cat.children],B=$$('.filters button'),inp=$('.find'),none=$('.none');let g=new URLSearchParams(location.search).get('group')||'all';
  const run=an=>{const old=new Map(I.filter(e=>!e.hidden).map(e=>[e,e.getBoundingClientRect().top])),t=inp.value.trim().toLocaleLowerCase();let n=0;I.forEach(e=>{const ok=(g==='all'||e.dataset.g.split(' ').includes(g))&&(!t||e.dataset.t.includes(t));e.hidden=!ok;n+=ok});B.forEach(b=>b.setAttribute('aria-pressed',b.value===g));none.hidden=n>0;
    if(an&&!calm){let k=0;I.filter(e=>!e.hidden).forEach(e=>{const y=e.getBoundingClientRect().top;if(y>innerHeight+200)return;const o=old.get(e);e.animate(o!=null?[{transform:`translateY(${Math.min(o,innerHeight)-y}px)`},{transform:'none'}]:[{transform:'translateX(90px) scale(.9)',opacity:0},{transform:'none',opacity:1}],{duration:560,delay:k++*22,easing:'cubic-bezier(.3,1.25,.5,1)',fill:'backwards'})})}};
  B.forEach(b=>b.onclick=()=>{g=b.value;run(true)});inp.oninput=()=>run(true);run()}
/* ---- 13 çubuk: 1–3 al, sonuncuyu alan kazanır ---- */
const nim=$('.nim');
if(nim){const M=13,svg=$('svg',nim),say=$('.say',nim),take=$$('.take button',nim),show=$('[data-show]',nim),again=$('[data-again]',nim);
  const T={en:{start:'13 rods. Your move.',you:(a,b)=>`You took ${a}. ${b} left.`,me:(a,b)=>`I took ${a}. ${b} left. Your move.`,win:'You took the last one. You win! Did you see the pattern?',lose:'I took the last one. Try again and leave me 12, 8 or 4.',good:k=>`Groups of four. Take the ${k} left over, and whatever I take, you can finish the four.`,bad:'They fall into perfect fours. Whoever moves now can be beaten.',alt:n=>`${n} rods left`},
  tr:{start:'13 çubuk var. Sıra sende.',you:(a,b)=>`${a} çubuk aldın. ${b} kaldı.`,me:(a,b)=>`Ben ${a} aldım. ${b} kaldı. Sıra sende.`,win:'Sonuncuyu sen aldın. Kazandın! Düzeni fark ettin mi?',lose:'Sonuncuyu ben aldım. Yeniden dene ve bana 12, 8 ya da 4 bırak.',good:k=>`Dörtlü gruplar. Artan ${k} çubuğu al; ben kaç alırsam alayım sen dörde tamamlarsın.`,bad:'Tam dörtlü gruplara ayrılıyor. Şimdi oynayan yenilebilir.',alt:n=>`${n} çubuk kaldı`}};
  const t=()=>T[H.dataset.ui],x=i=>7+i*36,HT=i=>66+((i*37)%5)*11;let left,busy,hint,msg,R=[];
  const draw=()=>{svg.setAttribute('aria-label',t().alt(left));say.textContent=msg();take.forEach((b,i)=>b.disabled=busy||i+1>left);show.disabled=!left||busy;again.hidden=left===M;$$('.hl',svg).forEach(h=>h.remove());if(hint&&left){const r=left%4;for(let k=0;k<(left-r)/4;k++)svg.insertAdjacentHTML('beforeend',`<rect class="hl" x="${x(k*4)-4}" y="2" width="138" height="124" rx="12"/>`);R.forEach((e,i)=>i<left&&i>=left-r&&!calm&&e.animate([{transform:'none'},{transform:'translateY(-14px)'},{transform:'none'}],{duration:500,iterations:3}))}};
  const reset=()=>{left=M;busy=hint=false;msg=()=>t().start;svg.innerHTML=Array.from({length:M},(_,i)=>`<rect class="rod" x="${x(i)}" y="${122-HT(i)}" width="22" height="${HT(i)}" rx="6" fill="${COL[i%7]}"/>`).join('');R=$$('.rod',svg);calm||R.forEach((e,i)=>e.animate([{transform:'translateY(130px) scaleY(.1)'},{transform:'none'}],{duration:520,delay:i*38,easing:SPR,fill:'backwards'}));draw()};
  const drop=(a,me)=>{for(let i=left-1;i>=left-a;i--){const e=R[i];if(calm)e.style.opacity=.12;else e.animate([{transform:'none'},{transform:`translateY(${me?30:-60}px) rotate(${rnd(-20,20)}deg)`,offset:.35},{transform:`translate(${rnd(-60,60)}px,${me?320:-340}px) rotate(${rnd(-260,260)}deg)`,opacity:0}],{duration:780,easing:'cubic-bezier(.4,0,.7,1)',fill:'forwards'})}left-=a};
  take.forEach((b,i)=>b.addEventListener('click',()=>{const a=i+1;hint=false;drop(a);const l=left;if(!l){msg=()=>t().win;draw();burst(...mid(svg),46,Math.min(420,innerWidth*.45));return}msg=()=>t().you(a,l);busy=true;draw();setTimeout(()=>{const m=left%4||1+Math.floor(Math.random()*Math.min(3,left));drop(m,true);const r=left;msg=r?()=>t().me(m,r):()=>t().lose;busy=false;draw()},1050)}));
  show.addEventListener('click',()=>{hint=!hint;const r=left%4;msg=hint?()=>r?t().good(r):t().bad:()=>t().alt(left);draw()});again.addEventListener('click',reset);addEventListener('cx-lang',draw);reset()}
/* ---- at turu: her uğranan kare renklenir ---- */
const tour=$('.tour');
if(tour){const P=JSON.parse(tour.dataset.tour),svg=$('svg',tour),line=$('.path',svg),head=$('.head',svg),cap=$('.cap',tour),sq=$$('.sq',svg);
  const xy=c=>[(c%8)+.5,Math.floor(c/8)+.5],name=c=>'abcdefgh'[c%8]+(8-Math.floor(c/8));let run=0,start=0,done=false;
  const text=()=>{const n=name(P[start]);cap.textContent=done?(tr()?`${n} karesinden başladı, 64 kareyi de boyadı.`:`From ${n}, all 64 squares, once each.`):(tr()?'Bir kareye dokun. At oradan başlasın.':'Tap a square. The knight starts there.')};
  async function go(from,user){const id=++run;start=from;done=false;text();const O=[...P.slice(from),...P.slice(0,from)],r=[...O,O[0]].map(xy);let last=-1;sq.forEach(e=>e.style.fill='');
    const paint=i=>{while(last<i&&last<63){last++;const e=sq[O[last]];e.style.fill=COL[Math.floor(last/64*6.99)];calm||e.animate([{transform:'scale(.35) rotate(-40deg)'},{transform:'none'}],{duration:520,easing:SPR})}};
    const at=u=>{if(run!==id)return false;const k=Math.min(63.9999,u*64),i=Math.floor(k),f=k-i,s=f*f*(3-2*f),a=r[i],b=r[i+1],q=[a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s-Math.sin(Math.PI*f)*(u<1?.32:0)];paint(i);line.setAttribute('d','M'+r.slice(0,i+1).map(p=>p.join(' ')).join('L')+(u===1?'Z':''));head.setAttribute('cx',q[0]);head.setAttribute('cy',q[1])};
    if(calm)at(1);else{if(!user)await wait(500);await anim(9000,at)}if(run!==id)return;done=true;text();if(user)burst(...mid(svg),34,300)}
  svg.addEventListener('click',e=>{const b=svg.getBoundingClientRect(),f=v=>Math.min(7,Math.max(0,Math.floor(v*8)));go(P.indexOf(f((e.clientY-b.top)/b.height)*8+f((e.clientX-b.left)/b.width)),true)});
  $('button',tour).addEventListener('click',()=>go(Math.floor(Math.random()*64),true));addEventListener('cx-lang',text);go(0)}
})();
