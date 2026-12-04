/* Kalarca: funciona como app y sin señal. Al cambiar archivos, subir VERSION (hacer-app.py --version). */
const VERSION = 'kalarca-v19';
const ARCHIVOS = ["./", "apple-touch-icon.png", "como-app.js", "google517361a6d6bd4301.html", "icono-192.png", "icono-512.png", "icono-maskable-512.png", "index.html", "kalarca.svg", "manifest.webmanifest", "paquetes/index.html", "privacidad/index.html", "servicios/servicios.css", "servicios/tienda-online/index.html", "servicios/logo/index.html", "servicios/redes-sociales/index.html", "servicios/publicidad-redes/index.html", "servicios/resenas-google/index.html", "servicios/stickers-vinilos/index.html", "servicios/plan-cambios/index.html", "servicios/dominio-correo/index.html", "servicios/asistente-ia/index.html", "servicios/bot-whatsapp/index.html", "servicios/diseno-3d/index.html", "servicios/dropshippers/index.html", "servicios/google-maps/index.html", "servicios/menu-qr/index.html", "servicios/pagina-enlaces/index.html", "servicios/pagina-negocio/index.html", "servicios/whatsapp-business/index.html"];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => Promise.all(ARCHIVOS.map(u => c.add(new Request(u, { cache: 'reload' })).catch(() => {})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION && k.startsWith(VERSION.replace(/-v\d+$/, '-'))).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request; if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const url = new URL(req.url);
  const red = req.mode === 'navigate' || /\.(json|html|js|css|webmanifest)$/.test(url.pathname) || url.pathname.endsWith('/');
  if (red) {
    e.respondWith(fetch(req, { cache: 'no-cache' }).then(r => { const c = r.clone(); caches.open(VERSION).then(k => k.put(req, c)); return r; })
      .catch(() => caches.match(req).then(r => r || caches.match('index.html') || caches.match('./'))));
  } else {
    e.respondWith(caches.match(req).then(g => {
      const n = fetch(req).then(r => { if (r.ok) { const c = r.clone(); caches.open(VERSION).then(k => k.put(req, c)); } return r; }).catch(() => g);
      return g || n;
    }));
  }
});
