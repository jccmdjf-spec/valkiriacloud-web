# Generador del sitio Valkiria Technology (rediseño dic-2026).
# Uso: python -I build.py <repo> <dir_html_jefe>
# Escribe index.html, páginas de producto, /aplicaciones/ y legales en <repo>.
import json, re, sys, html
from pathlib import Path

REPO = Path(sys.argv[1])
JEFE = Path(sys.argv[2])
DATA = json.loads((Path(__file__).parent / "productos.json").read_text(encoding="utf-8"))
V = "20261214-001"
WA = "573334012896"

def wa(texto):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text={quote(texto)}"

ICON_WA = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.04 2a9.9 9.9 0 0 0-8.5 15l-1.4 5.1 5.2-1.4A9.9 9.9 0 1 0 12.04 2Zm0 18.1a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3.1.8.8-3-.2-.3a8.2 8.2 0 1 1 7 3.9Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4 5.2 5.2 0 0 0 3.2.7 2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3Z"/></svg>'
ICON_LUNA = '<svg class="tema-luna" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5Z"/></svg>'
ICON_SOL = '<svg class="tema-sol" viewBox="0 0 24 24" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></g></svg>'
ICON_MENU = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 5h14M3 10h14M3 15h14" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'

EMPRESA = DATA["empresa"]
PRODUCTOS = DATA["productos"]
CON_PAGINA = [p for p in PRODUCTOS if p.get("pagina")]
def reales(lista):
    return [x for x in (lista or []) if x.get("archivo")]
HAY_CAPTURAS = bool(reales(DATA["capturas_home"]))

def e(s):
    return html.escape(s, quote=True)

def logo_img(p, cls, alt=None):
    """Logo original del producto; si aún no existe, texto con el nombre."""
    if p.get("logo"):
        a = e(alt if alt is not None else p["nombre"])
        dark = p.get("logo_oscuro")
        claro = f'<img class="{cls} logo-claro{" tiene-oscuro" if dark else ""}" src="/assets/img/productos/{p["logo"]}?v={V}" alt="{a}" decoding="async">'
        if dark:
            claro += f'<img class="{cls} logo-oscuro" src="/assets/img/productos/{dark}?v={V}" alt="{a}" decoding="async">'
        return claro
    return f'<span class="{cls} logo-txt">{e(p["nombre"])}</span>'

def head(titulo, desc, canon, extra=""):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="https://valkiriacloud.com{canon}">
<meta name="theme-color" content="#FFFFFF">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="https://valkiriacloud.com{canon}">
<meta property="og:locale" content="es_CO">
<link rel="icon" href="/assets/img/favicon-32.png?v={V}" type="image/png" sizes="32x32">
<link rel="icon" href="/assets/img/icon-192.png?v={V}" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png?v={V}">
<script>try{{if(localStorage.getItem("vk-tema")==="oscuro")document.documentElement.setAttribute("data-tema","oscuro")}}catch(e){{}}</script>
<link rel="stylesheet" href="/assets/css/valkiria.css?v={V}">
{extra}</head>
'''

def nav_items(activo):
    items = [("/#productos", "Productos", "productos")] + ([("/#plataforma", "Plataforma", "plataforma")] if HAY_CAPTURAS else []) + [
             ("/#a-la-medida", "A la medida", "medida"), ("/#empresa", "Empresa", "empresa"), ("/#contacto", "Contacto", "contacto")]
    out = []
    for href, txt, key in items:
        cur = ' aria-current="page"' if key == activo else ""
        out.append(f'<li><a href="{href}"{cur}>{txt}</a></li>')
    return "".join(out)

def header(activo=""):
    return f'''<a class="skip" href="#contenido">Saltar al contenido</a>
<canvas id="fondo" aria-hidden="true"></canvas>
<div class="page">
<header class="header" data-header>
  <div class="wrap">
    <a class="marca" href="/" aria-label="Valkiria Technology, inicio">
      <img src="/assets/img/{EMPRESA["isotipo"]}?v={V}" alt="" width="38" height="31">
      <span class="marca-txt"><b>VALKIRIA</b><small>TECHNOLOGY</small></span>
    </a>
    <ul class="nav">{nav_items(activo)}</ul>
    <div class="header-acc">
      <button class="icon-btn" type="button" data-tema-toggle aria-pressed="false" aria-label="Cambiar a modo oscuro">{ICON_LUNA}{ICON_SOL}</button>
      <a class="btn btn--primary" href="/aplicaciones/">Ingresar</a>
      <button class="icon-btn menu-btn" type="button" data-nav-toggle aria-expanded="false" aria-controls="mobile-nav" aria-label="Abrir menú">{ICON_MENU}</button>
    </div>
  </div>
  <nav class="mobile-nav" id="mobile-nav" aria-label="Menú" hidden>
    <ul>{nav_items(activo)}</ul>
    <a class="btn btn--primary" href="/aplicaciones/">Ingresar</a>
  </nav>
</header>
'''

def footer():
    prods = "".join(f'<li><a href="{enlace(p)}">{e(p["nombre"])}</a>{" <small>(en desarrollo)</small>" if not p.get("pagina") else ""}</li>' for p in PRODUCTOS)
    return f'''<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <a class="marca" href="/" aria-label="Valkiria Technology, inicio"><img src="/assets/img/{EMPRESA["isotipo"]}?v={V}" alt="" width="38" height="31"><span class="marca-txt"><b>VALKIRIA</b><small>TECHNOLOGY</small></span></a>
        <p style="margin-top:16px;max-width:34ch">{e(EMPRESA["lema_pie"])}</p>
      </div>
      <div><h3>Productos</h3><ul>{prods}</ul></div>
      <div><h3>Empresa</h3><ul><li><a href="/#empresa">Datos de la empresa</a></li><li><a href="/#a-la-medida">Software a la medida</a></li><li><a href="/#como-empezamos">Cómo empezamos</a></li><li><a href="/#contacto">Contacto</a></li><li><a href="/aplicaciones/">Ingresar a una plataforma</a></li></ul></div>
      <div><h3>Legal</h3><ul><li><a href="/privacidad/">Política de privacidad</a></li><li><a href="/terminos/">Términos y condiciones</a></li><li><a href="/eliminacion-datos/">Eliminación de datos</a></li></ul></div>
    </div>
    <div class="footer-legal">
      <span>© <span data-year>2026</span> {e(EMPRESA["razon_social"])} · NIT {e(EMPRESA["nit"])} · {e(EMPRESA["ciudad"])}</span>
      <span><a href="https://www.instagram.com/valkiriacloud/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/valkiriacloud" target="_blank" rel="noopener">Facebook</a></span>
    </div>
  </div>
</footer>
</div>
<a class="wa-float" href="{wa("Hola Valkiria Technology, quiero información")}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{ICON_WA}<span>WhatsApp</span></a>
<script src="/assets/js/valkiria.js?v={V}" defer></script>
'''

def enlace(p):
    return f'/{p["slug"]}/' if p.get("pagina") else "/#productos"

def estado_tag(p):
    est = p.get("estado", "")
    cls = "tag tag--ok" if p.get("estado_ok") else "tag tag--dev"
    return f'<span class="{cls}">{e(est)}</span>' if est else ""

PEDIDO = '<span class="tag tag--pedido">★ Lo más pedido</span>'
PROXIMO = '<span class="tag tag--proximo">Próximamente</span>'

def shot(s, carpeta):
    if s.get("archivo"):
        img = f'<img src="/assets/img/capturas/{carpeta}/{s["archivo"]}?v={V}" alt="{e(s["alt"])}" loading="lazy" decoding="async" width="{s.get("w",1600)}" height="{s.get("h",1000)}">'
    else:
        img = f'<div class="shot-pending">Captura pendiente: {e(s["titulo"])}</div>'
    cls = "shot shot--movil" if s.get("movil") else "shot"
    return f'<figure class="{cls}"><div class="shot-bar"><i></i><i></i><i></i></div>{img}<figcaption><strong>{e(s["titulo"])}.</strong> {e(s.get("texto",""))}</figcaption></figure>'

# ---------------------------------------------------------------- HOME ----
def home():
    cards = []
    for p in PRODUCTOS:
        lis = "".join(f"<li>{e(x)}</li>" for x in p["destacados"])
        ul = f"<ul>{lis}</ul>" if lis else "<span></span>"
        acc_ing = f'<a class="mini" href="{e(p["acceso"])}" target="_blank" rel="noopener">Ingresar</a>' if p.get("acceso") else ""
        if p.get("pagina"):
            principal = f'<a class="link-arrow" href="/{p["slug"]}/">Conocer {e(p["nombre"])}</a>'
        else:
            principal = f'<a class="link-arrow" href="{wa("Hola, quiero saber de " + p["nombre"])}" target="_blank" rel="noopener">Quiero saber más</a>'
        cards.append(f'''<article class="producto" style="--p-color:{p["color"]}">
  <div class="producto-top">{logo_img(p, "producto-logo")}{estado_tag(p)}</div>
  <h3>{e(p["nombre"])}</h3>
  <p>{e(p["resumen"])}</p>
  {ul}
  <div class="producto-acc">{principal}{acc_ing}</div>
</article>''')
    logos = "".join(f'<a class="hero-logo" href="{enlace(p)}" style="--p-color:{p["color"]}">{logo_img(p, "hero-logo-img", alt=p["nombre"])}<span>{e(p["etiqueta"])}</span>{estado_tag(p) if not p.get("estado_ok") else ""}</a>' for p in PRODUCTOS)
    shots = "".join(shot(s, s["producto"]) for s in reales(DATA["capturas_home"]))
    medida = "".join(f'<div class="item"><span class="num">{i+1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(DATA["a_la_medida"]))
    pasos_medida = "".join(f'<li><span class="num">{i+1}</span>{e(t)}</li>' for i, t in enumerate(DATA["a_la_medida_pasos"]))
    como = "".join(f'<div class="item"><span class="num">{i+1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(DATA["como_empezamos"]))
    practicas = "".join(f'<div class="item"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, d in DATA["practicas"])
    datos = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in EMPRESA["datos"])
    sec_plataforma = f'''<section class="section" id="plataforma" aria-labelledby="t-plataforma">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Plataforma real</span><h2 id="t-plataforma">Así se ve por dentro</h2><p>Capturas de la plataforma en funcionamiento, con datos de demostración.</p></div>
    <div class="shots">{shots}</div>
  </div>
</section>
''' if shots else ""
    h = head("Valkiria Technology · Plataformas para operar tu empresa",
             EMPRESA["descripcion"], "/")
    return h + "<body>\n" + header() + f'''<main id="contenido">
<section class="hero">
  <div class="wrap">
    <div>
      <span class="eyebrow">Valkiria Technology · {e(EMPRESA["ciudad_corta"])}</span>
      <h1>{e(DATA["hero"]["titulo"])}</h1>
      <p class="hero-sub">{e(DATA["hero"]["sub"])}</p>
      <div class="hero-acc">
        <a class="btn btn--primary" href="#productos">Ver productos</a>
        <a class="btn btn--secondary" href="{wa("Hola Valkiria Technology, quiero una demostración")}" target="_blank" rel="noopener">{ICON_WA}Pedir una demostración</a>
      </div>
    </div>
    <div class="hero-logos hero-logos--lista" aria-label="Productos">{logos}</div>
  </div>
</section>

<section class="section section--band" id="productos" aria-labelledby="t-productos">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Productos</span><h2 id="t-productos">{e(DATA["productos_titulo"])}</h2><p>{e(DATA["productos_sub"])}</p></div>
    <div class="productos">{"".join(cards)}</div>
  </div>
</section>

{sec_plataforma}
<section class="section section--band" id="a-la-medida" aria-labelledby="t-medida">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Software a la medida</span><h2 id="t-medida">¿No tienes un ISP? Cuéntanos tu idea</h2><p>Somos una casa de software colombiana. Creamos aplicaciones, plataformas y sistemas para empresas, negocios y personas de cualquier sector, con la misma tecnología e inteligencia artificial de nuestros productos.</p></div>
    <div class="grid-3">{medida}</div>
    <ol class="pasos" aria-label="Cómo trabajamos un proyecto a la medida">{pasos_medida}</ol>
    <div class="hero-acc"><a class="btn btn--secondary" href="{wa("Hola Valkiria Technology, tengo una idea de software")}" target="_blank" rel="noopener">{ICON_WA}Cuéntanos tu idea</a></div>
    <h3 style="margin-top:56px;font-size:1.25rem">Cómo construimos</h3>
    <div class="grid-4" style="margin-top:20px">{practicas}</div>
  </div>
</section>

<section class="section" id="como-empezamos" aria-labelledby="t-como">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Cómo empezamos</span><h2 id="t-como">De la demostración a tu plataforma funcionando</h2></div>
    <div class="grid-4">{como}</div>
    <div class="hero-acc"><a class="btn btn--primary" href="{wa("Hola Valkiria Technology, quiero agendar una demostración")}" target="_blank" rel="noopener">{ICON_WA}Agenda tu demostración</a></div>
  </div>
</section>

<section class="section section--band" id="empresa" aria-labelledby="t-empresa">
  <div class="wrap split">
    <div>
      <span class="eyebrow">Empresa</span>
      <h2 id="t-empresa" style="margin-top:14px">Una empresa colombiana formalmente constituida</h2>
      <p style="color:var(--ink-2);margin-top:16px;font-size:var(--fs-lead)">{e(EMPRESA["parrafo"])}</p>
      <p style="margin-top:20px"><a href="/privacidad/">Política de privacidad</a> · <a href="/terminos/">Términos</a> · <a href="/eliminacion-datos/">Eliminación de datos</a></p>
    </div>
    <dl class="datos">{datos}</dl>
  </div>
</section>

<section class="section" id="contacto" aria-labelledby="t-contacto">
  <div class="wrap split">
    <div>
      <span class="eyebrow">Contacto</span>
      <h2 id="t-contacto" style="margin-top:14px">Hablemos de tu operación</h2>
      <p style="color:var(--ink-2);margin-top:16px;font-size:var(--fs-lead)">Cuéntanos qué necesitas: una demostración de un producto o un desarrollo a la medida. Te respondemos en horario laboral.</p>
      <div class="hero-acc"><a class="btn btn--wa" href="{wa("Hola Valkiria Technology, quiero hablar de un proyecto")}" target="_blank" rel="noopener">{ICON_WA}Escríbenos por WhatsApp</a></div>
    </div>
    <div class="canales">
      <div class="canal"><span><small>WhatsApp</small><strong>{e(EMPRESA["whatsapp"])}</strong></span><span class="canal-acc"><a class="mini" href="{wa("Hola Valkiria Technology")}" target="_blank" rel="noopener">Abrir chat</a></span></div>
      <div class="canal"><span><small>Correo</small><strong>{e(EMPRESA["correo"])}</strong></span><span class="canal-acc"><button class="mini" type="button" data-copiar="{e(EMPRESA["correo"])}">Copiar</button></span></div>
      <div class="canal"><span><small>Oficina</small><strong>{e(EMPRESA["direccion"])}</strong></span></div>
      <div class="canal"><span><small>Redes</small><strong>@valkiriacloud</strong></span><span class="canal-acc"><a class="mini" href="https://www.instagram.com/valkiriacloud/" target="_blank" rel="noopener">Instagram</a><a class="mini" href="https://www.facebook.com/valkiriacloud" target="_blank" rel="noopener">Facebook</a></span></div>
    </div>
  </div>
</section>
</main>
''' + footer() + "</body>\n</html>\n"

# ------------------------------------------------------- PRODUCTO ----
def producto(p):
    mods = "".join(f'<div class="modulo">{PEDIDO if m.get("pedido") else ""}{PROXIMO if m.get("proximo") else ""}<h3>{e(m["titulo"])}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in m["items"])}</ul></div>' for m in p["modulos"])
    shots = "".join(shot(s, p["slug"]) for s in p.get("capturas", []))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p.get("faq", []))
    integ = "".join(f"<li>{e(x)}</li>" for x in p.get("integraciones", []))
    caps = reales(p.get("capturas"))
    esc = [x for x in caps if not x.get("movil")]
    mov = [x for x in caps if x.get("movil")]
    primera = esc[0] if esc else None
    hero_vis = shot(primera, p["slug"]).replace('loading="lazy"', 'fetchpriority="high"') if primera else f'<div class="hero-logos">{"".join(f'<div class="hero-logo"><span>{e(m["titulo"])}</span></div>' for m in p["modulos"][:4])}</div>'
    cta_txt = p.get("cta", "Pedir una demostración")
    cta_msg = p.get("cta_msg", f"Hola, quiero una demostración de {p['nombre']}")
    cta_sub = p.get("cta_sub", "Te mostramos la plataforma con datos de demostración.")
    acc_ing = f'<a class="btn btn--secondary" href="{e(p["acceso"])}" target="_blank" rel="noopener">Ingresar a {e(p["nombre"])}</a>' if p.get("acceso") else ""
    nota = f'<p class="hint" style="margin-top:10px">{e(p["acceso_nota"])}.</p>' if p.get("acceso_nota") else ""
    resto = "".join(shot(s, p["slug"]) for s in esc[1:])
    movs = "".join(shot(s, p["slug"]) for s in mov)
    bloque_mov = f'<h3 style="margin-top:48px;font-size:1.25rem">En el celular</h3><div class="shots shots--movil" style="margin-top:20px">{movs}</div>' if movs else ""
    h = head(f'{p["nombre"]} · Valkiria Technology', p["resumen"], f'/{p["slug"]}/')
    sec_shots = f'''<section class="section section--band" aria-labelledby="t-shots"><div class="wrap"><div class="section-head"><span class="eyebrow">Capturas reales</span><h2 id="t-shots">{e(p["nombre"])} en funcionamiento</h2></div><div class="shots">{resto}</div>{bloque_mov}</div></section>''' if (resto or movs) else ""
    av = p.get("aviso")
    sec_aviso = f'<p class="aviso aviso--grande"><strong>{e(av[0])}</strong> {e(av[1])}</p>' if av else ""
    sec_integ = f'<div style="margin-top:40px"><h3 style="font-size:1.125rem;margin-bottom:14px">Integraciones</h3><ul class="chips">{integ}</ul></div>' if integ else ""
    sec_faq = f'<section class="section" aria-labelledby="t-faq"><div class="wrap"><div class="section-head"><h2 id="t-faq">Preguntas frecuentes</h2></div><div class="faq">{faq}</div></div></section>' if faq else ""
    return h + "<body>\n" + header("productos") + f'''<main id="contenido" style="--p-color:{p["color"]}">
<section class="hero prod-hero">
  <div class="wrap">
    <div>
      <ol class="crumbs"><li><a href="/">Inicio</a></li><li><a href="/#productos">Productos</a></li><li aria-current="page">{e(p["nombre"])}</li></ol>
      {logo_img(p, "prod-hero-logo")}
      <h1>{e(p["titular"])}</h1>
      <p class="hero-sub">{e(p["descripcion"])}</p>
      <div class="hero-acc"><a class="btn btn--primary" href="{wa(cta_msg)}" target="_blank" rel="noopener">{e(cta_txt)}</a>{acc_ing}</div>
      <p style="margin-top:18px">{estado_tag(p)}</p>{nota}
    </div>
    <div>{hero_vis}</div>
  </div>
</section>
<section class="section section--band" aria-labelledby="t-mod">
  <div class="wrap">
    <div class="section-head"><span class="eyebrow">Qué puedes hacer</span><h2 id="t-mod">{e(p["modulos_titulo"])}</h2></div>
    <div class="modulos">{mods}</div>
    {sec_aviso}{sec_integ}
  </div>
</section>
{sec_shots}
{sec_faq}
<section class="section"><div class="wrap"><div class="cta"><div><h2>¿Quieres ver {e(p["nombre"])} funcionando?</h2><p>{e(cta_sub)}</p></div><div class="cta-acc"><a class="btn btn--primary" href="{wa(cta_msg)}" target="_blank" rel="noopener">{e(cta_txt)}</a><a class="btn btn--secondary" href="/#productos">Ver otros productos</a></div></div></div></section>
</main>
''' + footer() + "</body>\n</html>\n"

# ----------------------------------------------------- APLICACIONES ----
def aplicaciones():
    cards = []
    for p in CON_PAGINA:
        if p.get("acceso"):
            acc = f'<a class="btn btn--primary" href="{e(p["acceso"])}" target="_blank" rel="noopener">Ingresar</a>'
        else:
            acc = f'<span class="tag">{e(p.get("acceso_nota", "Acceso entregado por tu administrador"))}</span>'
        cards.append(f'<article class="producto" style="--p-color:{p["color"]}"><div class="producto-top">{logo_img(p, "producto-logo")}</div><h3>{e(p["nombre"])}</h3><p>{e(p["resumen"])}</p><span></span><div class="producto-acc">{acc}<a class="link-arrow" href="/{p["slug"]}/">Conocer</a></div></article>')
    h = head("Ingresar · Valkiria Technology", "Accede a las plataformas de Valkiria Technology.", "/aplicaciones/", '<meta name="robots" content="noindex">\n')
    return h + "<body>\n" + header() + f'''<main id="contenido">
<section class="hero" style="padding-bottom:32px"><div class="wrap" style="display:block">
  <ol class="crumbs"><li><a href="/">Inicio</a></li><li aria-current="page">Ingresar</li></ol>
  <h1 style="font-size:clamp(2rem,1.5rem + 2vw,2.9rem)">Ingresar a una plataforma</h1>
  <p class="hero-sub">Elige la plataforma con la que trabaja tu empresa. Tu usuario y contraseña te los entrega el administrador de tu empresa.</p>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap"><div class="productos">{"".join(cards)}</div></div></section>
</main>
''' + footer() + "</body>\n</html>\n"

# ------------------------------------------------------------ LEGAL ----
# Cambios pedidos por el propietario sobre el texto legal del 30-oct.
# 13-dic-2026: solo se publica el número de la empresa (WhatsApp).
AJUSTES_LEGALES = [
    ("<dt>Teléfonos</dt><dd>+57 333 401 2896 (WhatsApp) · +57 302 757 8029</dd>",
     "<dt>Teléfono</dt><dd>+57 333 401 2896 (WhatsApp)</dd>"),
]

def legal(slug):
    src = (JEFE / slug / "index.html").read_text(encoding="utf-8")
    titulo = re.search(r"<title>(.*?)</title>", src, re.S).group(1)
    desc_m = re.search(r'<meta name="description" content="(.*?)">', src)
    desc = html.unescape(desc_m.group(1)) if desc_m else html.unescape(titulo)
    cab = re.search(r'<div class="cab">(.*?)</div>\s*<div class="cuerpo">', src, re.S).group(1)
    cuerpo = re.search(r'<div class="cuerpo">(.*)</div>\s*</main>', src, re.S).group(1)
    cab = cab.replace('<p class="migas">', '<p class="eyebrow">')
    for viejo, nuevo in AJUSTES_LEGALES:
        assert cuerpo.count(viejo) <= 1, viejo
        cuerpo = cuerpo.replace(viejo, nuevo)
    cuerpo = cuerpo.replace('<nav class="indice"', '<nav class="legal-toc"').replace("<article>", '<article class="legal-doc">', 1)
    scripts = "".join(re.findall(r'(<script src="/assets/js/privacy-request\.js[^"]*"[^>]*></script>)', src))
    scripts = re.sub(r"\?v=[^\"]+", f"?v={V}", scripts)
    h = head(html.unescape(titulo), desc, f"/{slug}/")
    return h + "<body>\n" + header() + f'''<main id="contenido">
<div class="wrap legal-head">{cab}</div>
<div class="wrap legal-body">{cuerpo}</div>
</main>
''' + footer() + scripts + "\n</body>\n</html>\n"

def escribir(rel, txt):
    f = REPO / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(txt, encoding="utf-8", newline="\n")
    print("escrito", rel, len(txt))

REDIR = '''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Valkiria Control · Valkiria Technology</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://valkiriacloud.com/control/">
<meta http-equiv="refresh" content="0; url=/control/">
<script>location.replace("/control/");</script>
</head><body><p>Esta página ahora está en <a href="/control/">valkiriacloud.com/control/</a>.</p></body></html>
'''
escribir("index.html", home())
escribir("aplicaciones/index.html", aplicaciones())
escribir("isp/index.html", REDIR)
for p in CON_PAGINA:
    escribir(f'{p["slug"]}/index.html', producto(p))
for s in ("privacidad", "terminos", "eliminacion-datos"):
    escribir(f"{s}/index.html", legal(s))
