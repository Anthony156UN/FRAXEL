from pathlib import Path
from html import escape
from urllib.parse import quote
out=Path(__file__).resolve().parent
icons={
'chat':'M21 11a9 9 0 0 1-13 8l-5 1 1.4-4A9 9 0 1 1 21 11ZM8 11h.01M12 11h.01M16 11h.01',
'wa':'M21 12a9 9 0 0 1-13 8l-5 1 1.4-4A9 9 0 1 1 21 12ZM8 8q-1 1 1 4t5 4q2 1 3-1l-2-1.3-1 1Q10 13 9.5 10l1-1-1-2z',
'grid':'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
'left':'M15 5l-7 7 7 7','right':'M9 5l7 7-7 7','pause':'M8 6v12M16 6v12','play':'M7 5v14l11-7z',
'screen':'M4 3h16q2 0 2 2v11q0 2-2 2H4q-2 0-2-2V5q0-2 2-2ZM9 21h6M12 18v3',
'case':'M4 7h16q2 0 2 2v9q0 2-2 2H4q-2 0-2-2V9q0-2 2-2ZM8 7V4h8v3M2 12q10 4 20 0M12 12v3',
'book':'M12 6Q6 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14M5 9l4 .5M5 13l4 .5M15 9l4-.5M15 13l4-.5',
'stack':'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
'web':'M4 3h16q2 0 2 2v11q0 2-2 2H4q-2 0-2-2V5q0-2 2-2ZM9 21h6M12 18v3M10 8l-3 3 3 3M14 8l3 3-3 3',
'qr':'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h3v3h-3v4M21 14v2M18 21h3v-2',
'fix':'M21 7a6 6 0 0 1-8 7l-7 7a2 2 0 1 1-3-3l7-7a6 6 0 0 1 8-8l-4 4 3 3z',
'phone':'M7 2h10q2 0 2 2v16q0 2-2 2H7q-2 0-2-2V4q0-2 2-2ZM11 19h2',
'compass':'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0ZM8 16l3-6 6-3-3 6z',
'mail':'M2 5h20v14H2zM2 5l10 8L22 5','plus':'M5 12h14M12 5v14','x':'M5 5l14 14M19 5 5 19','menu':'M3 8h18M3 16h18',
'copy':'M8 8h13v13H8zM5 16H3V3h13v2',
'spark':'M12 0Q14 10 24 12 14 14 12 24 10 14 0 12 10 10 12 0'}
def ic(name):
 return f'<svg class="ico i-{name}" aria-hidden="true" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="{icons[name]}"/></svg>'
def logo():return '<a href="#inicio" class="brand" aria-label="Fraynox, inicio"><img src="favicon.svg" alt="" width="45" height="31">FRAYNOX</a>'
mountain='<svg viewBox="0 0 46 28"><path fill="none" stroke="white" stroke-width="2" d="M2 26 16 4l15 22ZM15 26 30 2l14 24Z"/></svg>'
demos=[
 ('altura','Altura','Web de turismo','Una agencia de viajes presenta sus rutas por los Andes y ayuda a elegir una experiencia según el tipo de viaje.', 'Página web básica','andes.webp'),
 ('carta','Mesa & Sabor','Carta interactiva','Busca platos por nombre, filtra por categoría y consulta los precios desde la mesa.', 'Carta web interactiva','foto-34110265.webp'),
 ('web','Estudio Horizonte','Web empresarial','Un estudio de interiores reúne sus servicios, proyectos y contacto en un solo recorrido.', 'Página web empresarial','foto-7534216.webp'),
 ('catalogo','Tienda Nube','Catálogo digital','Una colección de productos con filtros, fotos, precios y fichas de detalle.', 'Catálogo digital','foto-7960485.webp'),
 ('basica','Taller Aurora','Web básica','Una página con los servicios del taller y un acceso directo para consultas.', 'Página web básica','foto-3747073.webp'),
 ('menu-qr','Mesa & Sabor','Menú con QR','Una carta en PDF que se puede abrir, descargar y compartir con un código QR.', 'Menú digital PDF con QR','foto-4748542.webp')]
services=[
('web','Web básica','Página web básica','Presenta tu negocio, tus horarios y tu ubicación en una sola página y recibe consultas por WhatsApp.',4),
('case','Web empresarial','Página web empresarial','Organiza tus servicios, proyectos y canales de contacto en secciones con la identidad de tu empresa.',2),
('book','Carta interactiva','Carta web interactiva','Tus comensales pueden explorar fotos, filtrar por categorías y consultar los precios de cada plato.',1),
('stack','Catálogo digital','Catálogo digital','Muestra tus productos con fotos, categorías y precios para que tus clientes puedan elegir antes de escribirte.',3),
('qr','Menú con QR','Menú digital PDF con QR','Pon tu carta en cada mesa. Diseñamos el PDF y el código QR que abre el menú desde el celular.',5),
('fix','Mantenimiento','Mantenimiento web','Actualizamos tu contenido y revisamos cómo funciona tu sitio en computadora y celular.',None)]
def demo_url(n):return 'demos/ejemplos/'+demos[n][0]+'.html'
def tab(n):return '<a href="#servicios" data-tab="'+str(n)+'">'+ic(services[n][0])+'<span>'+services[n][1]+'</span></a>'
def front(n):
 brand=[mountain+' ALTURA','Mesa &amp; Sabor','Horizonte','Tienda Nube','Taller Aurora','Mesa &amp; Sabor'][n]
 head=['Explora los<br><em>Andes.</em>','Sabores para<br><em>compartir.</em>','Espacios<br><em>para vivir.</em>','Encuentra tu<br><em>favorito.</em>','Objetos con<br><em>historia.</em>','Nuestra<br><em>carta.</em>'][n]
 cta=['Ver expediciones','Explorar la carta','Ver proyectos','Ver productos','Conoce el taller','Abrir menú'][n]
 nav=['Expediciones &emsp; Nosotros &emsp; Contacto','Carta &emsp; Nosotros &emsp; Ubicación','Estudio &emsp; Proyectos &emsp; Contacto','Colección &emsp; Tienda &emsp; Contacto','Taller &emsp; Servicios &emsp; Contacto','Carta &emsp; Nosotros &emsp; Contacto'][n]
 return f'''<div class="composition pic-{n}"><img src="img/demos/{demos[n][-1]}" alt="" draggable="false" {"fetchpriority='high'" if n==0 else "loading='lazy'"}>
 <div class="artbar"><b>{brand}</b><span>{nav}</span><i></i></div>
 <div class="arttitle">{head}<small>{cta}</small></div><div class="artfoot"><span></span><span></span><span></span></div></div>'''
def scenes():
 return ''.join(f'<a class="piece" href="{demo_url(n)}" aria-label="Abrir demostración de {escape(demos[n][1])}" {"" if not n else "hidden"}><div class="motion" aria-hidden="true"><div class="pane back"></div><div class="pane middle"></div><div class="monitor"><div class="bar"><div></div><span></span><i></i></div><div class="desktop">{front(n)}</div></div><div class="handset"><div class="glass"><div class="notch"></div>{front(n)}<i class="swipe"></i></div></div></div></a>' for n in range(3))
def kicker(title):return '<p class="kicker">'+ic('spark')+title+'</p>'
def quote_link(service='',title='Cotizar proyecto',mode='',custom='secondary'):
 return '<a href="#contacto" class="btn '+custom+'" data-service="'+service+'" data-mode="'+mode+'">'+title+'</a>'
def info(n):
 icon,short,name,txt,idx=services[n]
 return f'''<article data-service-card="{n}"><h3>{name}</h3><p>{txt}</p><div class="row">{quote_link(name,"Cotizar servicio",custom="primary small")}{f'<a href="{demo_url(idx)}" class="textlink">Ver ejemplo</a>' if idx!=None else ''}</div></article>'''
def project(n):
 code,name,service,desc,option,_=demos[n]
 return f'''<article class="work"><div class="mini" aria-hidden="true">{front(n)}</div><div class="desc"><span class="micro">{service}</span><h3>{escape(name)}</h3><p>{desc}</p><div class="row"><a class="btn primary small" href="{demo_url(n)}">Abrir demo</a>{quote_link(option,"Quiero algo similar",custom="textlink")}</div></div></article>'''
def question(title,txt):return f'<details><summary>{title}{ic("plus")}</summary><p>{txt}</p></details>'
WA='https://wa.me/51902707751?text='+quote('Hola, FRAYNOX. Quisiera cotizar un proyecto para mi negocio.')
mail='anthonylayme201@gmail.com'
primary=f'<a href="{WA}" target="_blank" rel="noopener noreferrer" class="btn primary fast">{ic("wa")}Cotizar ahora</a>'
html=f'''<!DOCTYPE html>
<html lang="es-PE"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer"><meta name="theme-color" content="#09080d">
<title>FRAYNOX · Diseño y desarrollo web en Perú</title><meta name="description" content="Diseñamos páginas web, cartas y catálogos digitales en Perú. Explora las demos de FRAYNOX y cotiza tu proyecto.">
<link rel="icon" href="favicon.svg"><link rel="preload" as="font" type="font/woff2" href="fonts/dm-sans-latin-wght-normal.woff2" crossorigin><link rel="preload" as="image" href="img/demos/andes.webp">
<link rel="stylesheet" href="css/studio.css"><script defer src="js/studio.js"></script>
</head><body>
<a class="skip" href="#servicios">Saltar a servicios</a>
<header><div class="shell top">{logo()}<nav id="nav" aria-label="Principal"><a href="#inicio">Inicio</a><a href="#servicios">Servicios</a><a href="#portafolio">Proyectos</a><a href="#planes">Planes</a><a href="#estudio">Nosotros</a></nav><div class="top-actions"><a class="talk" href="#contacto">{ic('chat')}Hablemos</a><button id="menu" aria-expanded="false" aria-controls="nav" aria-label="Abrir menú">{ic('menu')}{ic('x')}</button></div></div></header>
<main>
<section id="inicio" aria-label="Inicio"><canvas aria-hidden="true" id="aurora"></canvas><div class="shell intro"><div class="intro-copy">
{kicker("Ideas que nunca duermen")}<h1><span>Tu negocio</span> <span>en otra</span> <strong>dimensión.</strong></h1>
<p class="lead">Diseñamos páginas web, cartas y catálogos digitales que acercan tu negocio a más clientes.</p>
<div class="actions">{primary}<a class="btn secondary" href="#portafolio">{ic('grid')}Ver proyectos</a></div></div>
<div class="exhibit" role="group" aria-label="Demostraciones destacadas"><div class="stage">{scenes()}</div>
<div class="controls js-only"><button aria-label="Proyecto anterior" data-step="-1">{ic("left")}</button>
<div class="dots">{''.join(f'<button data-to="{i}" aria-pressed="{"false" if i else "true"}" aria-label="Mostrar {escape(demos[i][1])}"><span></span></button>' for i in range(3))}</div>
<button aria-label="Proyecto siguiente" data-step="1">{ic("right")}</button>
<button id="motion" aria-label="Pausar animaciones" aria-pressed="false" title="Pausar animaciones">{ic('pause')}{ic('play')}</button></div><span id="playing" class="sr" aria-live="polite"></span></div></div></section>
<section id="servicios" aria-label="Servicios"><div class="strip"><div class="choices shell">{''.join(tab(n) for n in range(6))}</div></div>
<div class="shell band"><div class="svc-head">{kicker('Servicios')}<h2>¿Qué necesita <br>tu negocio?</h2><button id="help" class="linkicon js-only">{ic('compass')}Ayúdame a elegir</button></div>
<div class="services">{''.join(info(n) for n in range(6))}</div></div></section>
<section id="portafolio" class="surface section"><div class="shell">
<div class="split"><div>{kicker('Proyectos')}<h2>Laboratorio <em>FRAYNOX.</em></h2></div><p>Prueba nuestras demos en PC y móvil. Los negocios y sus contenidos son ilustrativos.</p></div>
<div class="filters js-only" role="group" aria-label="Selecciona un proyecto">{''.join(f'<button data-project="{n}" aria-pressed="{"true" if n==0 else "false"}">{demos[n][2]}</button>' for n in range(6))}</div>
<div class="workout"><div class="tools js-only" role="group" aria-label="Formato de vista previa"><button data-format="desktop" aria-pressed="true" aria-label="Vista de computadora">{ic('screen')}PC</button><button data-format="mobile" aria-pressed="false" aria-label="Vista de celular">{ic('phone')}Móvil</button></div>
<div class="live js-only"><div class="viewer" id="viewer"></div></div><div class="projects" aria-live="polite">{''.join(project(n) for n in range(6))}</div></div></div></section>
<section id="planes" class="section shell">
<div class="split"><div>{kicker('Planes')}<h2>Dos formas de empezar.</h2></div><p>Te enviamos el alcance, los plazos y el costo total por escrito antes de comenzar.</p></div>
<div class="plans"><article>{ic('stack')}<h3>Pago único</h3><p>Para un proyecto con una entrega definida.</p><ul><li>Adelanto a cuenta del precio total</li><li>Saldo en la fecha acordada</li><li>Soporte posterior según propuesta</li></ul>{quote_link('',"Cotizar por proyecto","Pago único")}</article>
<article>{ic('web')}<h3>Plan mensual</h3><p>Para quienes necesitan actualizaciones periódicas.</p><ul><li>Pago inicial por diseño y configuración</li><li>Primera cuota al comenzar el plan</li><li>Cambios, plazo y cancelación según contrato</li></ul>{quote_link('',"Consultar plan mensual","Plan mensual","primary")}</article></div>
</section>
<section id="proceso" class="section surface"><div class="shell steps">
<div>{kicker('Nuestro proceso')}<h2>De la idea <em>a la web.</em></h2><div class="phases">
{''.join(f'<article><h3>{title}</h3><p>{txt}</p></article>' for title,txt in [('Definimos el objetivo','Acordamos qué debe poder hacer tu cliente, qué contenidos necesitas y cuánto costará el proyecto.'),('Diseñamos contigo','Revisas una propuesta visual antes de cerrar el diseño para computadora y celular.'),('Damos vida al diseño','Programamos las interacciones y probamos contigo el recorrido de tus visitantes.'),('Publicamos','Con tu aprobación, conectamos el dominio y te explicamos cómo solicitar cambios y soporte.')])}
</div></div><div class="sequence" aria-hidden="true"><div class="sketch"><b></b><b></b><b></b><b></b></div><div class="model">{front(0)}</div><div class="pocket">{front(0)}</div></div></div></section>
<section id="estudio" class="shell section about"><div class="mascot"><img src="assets/mascot/gallito.webp" loading="lazy" alt="Gallito blanco de FRAYNOX con su laptop"></div><div>
{kicker('El estudio')}<h2>Detrás de FRAYNOX.</h2>
<p>Soy Anthony Frank Ochupe Layme. Estudio Desarrollo de Sistemas de Información en Perú y diseño sitios para que cada negocio tenga un espacio propio en internet.</p>
<p>Mis ideas suelen tomar forma de noche. De ahí nació FRAYNOX, una mezcla de Frank, Layme y <i>nox</i>, «noche» en latín.</p><strong class="signature">Frank Layme</strong></div></section>
<section id="preguntas" class="shell section faq"><h2>Preguntas frecuentes.</h2><div>
{question('¿Cuánto cuesta mi web?', 'Depende de las páginas, el contenido, las funciones y el soporte que necesites. Cuéntanos qué hace tu negocio para que preparemos una propuesta.')}
{question('¿El adelanto y el pago inicial son lo mismo?', 'En el pago único, el adelanto se descuenta del total. En un plan mensual, la configuración inicial se cotiza por separado de las mensualidades. Antes de aceptar verás cuánto pagas al comenzar y cuánto en cada cuota.')}
{question('¿Qué incluye el dominio y el alojamiento?', 'El dominio es la dirección de tu web y el alojamiento permite visitarla. La cotización indica si están incluidos, quién los administra y cuánto costarán las renovaciones.')}
{question('¿Qué pasa si cancelo el plan mensual?', 'Antes de contratar acordamos la duración mínima, el aviso de cancelación y qué pasará con el sitio, los archivos y el dominio al finalizar el plan.')}
{question('¿Puedo pedir algo diferente?', 'Sí. Para empresas, restaurantes y proyectos personalizados estudiamos las funciones que necesitas y te explicamos el alcance antes de cotizar.')}
</div></section>
<section id="contacto" class="section surface"><div class="shell reach"><div>{kicker('Contacto')}<h2>Hablemos de<br><em>tu proyecto.</em></h2><p>Escríbenos directamente o prepara tu consulta antes de elegir el canal.</p><div class="row">{primary.replace("Cotizar ahora","WhatsApp")}<a class="btn secondary" target="_blank" rel="noopener noreferrer" id="gmail-direct" href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={mail}">{ic('mail')}Gmail</a></div><a class="mail" id="mail-direct" href="mailto:{mail}">{mail}</a><br>{quote_link('Soporte o renovación','Solicitar soporte o renovación',custom='textlink')}</div>
<form id="quote" class="js-only"><h3>Prepara tu consulta</h3><div class="group"><label>Servicio<select id="service"><option value="">Consulta general</option>{''.join('<option>'+s[2]+'</option>' for s in services)}<option>Proyecto personalizado</option><option>Soporte o renovación</option></select></label>
<label>Modalidad<select id="mode"><option value="">Por definir</option><option>Pago único</option><option>Plan mensual</option></select></label></div>
<label>Sobre tu negocio<textarea id="details" placeholder="Tengo una cafetería y quiero mostrar mi carta…" rows="3" maxlength="550"></textarea></label><button class="btn secondary" type="submit">Preparar consulta</button><p class="note">Podrás editar el mensaje antes de abrir la aplicación y enviarlo.</p></form>
</div></section></main>
<footer class="shell">{logo()}<div><a href="https://www.instagram.com/fraxel156/" target="_blank" rel="noopener noreferrer">Instagram</a><a href="https://www.facebook.com/profile.php?id=61596882193093" target="_blank" rel="noopener noreferrer">Facebook</a><a href="legal/privacidad.html">Privacidad</a></div></footer>
<a href="{WA}" class="floating" aria-label="Consultar por WhatsApp" target="_blank" rel="noopener noreferrer" hidden>{ic('wa')}</a>
<dialog id="guide" aria-labelledby="gt"><div><button class="x" aria-label="Cerrar">{ic('x')}</button>{kicker('Orientación')}<h3 id="gt">Encuentra tu servicio</h3>
<label>¿Qué negocio tienes?<select id="type"><option>Restaurante o cafetería</option><option>Tienda</option><option>Empresa</option><option>Negocio independiente</option></select></label>
<label>¿Qué quieres hacer?<select id="goal"></select></label>
<section aria-live="polite"><h3 id="recommend"></h3><p id="reason"></p><div class="row"><a id="suggestion" class="btn primary small" href="#contacto">Cotizar servicio</a><a class="textlink" id="suggested-demo">Ver demo</a></div></section></div></dialog>
<dialog id="compose" aria-labelledby="ct"><div><button class="x" aria-label="Cerrar">{ic('x')}</button>{kicker('Contacto')}<h3 id="ct">Tu consulta</h3>
<label>Mensaje editable<textarea id="message" rows="6" maxlength="850"></textarea></label>
<p id="send-status" class="note" role="status"></p><div class="row"><a id="send-wa" class="btn small primary" target="_blank" rel="noopener noreferrer">{ic('wa')}WhatsApp</a>
<a id="send-gmail" class="btn small secondary" target="_blank" rel="noopener noreferrer">{ic('mail')}Gmail</a><a class="textlink" id="send-mail">Otro correo</a><button class="linkicon" id="copy">{ic('copy')}Copiar</button></div></div></dialog>
</body></html>'''
(out/'index.html').write_text(html)
