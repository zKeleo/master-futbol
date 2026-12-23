// Guarda el juego en el celular para que ande sin internet.
// Con internet, busca la versión nueva en segundo plano; el juego avisa cuando está lista.
// 'reload' y 'no-cache': si no, el navegador puede dar una copia vieja que guardó hace unos minutos.
const CACHE = 'master-futbol-v47';
const ARCHIVOS = ['./', 'index.html', 'manifest.webmanifest', 'icono-192.png', 'icono-512.png', 'icono-maskable-512.png', 'apple-touch-icon.png', 'estadio.webp', 'escudo.webp', 'nombre.webp', 'sonidos/gol.mp3', 'sonidos/contra.mp3', 'sonidos/uh.mp3', 'sonidos/pito.mp3', 'sonidos/pito2.mp3', 'sonidos/pito3.mp3', 'sonidos/tribuna.mp3', 'sonidos/campeon.mp3', 'sonidos/patea.mp3', 'sonidos/toca.mp3', 'sonidos/abre.mp3', 'jugadas.js', 'jugadas.json', 'fuentes/saira-condensed-latin-600-normal.woff2', 'fuentes/saira-condensed-latin-700-normal.woff2', 'fuentes/saira-condensed-latin-800-normal.woff2'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARCHIVOS.map(a => new Request(a, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  // solo se guarda el juego: las páginas para armar paquetes y revisar escudos van siempre a internet
  const ruta = new URL(e.request.url).pathname.split('/').pop();
  if (/\.html$/.test(ruta) && ruta !== 'index.html') return;
  e.respondWith(caches.open(CACHE).then(async c => {
    const guardada = await c.match(e.request, { ignoreSearch: true });
    const red = fetch(e.request.url, { cache: 'no-cache' }).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => guardada);
    return guardada || red;
  }));
});
