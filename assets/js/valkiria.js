/* Valkiria Technology — comportamiento del sitio público.
   Sin dependencias. Sin JS la página sigue siendo legible y navegable.
   El tema inicial lo fija un script mínimo en <head> para evitar parpadeo. */
(function () {
  "use strict";

  var root = document.documentElement;
  var CLAVE = "vk-tema";

  /* --- Tema claro / oscuro ------------------------------------------------ */
  function aplicarTema(tema) {
    if (tema === "oscuro") root.setAttribute("data-tema", "oscuro");
    else root.removeAttribute("data-tema");
    var btns = document.querySelectorAll("[data-tema-toggle]");
    for (var i = 0; i < btns.length; i++) {
      var oscuro = tema === "oscuro";
      btns[i].setAttribute("aria-pressed", String(oscuro));
      btns[i].setAttribute("aria-label", oscuro ? "Cambiar a modo claro" : "Cambiar a modo oscuro");
    }
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", tema === "oscuro" ? "#0E1217" : "#FFFFFF");
    if (fondo) fondo.colores();
  }
  document.addEventListener("click", function (e) {
    if (!e.target.closest("[data-tema-toggle]")) return;
    var nuevo = root.getAttribute("data-tema") === "oscuro" ? "claro" : "oscuro";
    try { localStorage.setItem(CLAVE, nuevo); } catch (_) {}
    aplicarTema(nuevo);
  });

  /* --- Cabecera: borde al desplazarse ------------------------------------- */
  var header = document.querySelector("[data-header]");
  if (header) {
    var syncHeader = function () { header.classList.toggle("is-scrolled", window.scrollY > 8); };
    syncHeader();
    window.addEventListener("scroll", syncHeader, { passive: true });
  }

  /* --- Menú móvil ---------------------------------------------------------- */
  var toggle = document.querySelector("[data-nav-toggle]");
  var panel = document.getElementById("mobile-nav");
  if (toggle && panel) {
    var setOpen = function (open) {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
      panel.classList.toggle("is-open", open);
      panel.hidden = !open;
    };
    setOpen(false);
    toggle.addEventListener("click", function () { setOpen(toggle.getAttribute("aria-expanded") !== "true"); });
    panel.addEventListener("click", function (e) { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") { setOpen(false); toggle.focus(); }
    });
    var desktop = window.matchMedia("(min-width: 981px)");
    var onBp = function (mq) { if (mq.matches) setOpen(false); };
    if (desktop.addEventListener) desktop.addEventListener("change", onBp); else if (desktop.addListener) desktop.addListener(onBp);
  }

  /* --- Copiar teléfono / correo ------------------------------------------- */
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-copiar]");
    if (!b) return;
    var txt = b.getAttribute("data-copiar");
    var aviso = function (m) {
      var t = document.createElement("div");
      t.className = "toast"; t.setAttribute("role", "status"); t.textContent = m;
      document.body.appendChild(t);
      setTimeout(function () { t.remove(); }, 1800);
    };
    try { navigator.clipboard.writeText(txt).then(function () { aviso("Copiado: " + txt); }, function () { aviso(txt); }); }
    catch (_) { aviso(txt); }
  });

  /* --- Año del pie --------------------------------------------------------- */
  var year = document.querySelector("[data-year]");
  if (year) year.textContent = String(new Date().getFullYear());

  /* --- Fondo animado: red de nodos ----------------------------------------
     Basado en la escena «red» del diseño anterior. Colores desde las
     variables CSS del tema; sin degradados ni halos. */
  var fondo = (function () {
    var cv = document.getElementById("fondo");
    if (!cv || !cv.getContext) return null;
    var cx = cv.getContext("2d");
    var quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var W = 0, H = 0, raf = 0, ult = 0;
    var nodos = [], pulsos = [];
    var C = {};

    function leer(nombre, def) {
      var v = getComputedStyle(root).getPropertyValue(nombre).trim();
      return v || def;
    }
    function colores() {
      C.nodo = leer("--fondo-nodo", "22, 39, 63");
      C.nodoA = parseFloat(leer("--fondo-nodo-a", ".3"));
      C.linea = leer("--fondo-linea", "46, 88, 118");
      C.lineaA = parseFloat(leer("--fondo-linea-a", ".13"));
      C.acento = leer("--fondo-acento", "224, 154, 31");
      if (quieto) dibujar(0);
    }
    function r(a, b) { return a + Math.random() * (b - a); }
    function tam() {
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = window.innerWidth; H = window.innerHeight;
      cv.width = W * dpr; cv.height = H * dpr;
      cx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round(Math.min(80, Math.max(24, (W * H) / 17000)));
      nodos = []; pulsos = [];
      for (var i = 0; i < n; i++) nodos.push({ x: r(0, W), y: r(0, H), vx: r(-.18, .18), vy: r(-.18, .18), o: Math.random() < .1 });
    }
    function dibujar(dt) {
      var D = 150, i, j, a, b;
      cx.clearRect(0, 0, W, H);
      for (i = 0; i < nodos.length; i++) {
        a = nodos[i];
        a.x += a.vx * dt * .06; a.y += a.vy * dt * .06;
        if (a.x < -20) a.x = W + 20; if (a.x > W + 20) a.x = -20;
        if (a.y < -20) a.y = H + 20; if (a.y > H + 20) a.y = -20;
      }
      cx.lineWidth = 1;
      for (i = 0; i < nodos.length; i++) {
        for (j = i + 1; j < nodos.length; j++) {
          a = nodos[i]; b = nodos[j];
          var dx = a.x - b.x, dy = a.y - b.y, d = Math.sqrt(dx * dx + dy * dy);
          if (d < D) {
            cx.strokeStyle = "rgba(" + C.linea + "," + (C.lineaA * (1 - d / D)) + ")";
            cx.beginPath(); cx.moveTo(a.x, a.y); cx.lineTo(b.x, b.y); cx.stroke();
            if (!quieto && Math.random() < .0008 && pulsos.length < 10) pulsos.push({ a: a, b: b, k: 0 });
          }
        }
      }
      for (i = pulsos.length - 1; i >= 0; i--) {
        var p = pulsos[i];
        p.k += dt / 1100;
        if (p.k >= 1) { pulsos.splice(i, 1); continue; }
        cx.fillStyle = "rgba(" + C.acento + ",.85)";
        cx.beginPath(); cx.arc(p.a.x + (p.b.x - p.a.x) * p.k, p.a.y + (p.b.y - p.a.y) * p.k, 2.4, 0, 7); cx.fill();
      }
      for (i = 0; i < nodos.length; i++) {
        a = nodos[i];
        cx.fillStyle = a.o ? "rgba(" + C.acento + ",.7)" : "rgba(" + C.nodo + "," + C.nodoA + ")";
        cx.beginPath(); cx.arc(a.x, a.y, a.o ? 2.4 : 1.7, 0, 7); cx.fill();
      }
    }
    function cuadro(now) {
      var dt = Math.min(50, now - ult); ult = now;
      dibujar(dt);
      raf = requestAnimationFrame(cuadro);
    }
    function iniciar() {
      cancelAnimationFrame(raf);
      if (quieto) { dibujar(0); return; }
      ult = performance.now();
      raf = requestAnimationFrame(cuadro);
    }
    window.addEventListener("resize", function () { tam(); iniciar(); });
    document.addEventListener("visibilitychange", function () {
      if (document.hidden) cancelAnimationFrame(raf); else iniciar();
    });
    tam(); colores(); iniciar();
    return { colores: colores };
  })();

  /* Sincroniza botones y meta con el tema fijado en <head>. */
  aplicarTema(root.getAttribute("data-tema") === "oscuro" ? "oscuro" : "claro");
})();
