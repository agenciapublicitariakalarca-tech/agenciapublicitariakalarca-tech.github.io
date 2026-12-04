#!/usr/bin/env python3
"""Genera una página por servicio de Kalarca en servicios/<slug>/index.html.
Cada página explica el servicio y muestra ejemplos con su código QR: al tocar el QR (o la captura) se abre la muestra.
Corre: python3 servicios.py   (necesita qrencode y las capturas de ../muestras/*/captura.png)"""
import os, re, html, shutil, subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
MUESTRAS = os.path.join(BASE, "..", "muestras")
SITIO = "https://kalarca.com"
WHATSAPP = "573006975454"   # número de Kalarca (lo atiende el asistente); el texto «vi su página» marca el origen
from urllib.parse import quote
WA_ICONO = '<svg viewBox="0 0 32 32" aria-hidden="true" width="26" height="26"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3Zm0 23.6c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6Zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.4 3.4 14.6 14.6 0 0 0 5.6 4.9c2.1.9 2.9 1 3.9.8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.2-.3-.3-.6-.4Z"/></svg>'

def enlace_wa(texto):
    return f"https://wa.me/{WHATSAPP}?text={quote(texto)}"
e = html.escape

CLIENTES = {"chaparral-travel": os.path.join(BASE, "..", "entregas", "clientes", "chaparral-travel"),
            "proex-carnicos": os.path.join(BASE, "..", "..", "proex-carnicos")}   # marcas aliadas reales (no muestras)

PUBLICADAS = os.path.join(BASE, "..", "clientes-publicadas")   # ícono de app de cada marca aliada
MUESTRAS_PUB = os.path.join(BASE, "..", "muestras-publicadas")  # ícono de app de cada muestra

def icono_de(carpeta):
    """Ícono de la app de un ejemplo (marca aliada o muestra)."""
    return os.path.join(PUBLICADAS if carpeta in CLIENTES else MUESTRAS_PUB, carpeta, "icono-192.png")

def m(carpeta):
    if carpeta in CLIENTES:
        return f"{SITIO}/marcas-aliadas/{carpeta}/"
    return f"{SITIO}/muestras/{carpeta}/"

SERVICIOS = [
  {"slug": "menu-qr", "desde": '$150.000', "nombre": "Menú y catálogo QR",
   "gancho": "Tus clientes apuntan la cámara y ven tus productos con fotos y precios.",
   "para": ["Restaurantes y cafeterías", "Panaderías y comidas rápidas", "Tiendas con catálogo", "Talleres y peluquerías con lista de precios"],
   "pasos": [("Nos mandas tu lista", "Productos, precios y fotos; si no tienes fotos, te decimos cómo tomarlas con el celular."),
             ("Lo armamos con tu marca", "Tus colores, tu logo, categorías y botón para pedir por WhatsApp."),
             ("Te entregamos el QR", "Listo para imprimir en las mesas, el mostrador o la vitrina.")],
   "incluye": ["Menú o catálogo por categorías", "Carrito que arma el pedido con el total", "Productos agotados ocultables", "Pedido directo a tu WhatsApp", "Código QR y tarjeta para imprimir", "Cambios de precios del primer mes"],
   "niveles": [("Básico", 150000, "Tu menú con carrito: eligen los productos y te llega el pedido con el total por WhatsApp · lo básico de tu negocio (logo, horario, dirección y WhatsApp) · QR y tarjeta para imprimir", "Como La Sazón de Casa"),
               ("Completo", 250000, "Todo lo del básico + más cosas a tu gusto: fotos y galerías, secciones, redes, mapa y lo que tu negocio necesite · QR con tu logo al centro", "Como Chaparral Travel")],
   "ejemplos": [("PROEX Cárnicos", "Marca aliada · catálogo de carnes tipo libro: pasas las hojas, eliges los cortes y el pedido llega con el total a su WhatsApp.", "proex-carnicos"),
                ("La Sazón de Casa", "Nivel Básico · menú con carrito: toca + y se arma el pedido con el total.", "menu-qr")]},
  {"slug": "pagina-enlaces", "desde": '$95.000', "nombre": "Página de enlaces con QR",
   "gancho": "Un solo link con tu WhatsApp, tus redes, tu ubicación y tus precios. Para la bio y para el mostrador.",
   "para": ["Barberías, salones y uñas", "Emprendimientos que venden por redes", "Panaderías, tiendas y restaurantes", "Profesionales independientes"],
   "pasos": [("Nos mandas tus datos", "Logo, WhatsApp, redes, dirección, horario y, si quieres, algunos precios."),
             ("Te mostramos cómo queda", "Eliges el estilo y los colores; ajustamos lo que pidas."),
             ("Te entregamos link y QR", "El link para tu bio y una tarjeta con el QR para imprimir.")],
   "incluye": ["Botones a WhatsApp, redes y Google Maps", "Horario y precios destacados", "Tu logo y tus colores", "Código QR y tarjeta de 10×15 cm", "Cambios del primer mes"],
   "niveles": [("Básica", 95000, "Botones a WhatsApp, redes y mapa · logo y colores · horario y precios · QR y tarjeta", "Como Panadería El Trigal"),
               ("Completa", 150000, "Todo lo de la básica + secciones con fotos y galerías · reservas por WhatsApp · QR con tu logo al centro", "Como Chaparral Travel")],
   "ejemplos": [("Chaparral Travel", "Nivel Completa · turismo de aventura: planes con galerías, reservas por WhatsApp y QR con su logo.", "chaparral-travel"),
                ("Barbería Filo", "Con agenda: eliges servicio, día y hora.", "enlaces-barberia"),
                ("Panadería El Trigal", "Sencilla y clara, con precios.", "enlaces-panaderia")]},
  {"slug": "pagina-negocio", "desde": '$330.000', "dominio": (60000, 130000), "plan": (330000, 45000, "El servidor de la página y un mantenimiento sencillo", [("Servidor y certificado de seguridad", 15000), ("Mantenimiento: revisar que funcione y cambios pequeños", 30000)]), "nombre": "Página para tu negocio",
   "gancho": "Tu propia dirección en internet: que te encuentren en Google y te escriban.",
   "para": ["Ferreterías y almacenes", "Empresas de servicios", "Talleres y fábricas pequeñas", "Cualquier negocio que quiera verse serio"],
   "pasos": [("Conversamos de tu negocio", "Qué vendes, a quién y qué quieres que hagan los visitantes."),
             ("Diseñamos y escribimos", "Textos claros, tus fotos, tus productos y tus datos."),
             ("Publicamos y te enseñamos", "Lista para Google y para compartir en redes.")],
   "incluye": ["Diseño a la medida, para celular y computador", "Productos o servicios con fotos", "Horario que dice si estás abierto", "Ubicación, reseñas y botón de WhatsApp", "Lista para aparecer en Google"],
   "ejemplos": [("Ferretería La Cumbre", "Precios del día, horario real, ubicación y reseñas.", "pagina-ferreteria")]},
  {"slug": "bot-whatsapp", "desde": '$95.000/mes', "plan": (350000, 95000, "El servidor, el número conectado y un mantenimiento sencillo", [("Servidor y base de datos", 20000), ("Conexión oficial con WhatsApp", 10000), ("Mantenimiento y soporte por chat", 65000)]), "nombre": "Bot de WhatsApp",
   "gancho": "Responde al instante, muestra tu menú, toma el pedido y te lo deja listo para confirmar.",
   "para": ["Domicilios y comidas", "Tiendas con muchos mensajes", "Negocios que atienden de noche", "Quien repite «precio?» todo el día"],
   "pasos": [("Nos cuentas qué te preguntan", "Las 10 preguntas más comunes, tu catálogo, horarios y zonas."),
             ("Armamos la conversación", "Botones, menú, cálculo del total y del domicilio."),
             ("Lo conectamos y lo probamos", "Te enseñamos a verlo funcionando y a ajustar respuestas.")],
   "incluye": ["Respuestas automáticas 24 horas", "Menú con botones", "Toma de pedidos con total y domicilio", "Aviso cuando hay un pedido nuevo", "Ajustes del primer mes"],
   "ejemplos": [("Pizzería Don Leo", "Mira la conversación mientras el bot escribe.", "bot-chat")]},
  {"slug": "asistente-ia", "desde": "$145.000/mes", "plan": (425000, 145000, "El servidor, la IA, el número conectado y un mantenimiento sencillo", [("Servidor y base de datos", 20000), ("Conexión oficial con WhatsApp", 10000), ("Uso de la inteligencia artificial", 25000), ("Mantenimiento y soporte por chat", 90000)]), "nombre": "Asistente con IA",
   "gancho": "Un asistente que entiende lo que tus clientes escriben con sus palabras y les responde como lo harías tú.",
   "para": ["Negocios con muchas preguntas distintas", "Clínicas, academias e inmobiliarias", "Tiendas con catálogos grandes", "Quien quiere atender 24 horas sin contratar"],
   "pasos": [("Nos pasas lo que sabes", "Precios, servicios, horarios, políticas y las preguntas que más te hacen."),
             ("Lo entrenamos con tu negocio", "Responde solo con tu información y te avisa cuando algo necesita a una persona."),
             ("Lo conectamos y lo afinamos", "En WhatsApp o en tu página; revisamos sus respuestas el primer mes.")],
   "incluye": ["Respuestas en lenguaje natural, 24 horas", "Entrenado solo con la información de tu negocio", "Paso a una persona cuando hace falta", "Resumen de lo que más preguntan", "Ajustes del primer mes"],
   "ejemplos": [], "visual": "asistente"},
  {"slug": "dropshippers", "desde": None, "nombre": "Para dropshippers",
   "gancho": "Página de producto que convence y bot que confirma cada pedido antes del despacho.",
   "para": ["Dropshippers de Dropi u otras plataformas", "Tiendas que venden contraentrega", "Quien pierde plata en devoluciones", "Quien vende por anuncios en Meta o TikTok"],
   "pasos": [("Nos dices qué producto vendes", "Fotos, beneficios, precio y ciudades a las que envías."),
             ("Hacemos la página y el bot", "Formulario contraentrega y confirmación por WhatsApp."),
             ("Despachas solo lo confirmado", "Menos devoluciones, direcciones corregidas y un tablero de pedidos.")],
   "incluye": ["Página de un producto con formulario contraentrega", "Bot que confirma, corrige la dirección o detecta cancelaciones", "Tablero de pedidos del día", "Mensajes con tu marca"],
   "ejemplos": [("Página de producto", "Licuadora Brisa: llena el formulario de pedido.", "dropi-producto"),
                ("Bot de confirmación", "Haz de compradora y mira el tablero.", "dropi-confirmacion")]},
  # ── Nuevos (decisión del usuario 2026-12-03: «agrega todo») ──
  {"slug": "resenas-google", "desde": '$45.000', "nombre": "Placa de reseñas para Google",
   "gancho": "Tus clientes acercan el celular o escanean el QR y te dejan 5 estrellas en Google sin buscarte.",
   "para": ["Restaurantes y cafeterías", "Barberías, salones y spas", "Hoteles y turismo", "Cualquier negocio que atienda en persona"],
   "pasos": [("Nos mandas tu logo", "Y el nombre de tu negocio en Google Maps (si no estás, te lo creamos en un paquete)."),
             ("Diseñamos e imprimimos la placa", "Con tu logo, el QR y un chip NFC adentro: se toca con el celular y abre tus reseñas."),
             ("Te la enviamos", "Lista para el mostrador, la caja o la mesa. El envío va aparte.")],
   "incluye": ["Placa con tu logo y colores", "Código QR y chip NFC que abren tus reseñas", "Link directo a «Escribir una reseña»", "Placas adicionales desde $35.000", "Envío a toda Colombia (aparte)"],
   "ejemplos": [], "visual": "resenas"},
  {"slug": "stickers-vinilos", "desde": '$25.000', "nombre": "Stickers y vinilos",
   "gancho": "QR para las mesas, horario en la vitrina y «Pide por WhatsApp» en la puerta: que se vea y se use.",
   "para": ["Restaurantes con menú QR", "Tiendas con vitrina", "Domicilios y emprendimientos", "Carros y motos de trabajo"],
   "pasos": [("Nos dices qué necesitas", "Stickers de QR, horario, letrero, logo o redes, y dónde van."),
             ("Lo diseñamos con tu marca", "Te mostramos cómo queda antes de cortarlo."),
             ("Lo cortamos y te lo enviamos", "Vinilo resistente, listo para pegar. El envío va aparte.")],
   "incluye": ["10 stickers de QR para mesas desde $25.000", "Vinilo de vitrina con horario o redes desde $45.000", "Tu logo y tus colores", "Diseño incluido", "Envío a toda Colombia (aparte)"],
   "ejemplos": [], "visual": "stickers"},
  {"slug": "plan-cambios", "desde": '$30.000/mes', "nombre": "Plan de cambios mensual",
   "gancho": "Cambias precios, productos o fotos cuando quieras: nos escribes y lo actualizamos.",
   "para": ["Menús QR con precios que cambian", "Catálogos con productos nuevos", "Páginas de enlaces con promociones", "Quien no quiere pelear con la tecnología"],
   "pasos": [("Nos escribes por WhatsApp", "«Sube el almuerzo a $18.000», «quita este producto», «pon esta foto»."),
             ("Lo cambiamos", "Sin cobrarte cada cambio por aparte."),
             ("Te avisamos cuando está", "Tu QR sigue siendo el mismo.")],
   "incluye": ["Cambios de precios, productos, fotos y textos", "Promociones de temporada", "El mismo QR de siempre", "Se cancela cuando quieras"],
   "ejemplos": [], "visual": "cambios"},
  {"slug": "publicidad-redes", "desde": '$180.000/mes', "nombre": "Publicidad en Facebook e Instagram",
   "gancho": "Anuncios que llevan a la gente de tu ciudad directo a tu WhatsApp o a tu menú.",
   "para": ["Negocios que quieren más pedidos", "Lanzamientos y promociones", "Emprendimientos que venden por WhatsApp", "Quien ya tiene menú QR o página"],
   "pasos": [("Definimos a quién llegar", "Tu ciudad, el tipo de cliente y cuánto quieres invertir."),
             ("Armamos los anuncios", "Imágenes o videos con tu marca y un botón que abre tu WhatsApp."),
             ("Los cuidamos cada semana", "Ajustamos lo que no funciona y te contamos cuántos te escribieron.")],
   "incluye": ["Creación de la campaña y los anuncios", "Segmentación por ciudad y tipo de cliente", "Botón a tu WhatsApp, menú o página", "Ajustes cada semana", "Resumen mensual de resultados", "Lo que inviertes en anuncios lo pagas tú a Meta (tú decides cuánto)"],
   "ejemplos": [], "visual": "anuncio"},
  {"slug": "logo", "desde": '$100.000', "nombre": "Logo para tu negocio",
   "gancho": "Un logo sencillo y claro que se vea bien en tu letrero, tu menú, tu WhatsApp y tus redes.",
   "para": ["Negocios que empiezan", "Quien tiene un logo borroso o viejo", "Emprendimientos sin marca", "Antes de hacer tu página o tu menú"],
   "pasos": [("Nos cuentas de tu negocio", "Qué vendes, a quién y qué colores te gustan."),
             ("Te mostramos dos propuestas", "Eliges una y la ajustamos una vez."),
             ("Te entregamos los archivos", "Para imprimir, para redes y para tu WhatsApp.")],
   "incluye": ["Dos propuestas de logo", "Una ronda de cambios", "Versión a color y en una tinta", "Archivos PNG y vector (SVG)", "Foto de perfil para WhatsApp y redes"],
   "ejemplos": [], "visual": "logo"},
  {"slug": "dominio-correo", "desde": '$120.000/año', "nombre": "Dominio y correo de tu negocio",
   "gancho": "tunegocio.com y ventas@tunegocio.com: que te vean serio desde el primer correo.",
   "para": ["Negocios que mandan cotizaciones", "Empresas que venden a otras empresas", "Quien ya tiene página", "Quien usa un correo de Gmail personal"],
   "pasos": [("Buscamos tu nombre", "Revisamos qué dominio está libre (.com o .com.co)."),
             ("Lo registramos y configuramos", "El dominio y tu correo con el nombre del negocio."),
             ("Te enseñamos a usarlo", "En el celular y en el computador.")],
   "incluye": ["Dominio .com o .com.co por un año", "Correo con el nombre de tu negocio", "Configuración en tu celular", "Renovación cada año"],
   "ejemplos": [], "visual": "dominio"},
  {"slug": "redes-sociales", "desde": '$350.000/mes', "nombre": "Manejo de redes sociales",
   "gancho": "Publicaciones y reels cada semana para que tu negocio no se vea abandonado.",
   "para": ["Restaurantes y comidas", "Tiendas de ropa y accesorios", "Barberías, salones y uñas", "Turismo y hoteles"],
   "pasos": [("Planeamos el mes", "Qué mostrar: productos, promociones, el día a día del negocio."),
             ("Tú nos mandas fotos y videos", "Del celular está bien; te decimos cómo grabarlos."),
             ("Lo editamos y lo publicamos", "Con tu marca, textos y en los mejores horarios.")],
   "incluye": ["8 publicaciones al mes (4 reels y 4 imágenes)", "Textos y hashtags", "Diseño con tu marca", "Publicación en Facebook e Instagram", "Resumen mensual"],
   "ejemplos": [], "visual": "redes"},
  {"slug": "tienda-online", "desde": '$450.000', "nombre": "Tienda en línea",
   "gancho": "Tu tienda con carrito, pagos en línea y envíos, para vender en toda Colombia.",
   "para": ["Marcas con muchos productos", "Ropa, calzado y accesorios", "Quien quiere cobrar con tarjeta o PSE", "Quien ya vende por WhatsApp y quiere crecer"],
   "pasos": [("Elegimos la plataforma", "Tiendanube o Shopify, según tu negocio y tu presupuesto."),
             ("La montamos con tu marca", "Productos, categorías, pagos y envíos."),
             ("Te enseñamos a manejarla", "Subir productos, ver pedidos y despachar.")],
   "incluye": ["Montaje de la tienda con tu marca", "Hasta 30 productos cargados", "Pagos en línea (tarjeta, PSE, Nequi)", "Configuración de envíos", "La plataforma la pagas tú cada mes (Tiendanube desde $33.900)"],
   "ejemplos": [], "visual": "tienda"},
  {"slug": "diseno-3d", "desde": '$12.000', "nombre": "Diseño e impresión 3D",
   "gancho": "La pieza que ya no se consigue: la diseñamos, la imprimimos y te la enviamos.",
   "para": ["Repuestos de electrodomésticos", "Perillas, tapas, clips y soportes", "Prototipos y piezas a medida", "Llaveros, letreros y regalos con logo"],
   "pasos": [("Nos mandas fotos con medidas", "Con una regla al lado y para qué se usa la pieza."),
             ("La diseñamos y te cotizamos", "Elegimos el material según el uso: PLA, PETG o ABS."),
             ("La imprimimos y la enviamos", "A cualquier ciudad de Colombia.")],
   "incluye": ["Repuestos pequeños desde $25.000", "Piezas resistentes (engranajes, carcasas) desde $45.000", "Llaveros, figuras y letreros con logo desde $12.000", "Diseño a partir de la pieza rota o de fotos", "Envío a toda Colombia"],
   "ejemplos": [("Taller 3D", "Piezas reales que hemos diseñado y formulario para cotizar.", "taller-3d")], "visual": "ficha3d"},
]

# Ya no se venden sueltos (decisión del usuario 2026-12-03): se agregan solos al paquete con 2 o más servicios principales, sin anunciarlos.
# Sus direcciones viejas redirigen a la sección «Arma tu paquete» de la portada.
REGALOS = [
  {"slug": "google-maps", "desde": '$150.000', "nombre": "Tu negocio en Google Maps",
   "gancho": "Que te encuentren cuando buscan «cerca de mí», con fotos, horario y botón de WhatsApp.",
   "para": ["Negocios con local", "Negocios que van a domicilio", "Quien no aparece en Google", "Quien tiene un perfil viejo o sin fotos"],
   "pasos": [("Revisamos si ya existes", "Si tu negocio ya aparece, lo reclamamos; si no, lo creamos."),
             ("Lo dejamos completo", "Categoría, horario, fotos, descripción y botón de WhatsApp."),
             ("Te guiamos en la verificación", "Google le pide al dueño un video o un código; te acompañamos por videollamada.")],
   "incluye": ["Perfil creado o reclamado", "Fotos, horario y descripción", "Botón de llamada y WhatsApp", "Guía para pedir reseñas"],
   "ejemplos": [("Panadería El Trigal", "Toca «Antes» y «Después» para ver la diferencia.", "perfil-maps")], "visual": "maps"},
  {"slug": "whatsapp-business", "desde": '$110.000', "nombre": "WhatsApp Business bien montado",
   "gancho": "Catálogo, mensaje de bienvenida y respuestas rápidas: que tu WhatsApp venda solo.",
   "para": ["Quien vende por WhatsApp", "Emprendimientos que empiezan", "Negocios que escriben lo mismo todo el día", "Quien atiende desde el celular"],
   "pasos": [("Nos mandas productos y precios", "Con fotos; si no tienes, te decimos cómo tomarlas."),
             ("Lo configuramos contigo", "Por videollamada o con una guía paso a paso."),
             ("Te enseñamos a usarlo", "Etiquetas, respuestas rápidas y catálogo.")],
   "incluye": ["Perfil de empresa con horario y dirección", "Catálogo con fotos y precios", "Mensajes de bienvenida y ausencia", "Respuestas rápidas"],
   "ejemplos": [("Lucía Accesorios", "Perfil, catálogo, bienvenida automática y respuestas rápidas.", "whatsapp-business")], "visual": "whatsapp"},
]
PAQUETE_WA = enlace_wa("Hola, vi su página y quiero armar un paquete con los regalos")

def regalo_html():
    """Invitación al armador de paquetes (sin anunciar lo que se incluye: decisión del usuario 2026-12-03)."""
    return '''<section class="regalo"><h2>Arma tu paquete</h2>
<p>¿Necesitas más de un servicio? Elígelos juntos y mira el total al instante.</p>
<a class="regalo-btn" href="../../paquetes/">Armar mi paquete →</a></section>'''

def redireccion(slug):
    return '''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<link rel="canonical" href="https://kalarca.com/"><meta http-equiv="refresh" content="0; url=/paquetes/">
<title>Kalarca · Arma tu paquete</title></head><body><p>Este servicio ahora va dentro de los paquetes. <a href="/paquetes/">Armar mi paquete</a>.</p></body></html>
'''

VISUALES = {
  "maps": '''<div class="fig maps"><div class="mapa"><span class="pin"></span></div><div class="mc"><b>Tu Negocio</b><span class="est">4,8 ★★★★★ <em>(126)</em></span>
<span><i class="ok">Abierto</i> · Cierra a las 7:00 p. m.</span><div class="mb"><span>Cómo llegar</span><span>Llamar</span><span>WhatsApp</span></div></div></div>''',
  "whatsapp": '''<div class="fig wa"><div class="pf malo"><small>ASÍ ESPANTA</small><div class="ft">🙂</div><b>Juan 🔥⚽</b><p>Sin catálogo · sin horario</p></div>
<div class="pf bueno"><small>ASÍ VENDE</small><div class="ft lg">TN</div><b>Tu Negocio</b><p>Catálogo · 24 productos</p></div></div>''',
  "ficha3d": '''<div class="fig ficha"><div class="fc">FICHA DE IMPRESIÓN</div><div><span>Pieza</span><b>Engranaje de licuadora</b></div><div><span>Material</span><b>PETG</b></div>
<div><span>Relleno</span><b>40 %</b></div><div><span>Tiempo de máquina</span><b>2 h 15 min</b></div><div><span>Envío</span><b>A cualquier ciudad</b></div></div>''',
  "asistente": '''<div class="fig ia"><div class="msj yo">Hola, ¿tienen cita para limpieza dental el sábado y cuánto vale?</div>
<div class="msj bot"><small>Asistente · Tu Negocio</small>¡Hola! El sábado tenemos cita a las 9:00 a. m. y a las 11:30 a. m. La limpieza vale lo que aparece en nuestra lista de precios. ¿Te reservo una?</div>
<div class="msj yo">La de las 11:30 porfa</div>
<div class="msj bot"><small>Asistente · Tu Negocio</small>Listo ✅ Quedaste el sábado a las 11:30 a. m. Te enviamos un recordatorio el viernes.</div></div>''',
}

def ficha(titulo, filas):
    return '<div class="fig ficha"><div class="fc">' + e(titulo) + '</div>' + "".join(f'<div><span>{e(a)}</span><b>{e(b)}</b></div>' for a, b in filas) + '</div>'
VISUALES.update({
  "resenas": ficha("PLACA DE RESEÑAS", [("Tamaño", "10 × 10 cm, de pie"), ("Se usa", "Acercar el celular o escanear"), ("Abre", "«Escribir una reseña» en Google"), ("Lleva", "Tu logo + QR + chip NFC")]),
  "stickers": ficha("STICKERS Y VINILOS", [("QR para mesas", "10 stickers desde $25.000"), ("Vitrina", "Horario o redes desde $45.000"), ("Material", "Vinilo resistente"), ("Diseño", "Incluido, con tu marca")]),
  "cambios": ficha("ESTE MES", [("Lunes", "Almuerzo a $18.000 ✓"), ("Miércoles", "Producto nuevo con foto ✓"), ("Viernes", "Promo del fin de semana ✓"), ("Tu QR", "El mismo de siempre")]),
  "anuncio": ficha("TU CAMPAÑA", [("Llega a", "Gente de tu ciudad"), ("Botón", "Escríbenos por WhatsApp"), ("Inversión", "La decides tú"), ("Reporte", "Cuántos te escribieron")]),
  "logo": ficha("TU LOGO", [("Propuestas", "2"), ("Cambios", "1 ronda"), ("Archivos", "PNG + vector SVG"), ("Extra", "Foto de perfil para WhatsApp")]),
  "dominio": ficha("TU DIRECCIÓN", [("Página", "tunegocio.com"), ("Correo", "ventas@tunegocio.com"), ("Dura", "1 año, renovable"), ("Funciona en", "Celular y computador")]),
  "redes": ficha("TU MES EN REDES", [("Reels", "4"), ("Imágenes", "4"), ("Redes", "Facebook + Instagram"), ("Textos", "Incluidos")]),
  "tienda": ficha("TU TIENDA", [("Productos", "Hasta 30 cargados"), ("Pagos", "Tarjeta, PSE, Nequi"), ("Envíos", "Toda Colombia"), ("Plataforma", "Tiendanube o Shopify")]),
})

CSS = open(os.path.join(BASE, "servicios.css")).read() if os.path.exists(os.path.join(BASE, "servicios.css")) else ""


def qr_svg(url):
    s = subprocess.run(["qrencode", "-t", "SVG", "-m", "1", "-l", "M", "-o", "-", url], capture_output=True, text=True, check=True).stdout
    s = s[s.index("<svg"):]
    return re.sub(r'<svg[^>]*?width="[^"]*" height="[^"]*"', lambda x: re.sub(r' (width|height)="[^"]*"', "", x.group(0)), s, count=1)


def contacto(s):
    base = f"Hola, vi su página y me interesa: {s['nombre']}"
    url = e(enlace_wa(base))
    if not (s.get("plan") or s.get("niveles")):
        return f'<a class="boton wa" href="{url}" target="_blank" rel="noopener"><span>Pide el tuyo por WhatsApp<small>Te respondemos al instante y te cotizamos sin compromiso</small></span>{WA_ICONO}</a>'
    return (f'<a class="boton wa" id="pedir" data-base="{e(base)}" data-tel="{WHATSAPP}" href="{url}" target="_blank" rel="noopener">'
            f'<span>Pide el tuyo por WhatsApp<small id="elegido">Elige una opción arriba o escríbenos sin elegir</small></span>{WA_ICONO}</a>'
            + ("" if s.get("plan") else """<script>
document.querySelectorAll('input[name="opcion"]').forEach(function (r) {
  r.addEventListener('change', function () {
    var b = document.getElementById('pedir');
    b.href = 'https://wa.me/' + b.dataset.tel + '?text=' + encodeURIComponent(b.dataset.base + ' · ' + r.value);
    document.getElementById('elegido').textContent = 'Elegiste: ' + r.value + ' · toca para enviarlo';
  });
});
</script>"""))

def flotante(s):
    url = e(enlace_wa(f"Hola, vi su página y me interesa: {s['nombre']}"))
    return f'<a class="wa-flota" href="{url}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_ICONO}</a>'


def pesos(n):
    return "$" + f"{n:,}".replace(",", ".")


def paquete(mes, meses, desc):
    """Mensualidad × meses con descuento, redondeado hacia abajo a $5.000 (regla de precios de Kalarca)."""
    return int(mes * meses * (1 - desc)) // 5000 * 5000


def tarjeta(s, opcion, titulo, precio, detalle, top=False):
    """Opción de un menú de selección: se elige aquí y se pide con el botón de WhatsApp de abajo."""
    return (f'<label class="plan{" top" if top else ""}"><input type="radio" name="opcion" value="{e(opcion)}">'
            f'<small>{e(titulo)}</small><b>{precio}</b><span>{e(detalle)}</span><em class="elegir">Elegir</em></label>')


def niveles(s):
    if not s.get("niveles"):
        return ""
    t = "".join(tarjeta(s, f"nivel {n}", n, f"desde {pesos(p)}", f"{q} · {ej}", top=bool(i)) for i, (n, p, q, ej) in enumerate(s["niveles"]))
    return f'''<section><h2>Elige tu nivel</h2>
  <p class="plan-nota">El precio sube según lo que lleve {"tu menú" if s["slug"] == "menu-qr" else "tu página"}. Te decimos el valor exacto cuando nos cuentes qué necesitas.</p>
  <div class="planes">{t}</div></section>'''


FACTURA_JS = r"""<script>
addEventListener('DOMContentLoaded', function () {
  var f = document.querySelector('.factura'); if (!f) return;
  var m = +f.dataset.montaje, b = document.getElementById('pedir'), base = b && b.href;
  function fmt(n) { return '$' + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); }
  if (b) {
    b.classList.add('bloq'); b.setAttribute('aria-disabled', 'true');
    document.getElementById('elegido').textContent = 'Primero elige una forma de pagar el mantenimiento';
    b.addEventListener('click', function (ev) {
      if (b.classList.contains('bloq')) { ev.preventDefault(); f.classList.add('falta'); f.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    });
  }
  var conDom = !!f.querySelector('input[name="dominio"]');
  function act() {
    var r = f.querySelector('input[name="opcion"]:checked'), d = f.querySelector('input[name="dominio"]:checked');
    if (d) { document.querySelector('#f-dom span').textContent = d.dataset.linea; document.querySelector('#f-dom b').textContent = d.dataset.precio.replace(/<[^>]+>/g, ''); }
    if (!r || (conDom && !d)) { if (b) document.getElementById('elegido').textContent = !r ? 'Primero elige una forma de pagar el mantenimiento' : 'Falta: elige una opción de dominio'; return; }
    var v = +r.dataset.valor, t = m + v;
    f.classList.remove('falta'); f.classList.add('lista');
    document.querySelector('#f-man span').textContent = r.dataset.linea;
    document.querySelector('#f-man b').textContent = fmt(v);
    document.getElementById('f-tot').textContent = fmt(t);
    document.getElementById('f-nota').textContent = r.dataset.nota + (d && d.value === 'necesito dominio' ? ' El dominio se paga aparte cada año.' : '');
    var txt = 'Montaje ' + fmt(m) + ' + mantenimiento ' + r.value + ' ' + fmt(v) + ' · total desde ' + fmt(t);
    if (d) txt += d.value === 'necesito dominio' ? ' + dominio (' + d.dataset.precio.replace(/<[^>]+>/g, '') + ', aparte)' : ' · ' + d.value;
    if (b) {
      b.classList.remove('bloq'); b.removeAttribute('aria-disabled');
      b.href = 'https://wa.me/' + b.dataset.tel + '?text=' + encodeURIComponent(b.dataset.base + ' · ' + txt);
      document.getElementById('elegido').textContent = txt + ' · toca para enviarlo';
    }
  }
  f.addEventListener('change', act); act();
});
</script>"""


def opcion_mant(nombre, titulo, valor, precio, detalle, linea, nota, marcada=False, top=False):
    """Una forma de pagar el mantenimiento (se elige solo una). data-* alimenta la facturita."""
    return (f'<label class="plan{" top" if top else ""}"><input type="radio" name="opcion" value="{e(nombre)}"{" checked" if marcada else ""}'
            f' data-valor="{valor}" data-linea="{e(linea)}" data-nota="{e(nota)}">'
            f'<small>{e(titulo)}</small><b>{precio}</b><span>{e(detalle)}</span><em class="elegir">Elegir</em></label>')


def dominio(s):
    """Solo para servicios con dominio propio: ¿ya lo tiene o necesita uno? (costo estimado por año, aparte)."""
    if not s.get("dominio"):
        return ""
    a, b = s["dominio"]
    rango = f"{pesos(a)} a {pesos(b)}"
    op = lambda nombre, titulo, precio, detalle, linea: (
        f'<label class="plan"><input type="radio" name="dominio" value="{e(nombre)}" data-linea="{e(linea)}" data-precio="{e(precio)}">'
        f'<small>{e(titulo)}</small><b>{precio}</b><span>{e(detalle)}</span><em class="elegir">Elegir</em></label>')
    return (f'\n    <p class="fact-t">+ Dominio (tunegocio.com)</p>\n    <div class="planes dom">'
            + op("sin dominio", "Sin dominio", "$0", "Dirección gratis de Kalarca", "Dominio · sin dominio (dirección gratis)")
            + op("ya tengo dominio", "Ya tengo", "$0", "Lo conectamos", "Dominio · ya lo tiene")
            + op("necesito dominio", "Necesito uno", f"{rango}<i>/año</i>", "Estimado, aparte", "Dominio · estimado por año (aparte)")
            + '</div>')


def desglose_mes(s):
    """¿En qué se va la mensualidad? — pequeño, debajo del botón de WhatsApp."""
    if not s.get("plan"):
        return ""
    _, mes, _, desglose = s["plan"]
    filas = "".join(f'<li><span>{e(n)}</span><b>{pesos(v)}</b></li>' for n, v in desglose)
    return f'''<section class="mes-chico"><h3 class="desg-t">¿En qué se va la mensualidad?</h3>
  <ul class="desglose">{filas}<li class="total"><span>Mensualidad desde</span><b>{pesos(mes)}/mes</b></li></ul>
  <p class="plan-nota peque">Valores aproximados por negocio. Si tu proyecto lleva más cosas, el precio puede subir: te lo decimos antes de empezar.</p></section>'''


def planes(s):
    if not s.get("plan"):
        return ""
    montaje, mes, cubre, desglose = s["plan"]
    assert sum(v for _, v in desglose) == mes, f"el desglose de {s['slug']} no suma la mensualidad"
    p6, p12 = paquete(mes, 6, .10), paquete(mes, 12, .15)
    filas = "".join(f'<li><span>{e(n)}</span><b>{pesos(v)}</b></li>' for n, v in desglose)
    opciones = "".join([
        opcion_mant("mes a mes", "Mes a mes", mes, f"{pesos(mes)}<i>/mes</i>", "Pagas cada mes mientras lo uses",
                    "Mantenimiento · primer mes", f"Después pagas {pesos(mes)} cada mes mientras lo uses."),
        opcion_mant("paquete 6 meses", "6 meses · −10 %", p6, pesos(p6), f"Equivale a ≈ {pesos(p6 // 6 // 1000 * 1000)}/mes",
                    "Mantenimiento · 6 meses (−10 %)", "Cubre 6 meses de mantenimiento; después renuevas o sigues mes a mes."),
        opcion_mant("paquete 12 meses", "12 meses · −15 %", p12, pesos(p12), f"Equivale a ≈ {pesos(p12 // 12 // 1000 * 1000)}/mes · el mejor precio",
                    "Mantenimiento · 12 meses (−15 %)", "Cubre 12 meses de mantenimiento; después renuevas o sigues mes a mes.", top=True)])
    return f'''<section><h2>Montaje y mantenimiento</h2>
  <p class="plan-nota">Son dos pagos distintos. El <b>montaje</b> es el trabajo de dejarlo listo: se paga una sola vez (la mitad al empezar y la mitad al entregar). El <b>mantenimiento</b> es lo que cuesta tenerlo funcionando: {e(cubre[0].lower() + cubre[1:])}. Elige cómo quieres pagarlo y mira tu cuenta abajo.</p>
  <div class="factura" data-montaje="{montaje}">
    <div class="fija"><span class="chk" aria-hidden="true">✓</span><div><small>Incluido · obligatorio · una sola vez</small><b>Montaje</b><span>Lo dejamos listo y te enseñamos a usarlo</span></div><b class="v">{pesos(montaje)}</b></div>
    <p class="fact-t">+ Elige una forma de pagar el mantenimiento</p>
    <div class="planes tres">{opciones}</div>{dominio(s)}
    <ul class="desglose cuenta" aria-live="polite"><li><span>Montaje</span><b>{pesos(montaje)}</b></li><li id="f-man"><span>Mantenimiento · elige una opción</span><b>—</b></li>{'<li id="f-dom"><span>Dominio · elige una opción</span><b>—</b></li>' if s.get("dominio") else ""}<li class="total"><span>Total para empezar desde</span><b id="f-tot">—</b></li></ul>
    <p class="plan-nota peque" id="f-nota">Elige una forma de pagar el mantenimiento para ver el total y poder enviarlo por WhatsApp.</p>
  </div>
</section>''' + FACTURA_JS


def _precio(desde):
    """«$120.000» → 120000; «$95.000/mes» → 95000. None si no hay."""
    if not desde:
        return None
    n = re.sub(r"[^0-9]", "", desde.split("/")[0])
    return int(n) if n else None


def seo_cabeza(s):
    """Título, descripción, canonical, vista previa (WhatsApp/Facebook) y datos estructurados de un servicio.
    Nunca lleva dirección física (decisión del usuario: no ubicarlo)."""
    import json
    url = f"{SITIO}/servicios/{s['slug']}/"
    titulo = f"{s['nombre']} desde {s['desde']} · Kalarca" if s.get("desde") else f"{s['nombre']} · Kalarca"
    ld = {"@context": "https://schema.org", "@type": "Service", "name": s["nombre"], "description": s["gancho"], "url": url,
          "areaServed": {"@type": "Country", "name": "Colombia"},
          "provider": {"@type": "ProfessionalService", "name": "Kalarca · Agencia publicitaria", "url": SITIO + "/",
                       "telephone": "+57 300 697 5454"}}
    precio = _precio(s.get("desde"))
    if precio:
        ld["offers"] = {"@type": "Offer", "priceCurrency": "COP", "price": precio, "url": url,
                        "description": f"Desde {s['desde']}"}
    return (f'<title>{e(titulo)}</title>\n'
            f'<meta name="description" content="{e(s["gancho"])} Para negocios de toda Colombia, 100 % por chat.">\n'
            f'<link rel="canonical" href="{url}">\n<meta name="robots" content="index, follow">\n'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Kalarca"><meta property="og:locale" content="es_CO">\n'
            f'<meta property="og:url" content="{url}"><meta property="og:title" content="{e(titulo)}"><meta property="og:description" content="{e(s["gancho"])}">\n'
            f'<meta property="og:image" content="{SITIO}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n'
            f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')


def sitemap_y_robots():
    """sitemap.xml y robots.txt en la raíz del sitio (se regeneran con cada corrida)."""
    import datetime
    hoy = datetime.date.today().isoformat()
    urls = [(SITIO + "/", "1.0")] + [(f"{SITIO}/servicios/{x['slug']}/", "0.8") for x in SERVICIOS] + [
        (SITIO + "/paquetes/", "0.9"), (SITIO + "/marcas-aliadas/chaparral-travel/", "0.6"), (SITIO + "/marcas-aliadas/proex-carnicos/", "0.6"), (SITIO + "/privacidad/", "0.2")]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{u}</loc><lastmod>{hoy}</lastmod><priority>{pr}</priority></url>\n" for u, pr in urls) + "</urlset>\n"
    open(os.path.join(BASE, "sitemap.xml"), "w").write(xml)
    open(os.path.join(BASE, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITIO}/sitemap.xml\n")


def pagina(s):
    otros = "".join(f'<a href="../{o["slug"]}/">{e(o["nombre"])}</a>' for o in SERVICIOS if o["slug"] != s["slug"])
    if s["ejemplos"]:
        ej = "".join(f'''<article class="ej">
<div class="ejt">{'<span class="sello">Marca aliada</span>' if c in CLIENTES else ''}<div class="app">{f'<img src="{c}-icono.png" alt="Ícono de la app de {e(n)}" width="56" height="56">' if os.path.exists(icono_de(c)) else ''}<b>{e(n)}</b></div><span>{e(d)}</span><a class="qr" href="{m(c)}" target="_blank" rel="noopener" aria-label="Abrir {e(n)}">{f'<img src="{c}-qr.png" alt="Código QR de {e(n)} con su logo">' if c in CLIENTES else qr_svg(m(c))}</a>
<small>Toca el código (o escanéalo desde otro celular) para abrir {'su página' if c in CLIENTES else 'la muestra'}</small></div></article>''' for n, d, c in s["ejemplos"])
        ejemplos = f'<section><h2>Pruébalo</h2><div class="ejs">{ej}</div></section>'
    else:
        ejemplos = f'<section><h2>Así se ve</h2>{VISUALES[s["visual"]]}</section>'
    pasos = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in s["pasos"])
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{seo_cabeza(s)}
<link rel="icon" href="../../favicon.png">\n<link rel="manifest" href="../../manifest.webmanifest">\n<link rel="apple-touch-icon" href="../../apple-touch-icon.png">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="Kalarca">\n<script src="../../como-app.js" data-nombre="Kalarca" data-color="#2f8f5b" data-sw="../../sw.js" defer></script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Instrument+Sans:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap">
<link rel="stylesheet" href="../servicios.css">
</head><body>
<main class="hoja">
  <a class="marca" href="../../"><img src="../../kalarca.svg" alt=""><span>kalarca</span></a>
  <header><small class="eti">SERVICIO</small><h1>{e(s["nombre"])}</h1><p class="gancho">{e(s["gancho"])}</p>
    <div class="datos">{f'<span class="desde">Desde {e(s["desde"])}</span>' if s.get("desde") else '<span class="desde">Pregunta tu precio</span>'}<span>Toda Colombia</span><span>A distancia</span>{"" if "/" in (s.get("desde") or "") else "<span>Listo de un día para otro, según lo que lleve</span>"}</div>
    <p class="intriga">{"El precio final depende de lo que necesites. " if s.get("desde") else ""}Pregúntanos por el tuyo: te lo decimos sin compromiso.</p></header>
  {ejemplos}
  <section><h2>Para quién es</h2><ul class="para">{"".join(f"<li>{e(x)}</li>" for x in s["para"])}</ul></section>
  <section><h2>Cómo funciona</h2><ol class="pasos">{pasos}</ol></section>
  <section><h2>Qué incluye</h2><ul class="incluye">{"".join(f"<li>{e(x)}</li>" for x in s["incluye"])}</ul></section>
  {niveles(s)}
  {planes(s)}
  {regalo_html() if s["slug"] not in ("diseno-3d",) else ""}
  {contacto(s)}
  {desglose_mes(s)}
  <nav class="otros" aria-label="Otros servicios"><h2>Otros servicios</h2><div>{otros}</div></nav>
  <footer>Kalarca · Agencia publicitaria · Las muestras usan negocios inventados; los marcados «Marca aliada» ya están en uso.</footer>
</main>
</body></html>
'''


def main():
    raiz = os.path.join(BASE, "servicios")
    os.makedirs(raiz, exist_ok=True)
    for s in SERVICIOS:
        d = os.path.join(raiz, s["slug"])
        os.makedirs(d, exist_ok=True)
        quedan = {f"{c}{x}.png" for _, _, c in s["ejemplos"] for x in ("-qr", "-icono")}
        for viejo in os.listdir(d):   # ya no se muestran capturas de las páginas
            if viejo.endswith(".png") and viejo not in quedan:
                os.remove(os.path.join(d, viejo))
        for _, _, c in s["ejemplos"]:
            if os.path.exists(icono_de(c)):
                shutil.copy(icono_de(c), os.path.join(d, c + "-icono.png"))
            if c in CLIENTES:
                shutil.copy(os.path.join(BASE, "casos", c + "-qr.png"), os.path.join(d, c + "-qr.png"))
        open(os.path.join(d, "index.html"), "w").write(pagina(s))
    for r in REGALOS:   # direcciones viejas → portada, sección paquetes
        d = os.path.join(raiz, r["slug"])
        if os.path.isdir(d): shutil.rmtree(d)
        os.makedirs(d)
        open(os.path.join(d, "index.html"), "w").write(redireccion(r["slug"]))
    sitemap_y_robots()
    print(f"{len(SERVICIOS)} páginas en {raiz} + sitemap.xml y robots.txt")


if __name__ == "__main__":
    main()
