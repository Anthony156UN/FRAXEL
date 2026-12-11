/* FRAXEL V3 — navegación, entrada de contenido y video bajo demanda. */
(()=>{"use strict";
 const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)],root=document.documentElement;
 const reduced=matchMedia("(prefers-reduced-motion: reduce)"),mobile=matchMedia("(max-width:760px)"),compact=matchMedia("(max-width:1100px)");
 const year=$("#year");if(year)year.textContent=String(new Date().getFullYear());
 const menuButton=$(".menu-toggle"),menu=$("#mobile-menu");
 function setMenu(open,restore=false){if(!menuButton||!menu)return;menu.hidden=!open;menuButton.setAttribute("aria-expanded",String(open));menuButton.setAttribute("aria-label",open?"Cerrar menú":"Abrir menú");menuButton.querySelector("use")?.setAttribute("href",open?"#i-close":"#i-menu");if(restore)menuButton.focus()}
 menuButton?.addEventListener("click",()=>setMenu(menu.hidden));
 menu?.addEventListener("click",e=>{const a=e.target.closest("a");if(!a)return;setMenu(false);const target=document.getElementById(a.hash.slice(1));if(target){if(!target.hasAttribute("tabindex"))target.setAttribute("tabindex","-1");target.focus({preventScroll:true})}});
 document.addEventListener("keydown",e=>{if(e.key==="Escape"&&menu&&!menu.hidden)setMenu(false,true)});
 document.addEventListener("click",e=>{if(menu&&!menu.hidden&&!e.target.closest("#mobile-menu,.menu-toggle"))setMenu(false)});
 compact.addEventListener?.("change",()=>setMenu(false));
 // Mark the actual active section (including very tall sections), using one scroll handler.
 const links=all(".main-nav a,.mobile-menu a,.header-cta").filter(a=>a.hash);
 const sections=[...new Set(links.map(a=>a.hash.slice(1)))].map(id=>document.getElementById(id)).filter(Boolean).sort((a,b)=>a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING?-1:1);
 let pending=false;function updateNav(){pending=false;const line=($(".site-header")?.getBoundingClientRect().height||80)+30;let active=sections[0];for(const section of sections){if(section.getBoundingClientRect().top<=line)active=section}if(window.scrollY+window.innerHeight>=document.documentElement.scrollHeight-8)active=sections.find(s=>s.id==="contacto")||active;for(const a of links){const current=a.hash==="#"+active?.id;a.classList.toggle("active",current);if(current)a.setAttribute("aria-current","location");else a.removeAttribute("aria-current")}}
 function schedule(){if(!pending){pending=true;requestAnimationFrame(updateNav)}}
 window.addEventListener("scroll",schedule,{passive:true});window.addEventListener("resize",schedule);window.addEventListener("hashchange",schedule);schedule();
 // Reveal once, never hide text again after scrolling or receiving keyboard focus.
 if(!reduced.matches&&"IntersectionObserver"in window){const items=all(".reveal");const io=new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting){e.target.classList.add("is-visible");io.unobserve(e.target)}}},{threshold:0});root.classList.add("motion-ready");for(const el of items){io.observe(el);el.addEventListener("focusin",()=>{el.classList.add("is-visible");io.unobserve(el)},{once:true})}}
 // No video request until its section is visible. On failure or reduced motion the poster stays.
 const video=$("#anthony-video"),media=$(".about-media");if(video&&media){let observer,visible=false,source="",done=false;
  function stop(reset){video.pause();if(reset){video.removeAttribute("src");video.load();source="";done=false;video.classList.remove("is-playing","is-finished")}}
  function play(){if(!visible||reduced.matches||done)return;const next=mobile.matches?video.dataset.mobile:video.dataset.desktop;if(!next)return;if(source!==next){stop(true);source=next;video.src=next}video.play().then(()=>{if(visible&&!reduced.matches&&source===next&&!video.ended)video.classList.add("is-playing")}).catch(()=>{video.classList.remove("is-playing")})}
  video.addEventListener("ended",()=>{done=true;video.classList.remove("is-playing");video.classList.add("is-finished")});
  video.addEventListener("error",()=>{video.classList.remove("is-playing","is-finished")});
  if("IntersectionObserver"in window){observer=new IntersectionObserver(entries=>{visible=entries.some(e=>e.isIntersecting);if(visible)play();else if(!done)stop(false)},{threshold:0.2});observer.observe(media)}else{visible=true;play()}
  mobile.addEventListener?.("change",()=>{stop(true);play()});
  reduced.addEventListener?.("change",()=>{if(reduced.matches)stop(true);else play()});
 }
 for(const item of all(".faq-item"))item.addEventListener("toggle",()=>{if(item.open)for(const other of all(".faq-item"))if(other!==item)other.open=false});
 // Hide the floating shortcut while either contact section is on screen.
 if("IntersectionObserver"in window){const visibleContacts=new Set();const contactObserver=new IntersectionObserver(entries=>{for(const e of entries){if(e.isIntersecting)visibleContacts.add(e.target);else visibleContacts.delete(e.target)}document.body.classList.toggle("contact-visible",visibleContacts.size>0)},{threshold:0});for(const el of all("#cotizacion,#contacto"))contactObserver.observe(el)}
 const form=$("#quote-form");form?.addEventListener("focusin",()=>document.body.classList.add("quote-focused"));form?.addEventListener("focusout",()=>{requestAnimationFrame(()=>{if(!form.contains(document.activeElement))document.body.classList.remove("quote-focused")})});
})();