(()=>{
const root=document.documentElement,$=s=>document.querySelector(s),$$=(s,el=document)=>[...el.querySelectorAll(s)];
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const txt=el=>el?el.textContent.trim():'';
const store=v=>{try{localStorage.setItem('view',v)}catch(e){}};
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const date=s=>{const[y,m,d]=s.split('-').map(Number);return new Date(y,m-1,d).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})};

function read(){
 const link=s=>$(s)?.getAttribute('href');
 return{
  name:txt($('#intro h1')),role:txt($('#intro .role')),headline:txt($('#intro .headline')),lede:txt($('#intro .lede')),
  work:$$('#work li').map(li=>({t:txt(li.querySelector('b')).replace(/\.$/,''),d:txt(li).replace(txt(li.querySelector('b')),'').trim()})),
  patent:{t:txt($('#patent h2')),d:txt($('#patent p')),url:link('#patent a')},
  research:{t:txt($('#research h2')),d:txt($('#research p')),link:txt($('#research a')),url:link('#research a')},
  bus:txt($('#bus p')),off:txt($('#off-hours p')),
  map:$('#places svg'),cities:$$('#places .cities li').map(li=>txt(li.querySelector('b'))),
  experiments:$$('#experiments li').map(li=>({name:txt(li.querySelector('.name')),d:txt(li.querySelector('p')),url:li.querySelector('a').href,art:li.querySelector('img').getAttribute('src')})),
  apps:$$('#apps .apps li').map(li=>({...li.dataset,name:txt(li.querySelector('.name')),blurb:txt(li.querySelector('p')),url:li.querySelector('a').href,icon:li.querySelector('img').getAttribute('src')})),
  store:link('#apps .summary a'),linkedin:link('[data-k=linkedin]'),github:link('[data-k=github]')
 };
}

function build(S){
 const W=2900,H=1800,world=$('#world'),desk=$('#desk');
 const games=S.apps.filter(a=>a.kind==='game'),tools=S.apps.filter(a=>a.kind==='tool');
 const first=S.apps.map(a=>a.released).sort()[0];
 const short=n=>n.split(':')[0];
 const O=[
  {id:'card',doc:'intro',label:'Business card',x:1040,y:760,w:440,h:260,r:-2,lead:1,html:`<span class="role">${esc(S.role)}</span><h1>${esc(S.name)}</h1><div class="hl">${esc(S.headline)}</div><p>${esc(S.lede)}</p>`},
  {id:'notebook',doc:'work',label:'Notebook: engineering leadership',x:1540,y:660,w:440,h:560,r:2,lead:1,cls:'paper',html:`<i class="holes"></i><h2>Engineering leadership</h2>${S.work.map(w=>`<p><b>${esc(w.t)}.</b> ${esc(w.d)}</p>`).join('')}<p><b>${esc(S.patent.t)}.</b></p>`},
  {id:'patent',doc:'patent',label:'Patent US 11,301,538',x:600,y:600,w:360,h:460,r:-3,lead:1,cls:'paper',html:`United States Patent<hr><h2>US 11,301,538 B1</h2>Co-inventor<br>${esc(S.name)}<hr>${esc(S.patent.d)}<br><br><a href="${esc(S.patent.url)}">Read it on Google Patents</a><div class="seal">GRANTED<br>US<br>PATENT</div>`},
  {id:'paper',doc:'research',label:'Research paper',x:1060,y:220,w:340,h:450,r:-3,cls:'paper',html:`<small>Research, Oulu</small><h2>${esc(S.research.link)}</h2>${esc(S.research.t)}.<div class="fig" aria-hidden="true"></div><div class="cols">${esc(S.research.d)}</div><p><a href="${esc(S.research.url)}">Open the paper</a></p>`},
  {id:'map',doc:'places',label:'Map: six places I have called home',x:420,y:1180,w:560,h:400,r:2,html:`<h2>Six places I&rsquo;ve called home</h2>${S.map.outerHTML.replace(/id="map-title"/,'id="d-map-title"').replace(/aria-labelledby="map-title"/,'aria-labelledby="d-map-title"')}<i class="fold"></i>`},
  {id:'contact',doc:'contact',label:'Contact card',x:1520,y:1330,w:340,h:180,r:-3,html:`<i class="pin"></i><h2>Let&rsquo;s talk.</h2><a href="${esc(S.linkedin)}">LinkedIn <span aria-hidden="true">&rarr;</span></a><a href="${esc(S.github)}">GitHub <span aria-hidden="true">&rarr;</span></a>`},
  {id:'ticket',doc:'bus',label:'Bus ticket: New South Wales',x:1040,y:1140,w:330,h:140,r:4,html:`<div class="main">Single journey<b>New South Wales</b><p>${esc(S.bus)}</p></div><div class="stub">A different kind of office</div>`},
  {id:'cassette',doc:'off-hours',label:'Cassette: off hours',x:260,y:720,w:300,h:180,r:-8,html:`<div class="lbl">Off hours: physics, music, audiobooks</div><div class="reels" aria-hidden="true"><i></i><i></i></div>`},
  {id:'exp',doc:'experiments',label:'Side projects: browser experiments',x:1000,y:1400,w:440,h:420,region:1},
  {id:'note',label:'Sticky note: side-project apps',x:2160,y:660,w:210,h:150,r:3,html:`Side projects: ${S.apps.length} iPhone apps since ${date(first)}<small>${games.length} games, ${tools.length} tools</small><a href="${esc(S.store)}">App Store page</a>`},
  {id:'games',doc:'apps',label:`Side projects: games, ${games.length}`,x:2140,y:160,w:700,h:450,region:1},
  {id:'tools',label:`Side projects: tools, ${tools.length}`,x:2400,y:880,w:360,h:450,region:1}
 ];
 const byId=id=>O.find(o=>o.id===id);
 let html='<svg id="lamp" viewBox="0 0 420 300" aria-hidden="true"><defs><radialGradient id="lg"><stop offset="0" stop-color="#fffdf2"/><stop offset="1" stop-color="#f7ecbc"/></radialGradient></defs><path d="M60 70 L250 160" stroke="#b9c7b3" stroke-width="12" stroke-linecap="round"/><circle cx="60" cy="70" r="34" fill="#c9d4c4"/><ellipse cx="290" cy="185" rx="78" ry="60" fill="#c9d4c4" transform="rotate(32 290 185)"/><ellipse cx="300" cy="200" rx="44" ry="32" fill="url(#lg)" transform="rotate(32 300 200)"/></svg>';
 for(const o of O)if(!o.region)html+=`<section class="obj ${o.cls||''}" id="d-${o.id}" tabindex="0" aria-label="${esc(o.label)}" style="left:${o.x}px;top:${o.y}px;width:${o.w}px;min-height:${o.h}px;--r:${o.r}deg">${o.html}</section>`;
 const rnd=(i,s)=>((Math.sin(i*12.9898+s*78.233)*43758.5453)%1+1)%1;
 const pile=(list,o,cols)=>`<p class="label" style="left:${o.x+6}px;top:${o.y-34}px;--r:-2deg">${esc(o.label)}</p>`+list.map((a,i)=>{const c=i%cols,r=Math.floor(i/cols),x=o.x+c*116+(rnd(i,1)-.5)*14,y=o.y+r*148+(rnd(i,2)-.5)*12,rot=((rnd(i,3)-.5)*10).toFixed(1);
  return `<button type="button" class="app" data-i="${S.apps.indexOf(a)}" style="left:${x}px;top:${y}px;--r:${rot}deg" aria-label="${esc(a.name)}, ${esc(a.genre)}"><img src="${esc(a.icon)}" alt="" loading="lazy" width="88" height="88"><span>${esc(short(a.name))}</span></button>`}).join('');
 html+=pile(games,byId('games'),6)+pile(tools,byId('tools'),3);
 const ex=byId('exp');
 html+=`<p class="label" style="left:${ex.x}px;top:${ex.y-34}px;--r:1deg">${esc(ex.label)}</p>`+S.experiments.map((e,i)=>`<a class="frame" href="${esc(e.url)}" style="left:${ex.x+(i%2)*210}px;top:${ex.y+Math.floor(i/2)*210+(i%2)*12}px;--r:${[-3,2,-1,3][i%4]}deg"><img src="${esc(e.art)}" alt="" width="156" height="117"><span>${esc(e.name)}<small>${esc(e.d)}</small></span></a>`).join('');
 world.innerHTML=html;
 O.forEach(o=>{if(!o.region)o.h=Math.max(o.h,document.getElementById('d-'+o.id).offsetHeight)});

 const sel=$('#goto');
 sel.innerHTML='<option value="">Go to&hellip;</option><option value="all">Whole desk</option>'+O.map(o=>`<option value="${o.id}">${esc(o.label)}</option>`).join('');

 const cam={x:0,y:0,z:1};let anim=0,vel=[0,0];
 const vw=()=>desk.clientWidth,vh=()=>desk.clientHeight,fitZ=()=>Math.min(vw()/W,vh()/H);
 const clamp=()=>{cam.z=Math.min(1.8,Math.max(fitZ()*.9,cam.z));const mx=vw()/2/cam.z,my=vh()/2/cam.z;cam.x=Math.min(W-mx+200,Math.max(mx-200,cam.x));cam.y=Math.min(H-my+200,Math.max(my-200,cam.y));if(W*cam.z<vw())cam.x=W/2;if(H*cam.z<vh())cam.y=H/2};
 const mm=$('#mini');mm.innerHTML=O.map(o=>`<i class="${o.lead?'lead':''}" style="left:${o.x/W*100}%;top:${o.y/H*100}%;width:${o.w/W*100}%;height:${o.h/H*100}%"></i>`).join('')+'<b></b>';
 const mb=mm.querySelector('b');
 function draw(){clamp();const tx=vw()/2-cam.x*cam.z,ty=vh()/2-cam.y*cam.z;world.style.transform=`translate(${tx}px,${ty}px) scale(${cam.z})`;
  desk.style.setProperty('--lx',(tx+1300*cam.z)+'px');desk.style.setProperty('--ly',(ty+880*cam.z)+'px');
  const w=vw()/cam.z,h=vh()/cam.z;Object.assign(mb.style,{left:(cam.x-w/2)/W*100+'%',top:(cam.y-h/2)/H*100+'%',width:w/W*100+'%',height:h/H*100+'%'})}
 function goTo(x,y,z,fast){cancelAnimationFrame(anim);vel=[0,0];
  if(reduce||fast){Object.assign(cam,{x,y,z});draw();return}
  const s={...cam},t0=performance.now(),D=650;
  const step=t=>{const k=Math.min(1,(t-t0)/D),e=1-(1-k)**3;cam.x=s.x+(x-s.x)*e;cam.y=s.y+(y-s.y)*e;cam.z=s.z+(z-s.z)*e;draw();if(k<1)anim=requestAnimationFrame(step)};anim=requestAnimationFrame(step)}
 const zFor=o=>Math.min(vw()<600?1.25:.95,Math.max(fitZ(),Math.min((vw()-40)/(o.w+60),(vh()-150)/(o.h+80))));
 function focusObj(id,fast){if(id==='all')return goTo(W/2,H/2,fitZ(),fast);const o=byId(id);if(o)goTo(o.x+o.w/2,o.y+o.h/2+(vw()<600?20:0),zFor(o),fast)}
 function home(){const c=byId('card'),n=byId('notebook'),pt=byId('patent');if(vw()>900)goTo((pt.x+n.x+n.w)/2,(c.y+c.h/2+n.y+n.h/2)/2,Math.min(.85,(vw()-60)/(n.x+n.w-pt.x+80)),true);else{const t=byId('ticket'),z=zFor(c);goTo(c.x+c.w/2,(c.y+t.y+t.h)/2+10,z,true)}}
 mm.addEventListener('click',e=>{const r=mm.getBoundingClientRect();goTo((e.clientX-r.left)/r.width*W,(e.clientY-r.top)/r.height*H,cam.z)});

 const P=new Map();let moved=0,last=0,pinch=null;
 const hint=$('#hint');const hideHint=()=>{if(!hint.isConnected)return;hint.style.opacity=0;setTimeout(()=>hint.remove(),700)};
 desk.addEventListener('pointerdown',e=>{if(e.button)return;cancelAnimationFrame(anim);P.set(e.pointerId,[e.clientX,e.clientY]);moved=0;vel=[0,0];last=performance.now();
  if(P.size===2){const[a,b]=[...P.values()];pinch={d:Math.hypot(a[0]-b[0],a[1]-b[1])||1,z:cam.z}}});
 desk.addEventListener('pointermove',e=>{const p=P.get(e.pointerId);if(!p)return;const dx=e.clientX-p[0],dy=e.clientY-p[1];
  if(P.size===1){moved+=Math.abs(dx)+Math.abs(dy);if(moved>6){if(!desk.hasPointerCapture(e.pointerId))desk.setPointerCapture(e.pointerId);desk.classList.add('grabbing');cam.x-=dx/cam.z;cam.y-=dy/cam.z;const t=performance.now(),dt=Math.max(1,t-last);vel=[Math.max(-2,Math.min(2,dx/dt)),Math.max(-2,Math.min(2,dy/dt))];last=t;draw()}}
  P.set(e.pointerId,[e.clientX,e.clientY]);
  if(P.size===2&&pinch){moved=99;const[a,b]=[...P.values()];zoomAt(pinch.z*Math.hypot(a[0]-b[0],a[1]-b[1])/pinch.d,(a[0]+b[0])/2,(a[1]+b[1])/2)}});
 const up=e=>{P.delete(e.pointerId);if(P.size<2)pinch=null;if(P.size)return;desk.classList.remove('grabbing');if(moved>6)hideHint();
  if(!reduce&&moved>6&&moved<99&&performance.now()-last<80){let[vx,vy]=vel;const glide=()=>{vx*=.93;vy*=.93;cam.x-=vx*16/cam.z;cam.y-=vy*16/cam.z;draw();if(Math.hypot(vx,vy)>.02)anim=requestAnimationFrame(glide)};anim=requestAnimationFrame(glide)}};
 desk.addEventListener('pointerup',up);desk.addEventListener('pointercancel',up);
 desk.addEventListener('click',e=>{if(moved>6){e.preventDefault();e.stopPropagation()}},true);
 function zoomAt(z,sx,sy){const wx=cam.x+(sx-vw()/2)/cam.z,wy=cam.y+(sy-vh()/2)/cam.z;cam.z=Math.min(1.8,Math.max(fitZ()*.9,z));cam.x=wx-(sx-vw()/2)/cam.z;cam.y=wy-(sy-vh()/2)/cam.z;draw()}
 const cl=(v,m)=>Math.max(-m,Math.min(m,v));
 desk.addEventListener('wheel',e=>{e.preventDefault();cancelAnimationFrame(anim);const k=e.deltaMode===1?32:e.deltaMode===2?vh()*.8:1;
  if(e.ctrlKey)zoomAt(cam.z*Math.exp(cl(-e.deltaY*k*.01,.4)),e.clientX,e.clientY);
  else{let dx=e.deltaX*k,dy=e.deltaY*k;if(e.shiftKey&&!dx){dx=dy;dy=0}cam.x+=cl(dx,140)/cam.z;cam.y+=cl(dy,140)/cam.z;draw()}
  hideHint()},{passive:false});
 $('#zin').onclick=()=>goTo(cam.x,cam.y,Math.min(1.8,cam.z*1.3));
 $('#zout').onclick=()=>goTo(cam.x,cam.y,Math.max(fitZ()*.9,cam.z/1.3));
 sel.onchange=()=>{const v=sel.value;if(v){focusObj(v);const el=document.getElementById('d-'+v);if(el)el.focus({preventScroll:true})}sel.value=''};
 addEventListener('keydown',e=>{if(!root.classList.contains('desk')||!sheet.hidden||/SELECT|INPUT|TEXTAREA/.test(e.target.tagName))return;
  const m={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key];if(m){e.preventDefault();goTo(cam.x+m[0]*220/cam.z,cam.y+m[1]*220/cam.z,cam.z)}
  if(e.key==='+'||e.key==='=')$('#zin').click();if(e.key==='-')$('#zout').click()});
 world.addEventListener('focusin',e=>{desk.scrollLeft=desk.scrollTop=0;let el=e.target,x=0,y=0;while(el&&el!==world){x+=el.offsetLeft;y+=el.offsetTop;el=el.offsetParent}if(el!==world)return;
  const w=e.target.offsetWidth,h=e.target.offsetHeight,z=Math.max(cam.z,.8),sx=vw()/2+(x-cam.x)*cam.z,sy=vh()/2+(y-cam.y)*cam.z;
  if(sx<20||sy<70||sx+w*cam.z>vw()-20||sy+h*cam.z>vh()-20)goTo(x+w/2,y+h/2,z)});
 desk.addEventListener('scroll',()=>{desk.scrollLeft=desk.scrollTop=0});
 for(const el of[desk,world])el.addEventListener('scroll',()=>{el.scrollLeft=0;el.scrollTop=0});

 const sheet=$('#sheet'),sin=$('#sheet-in');let opener=null;
 world.addEventListener('click',e=>{const b=e.target.closest('.app');if(!b)return;const a=S.apps[+b.dataset.i];opener=b;
  sin.innerHTML=`<button type="button" class="x" aria-label="Close">&times;</button><img src="${esc(a.icon)}" alt=""><h2 id="sheet-title">${esc(a.name)}</h2><div class="meta">Side project · ${esc(a.genre)} · ${esc(a.price)} · released ${date(a.released)} · ${esc(a.langs)} languages</div><p>${esc(a.blurb)}</p><a class="go" href="${esc(a.url)}">View on the App Store</a>`;
  sheet.hidden=false;sin.querySelector('.x').focus()});
 const close=()=>{sheet.hidden=true;opener?.focus({preventScroll:true})};
 sheet.addEventListener('click',e=>{if(e.target===sheet||e.target.closest('.x'))close()});
 sheet.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key!=='Tab')return;const f=$$('button,a',sheet);if(e.shiftKey&&document.activeElement===f[0]){e.preventDefault();f.at(-1).focus()}else if(!e.shiftKey&&document.activeElement===f.at(-1)){e.preventDefault();f[0].focus()}});

 const docFor=Object.fromEntries(O.filter(o=>o.doc).map(o=>[o.doc,o.id]));
 const alias={projects:'experiments',journey:'places',next:'contact',top:'intro',main:'intro'};
 const route=fast=>{const h=decodeURIComponent(location.hash.slice(1));const id=docFor[alias[h]||h];if(id&&root.classList.contains('desk')){focusObj(id,fast);return true}return false};
 addEventListener('hashchange',()=>route(false));
 addEventListener('resize',()=>root.classList.contains('desk')&&draw());

 const view=$('#view');
 const setView=desk=>{root.classList.toggle('desk',desk);root.classList.toggle('tidy',!desk);
  for(const id of['#desk','#mini','#hint'])if($(id))$(id).hidden=!desk;
  view.setAttribute('aria-pressed',String(!desk));view.textContent=desk?'Tidy up':'Back to the desk';
  if(desk){draw()}else{scrollTo(0,0);$('#doc').focus({preventScroll:true})}};
 view.onclick=()=>{const toDesk=!root.classList.contains('desk');store(toDesk?'desk':'page');setView(toDesk);if(toDesk&&!route(true))home()};

 $('#ui').hidden=false;
 const startDesk=root.classList.contains('desk');
 setView(startDesk);
 if(startDesk&&!route(true))home();
 if(!startDesk)$('#doc').blur();
}

const ready=()=>{
 try{build(read());window.deskReady=true}
 catch(err){root.classList.remove('desk');for(const id of['#ui','#desk','#mini','#hint','#sheet'])$(id)&&($(id).hidden=true);console.error(err)}
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',ready);else ready();
})();
