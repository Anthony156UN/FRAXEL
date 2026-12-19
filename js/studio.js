'use strict';
const one=(s,at=document)=>at.querySelector(s),all=(s,at=document)=>Array.from(at.querySelectorAll(s));
const menu=one('#menu'),nav=one('nav'),page=document.body;
function showMenu(open){
 nav.classList.toggle('opened',open);
 menu.setAttribute('aria-expanded',open);menu.setAttribute('aria-label',open?'Cerrar menú':'Abrir menú');
}
menu.onclick=()=>showMenu(!nav.classList.contains('opened'));
document.addEventListener('click',e=>{if(!menu.contains(e.target))showMenu(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('opened')){showMenu(false);menu.focus()}});
document.addEventListener('focusin',e=>{if(!one('header').contains(e.target))showMenu(false)});
const media=matchMedia('(prefers-reduced-motion: reduce)'),motion=one('#motion'),exhibit=one('.exhibit'),stage=one('.stage');
let quiet=media.matches,slide=0,active=-1;
const pieces=all('.piece'),slides=all('[data-to]');
function selectSlide(index){
 slide=(index+pieces.length)%pieces.length;
 pieces.forEach((p,i)=>p.hidden=i!==slide);
 slides.forEach((b,i)=>b.setAttribute('aria-pressed',i===slide));
 one('#playing').textContent=pieces[slide].getAttribute('aria-label');
}
all('[data-step]').forEach(b=>b.onclick=()=>selectSlide(slide+Number(b.dataset.step)));
slides.forEach((b,i)=>b.onclick=()=>selectSlide(i));
exhibit.addEventListener('keydown',e=>{
 const dir=e.key==='ArrowLeft'?-1:e.key==='ArrowRight'?1:0;
 if(dir){e.preventDefault();selectSlide(slide+dir);if(stage.contains(e.target))pieces[slide].focus({preventScroll:true})}
});
let origin=null,blocked=false;
stage.addEventListener('touchstart',e=>{origin=e.touches[0];blocked=false},{passive:true});
stage.addEventListener('touchend',e=>{
 if(!origin)return;
 const t=e.changedTouches[0],dx=t.clientX-origin.clientX,dy=t.clientY-origin.clientY;
 if(Math.abs(dx)>40 && Math.abs(dx)>Math.abs(dy)*1.5){selectSlide(slide+(dx<0?1:-1));blocked=true;setTimeout(()=>blocked=false,400)}
 origin=null;
},{passive:true});
stage.addEventListener('click',e=>{if(blocked)e.preventDefault()});
const setDepth=(x=0,y=0)=>{exhibit.style.setProperty('--x',x);exhibit.style.setProperty('--y',y)};
stage.addEventListener('pointermove',e=>{
 if(quiet||e.pointerType!=='mouse')return;
 const r=stage.getBoundingClientRect();setDepth(2*(e.clientX-r.x)/r.width-1,2*(e.clientY-r.y)/r.height-1);
});
stage.addEventListener('pointerleave',()=>setDepth());
const choices=all('[data-tab]'),serviceCards=all('[data-service-card]');
function switchService(index){
 serviceCards.forEach((panel,i)=>panel.hidden=i!==index);
 choices.forEach((a,i)=>{if(i===index)a.setAttribute('aria-current','true');else a.removeAttribute('aria-current')})
}
switchService(0);
choices.forEach((a,i)=>a.addEventListener('click',e=>{
 e.preventDefault();switchService(i);one('.choices').classList.add('chosen');
 if(location.hash!=='#servicios')history.pushState(null,'','#servicios');
 one('#servicios').scrollIntoView({block:'start'});
}));
const projectButtons=all('[data-project]'), works=all('.work'), formats=all('[data-format]'),viewer=one('#viewer');
let currentProject=0,phone=false,hasPreview=false;
function resizeFrame(){
 const frame=one('iframe',viewer);if(!frame||!viewer.clientWidth)return;
 const width=phone?390:1240,s=viewer.clientWidth/width;
 frame.style.width=width+'px';frame.style.height=Math.ceil(viewer.clientHeight/s)+'px';frame.style.transform='scale('+s+')';
}
function preview(){
 const f=document.createElement('iframe');
 f.tabIndex=-1;f.setAttribute('aria-hidden','true');
 f.title='Vista previa de '+one('h3',works[currentProject]).textContent;
 f.src=one('a',works[currentProject]).getAttribute('href')+'?vista=1';
 f.setAttribute('inert','');f.style.pointerEvents='none';
 viewer.replaceChildren(f);resizeFrame();hasPreview=true;
}
function chooseProject(index,load=true){
 currentProject=index;
 works.forEach((a,i)=>a.hidden=i!==index);
 projectButtons.forEach((btn,i)=>btn.setAttribute('aria-pressed',i===index));
 if(load)preview();
}
chooseProject(0,false);
projectButtons.forEach((b,i)=>b.onclick=()=>chooseProject(i));
formats.forEach((b,i)=>b.onclick=()=>{
 phone=i===1;viewer.classList.toggle('mobile',phone);
 formats.forEach((el,num)=>el.setAttribute('aria-pressed',num===i));resizeFrame();
});
if('ResizeObserver' in window)new ResizeObserver(resizeFrame).observe(viewer);
if('IntersectionObserver' in window){
 const io=new IntersectionObserver(([item])=>{if(item.isIntersecting){if(!hasPreview)preview();io.disconnect()}},{rootMargin:'320px'});io.observe(viewer);
}else preview();
all('.plans article').forEach(a=>a.onpointermove=e=>{
 if(quiet||e.pointerType==='touch')return;const r=a.getBoundingClientRect();
 a.style.setProperty('--px',e.clientX-r.left+'px');a.style.setProperty('--py',e.clientY-r.top+'px')
});
const form=one('#quote'),service=one('#service'),mode=one('#mode'),details=one('#details'),message=one('#message'),compose=one('#compose'),guide=one('#guide');
const mail='anthonylayme201@gmail.com',wa='https://wa.me/51902707751?text=';
function channels(msg){
 const value=encodeURIComponent(msg),subject=encodeURIComponent('Consulta FRAYNOX'+(service.value?' | '+service.value:''));
 return [wa+value,'https://mail.google.com/mail/?view=cm&fs=1&to='+encodeURIComponent(mail)+'&su='+subject+'&body='+value,'mailto:'+mail+'?subject='+subject+'&body='+value];
}
function draft(long){
 return ['Hola, FRAYNOX. Quisiera '+(service.value?'consultar sobre '+service.value:'cotizar un proyecto para mi negocio')+'.',mode.value?'Modalidad: '+mode.value+'.':'',long?details.value.trim():''].filter(Boolean).join('\n');
}
function direct(){
 const [w,g,m]=channels(draft(false));
 all('.reach .fast,.floating').forEach(a=>a.href=w);
 one('#gmail-direct').href=g;one('#mail-direct').href=m;
}
service.onchange=mode.onchange=direct;
const params=new URLSearchParams(location.search),svc=params.get('servicio');
if(Array.from(service.options).some(o=>o.value===svc))service.value=svc;
direct();
function changeSelection(s,m){
 if(s!==undefined)service.value=s;
 if(m!==undefined)mode.value=m;
 direct();
}
all('[data-service]').forEach(a=>a.addEventListener('click',()=>changeSelection(a.dataset.service||undefined,a.dataset.mode||undefined)));
function sync(){
 const links=channels(message.value.trim()||draft(true));
 ['#send-wa','#send-gmail','#send-mail'].forEach((sel,i)=>{
  let a=one(sel);if(message.value.trim()){a.href=links[i];a.removeAttribute('aria-disabled')}else{a.removeAttribute('href');a.setAttribute('aria-disabled','true')}
 });
 one('#send-status').textContent=message.value.trim()?'Abre un canal y confirma el envío allí.':'Escribe un mensaje para continuar.';
}
form.addEventListener('submit',e=>{e.preventDefault();message.value=draft(true);sync();compose.showModal();message.focus();message.setSelectionRange(0,0)});
message.oninput=sync;
one('#copy').onclick=async()=>{
 if(!message.value.trim())return;
 try{await navigator.clipboard.writeText(message.value);one('#send-status').textContent='Mensaje copiado.'}
 catch{message.focus();message.select();one('#send-status').textContent='Mantén pulsado el texto y elige Copiar.'}
};
const type=one('#type'),goal=one('#goal'),suggest=one('#suggestion'),example=one('#suggested-demo');
const needs=[
 [['Mostrar platos con fotos y filtros',2],['Compartir mi carta en PDF',4],['Mostrar horarios, ubicación y contacto',0]],
 [['Presentar y filtrar mis productos',3],['Dar a conocer mi tienda',0]],
 [['Mostrar servicios y proyectos',1],['Crear una página de presentación',0],['Mostrar un catálogo de productos',3]],
 [['Tener una página de presentación',0],['Organizar mis productos',3],['Presentar varios servicios y proyectos',1]]
];
function advise(){
 const card=serviceCards[Number(goal.value)],demo=one('.textlink',card);
 one('#recommend').textContent=one('h3',card).textContent;one('#reason').textContent=one('p',card).textContent;
 example.hidden=!demo;if(demo)example.href=demo.href;
}
function showNeeds(){
 goal.replaceChildren(...[...needs[type.selectedIndex],['Actualizar mi web actual',5]].map(([title,num])=>new Option(title,num)));
 advise();
}
type.onchange=showNeeds;goal.onchange=advise;
one('#help').onclick=()=>{showNeeds();guide.showModal()};
suggest.onclick=()=>{changeSelection(one('#recommend').textContent);guide.close()};
all('dialog').forEach(d=>{
 one('.x',d).onclick=()=>d.close();
 d.addEventListener('click',e=>{if(e.target===d)d.close()});
});
document.documentElement.classList.add('js');
const canvas=one('#aurora'),c=canvas.getContext('2d');
function paint(){
 const dpr=Math.min(window.devicePixelRatio||1,2),w=canvas.clientWidth,h=canvas.clientHeight;
 if(!w||!h||!c)return;
 canvas.width=Math.floor(w*dpr);canvas.height=Math.floor(h*dpr);c.scale(dpr,dpr);
 const narrow=w<=780,sy=narrow?h*.57:h,oy=narrow?h*.435:0;
 let seed=2467;
 function random(){seed=seed*16807%2147483647;return seed/2147483647}
 function light(x,y,r,col){
  const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(1,'#612ce000');c.fillStyle=g;c.fillRect(x-r,y-r,r*2,r*2);
 }
 light(w*(narrow?.52:.728),oy+.55*sy,sy*.63,'#5115f677');
 light(w*.89,oy+.31*sy,sy*.45,'#9431f430');
 light(w*(narrow?.35:.565),oy+.64*sy,sy*.325,'#721bff44');
 c.globalCompositeOperation='lighter';
 for(let i=0;i<(narrow?200:390);i++){
   const x=random(),y=random(),v=random(),alpha=(narrow?.65:Math.min(1,Math.max(.1,3*x-.75)))*random()*.75;
   const X=x*w,Y=y*sy+oy,size=v**4*1.3+.28;
   if(v>.965)light(X,Y,6*size,'#6428ef57');
   c.fillStyle='rgba(196,162,255,'+alpha+')';c.beginPath();c.arc(X,Y,size*.8,0,Math.PI*2);c.fill();
   if(v>.982){c.fillRect(X-.4,Y-3.7,.8,7.4);c.fillRect(X-3.7,Y-.4,7.4,.8)}
 }
 c.save();c.translate(0,oy);
 const g=c.createLinearGradient(0,0,w,0);
 [[0,narrow?'#8e48fc':'#411881'],[.23,narrow?'#894efb':'#361671'],[.45,'#8741fd'],[.57,'#bc77ff'],[.78,'#7130fd'],[.95,'#b36fff'],[1,'#7c2cff']].forEach(([n,col])=>g.addColorStop(n,col));
 function filament(t,alpha,width,f=0){
  c.globalAlpha=alpha;c.lineWidth=width;c.strokeStyle=g;c.beginPath();
  if(!narrow){
    c.moveTo(-.07*w,(.83+t*.072)*sy);
    c.bezierCurveTo(w*.32,(1.16-t*.071)*sy,.38*w,(.81+t*.02)*sy,.62*w,(.686+t*.096+f)*sy);
    c.bezierCurveTo(.79*w,(.60+t*.13+f)*sy,.9*w,(.91-t*.13)*sy,1.11*w,(.04+t*.235)*sy);
  }else{
    c.moveTo(-.07*w,(.57+t*.14)*sy);c.bezierCurveTo(w*.26,(.75+t*.14)*sy,.61*w,(.77-t*.14)*sy,1.1*w,(.26+t*.18)*sy);
  }
  c.stroke()
 }
 for(let i=0;i<45;i++)filament((random()-.5)*1.5,.009,random()*80+2);
 for(let i=0;i<56;i++)filament((i/55-.5)*2,.023+random()*.06,random()*1.2+.3,Math.sin(i*.11)*.012);
 for(let i=0;i<23;i++)filament((random()-.5)*.3,.034,random()*6.7+.5);
 filament(0,.7,1.15);filament(.05,.24,2.7);filament(-.5,.14,1);
 c.restore();c.globalCompositeOperation='source-over';
}
const targets=all('nav a').map(a=>one(a.hash)),floating=one('.floating'),hero=one('#inicio'),contact=one('#contacto'),seq=one('.sequence'),phases=all('.phases article');
const clamp=v=>Math.min(1,Math.max(v,0));
let queued=false;
function scrollUpdate(){
 queued=false;
 const H=innerHeight,view=hero.getBoundingClientRect(),height=view.height;
 let part=targets.reduce((val,t,i)=>t.getBoundingClientRect().top<H*.36?i:val,0);
 if(contact.getBoundingClientRect().top<H*.55)part=-1;
 if(part!==active){
  all('nav a').forEach((a,i)=>{if(i===part)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')});active=part
 }
 page.classList.toggle('away',view.bottom<0);
 floating.hidden=one('.actions').getBoundingClientRect().bottom>72||contact.getBoundingClientRect().top<H;
 if(view.bottom>0){
   const s=quiet?0:clamp(-view.top/height);
   exhibit.style.setProperty('--scroll',s);canvas.style.transform='translateY('+(s*height*.14)+'px)'
 }
 const r=one('.phases').getBoundingClientRect(),mobile=innerWidth<=780;
 const v=quiet?1:clamp(mobile?(H-seq.getBoundingClientRect().top)/(H*.54):(H*.62-r.top)/r.height);
 seq.style.setProperty('--build',clamp((v-.05)*2.4));seq.style.setProperty('--tilt',1-v);seq.style.setProperty('--final',clamp((v-.43)*2.3));
 phases.forEach((a,i)=>a.classList.toggle('active',Math.min(3,Math.floor(v*4))===i))
}
function queue(){if(!queued){queued=true;requestAnimationFrame(scrollUpdate)}}
function setMode(){
 page.classList.toggle('quiet',quiet);setDepth();
 motion.title=quiet?'Activar animaciones':'Pausar animaciones';
 motion.setAttribute('aria-label',motion.title);motion.setAttribute('aria-pressed',quiet);queue()
}
motion.onclick=()=>{quiet=!quiet;setMode()};
media.addEventListener('change',()=>{quiet=media.matches;setMode()});
addEventListener('scroll',queue,{passive:true});
addEventListener('resize',()=>{queue();resizeFrame()});
if('ResizeObserver' in window)new ResizeObserver(paint).observe(canvas);else addEventListener('resize',paint);
paint();setMode();scrollUpdate();document.fonts.ready.then(queue);
