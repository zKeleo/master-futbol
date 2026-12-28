// Guarda el juego en el celular para que ande sin internet.
// Con internet, busca la versión nueva en segundo plano; el juego avisa cuando está lista.
// 'reload' y 'no-cache': si no, el navegador puede dar una copia vieja que guardó hace unos minutos.
const CACHE = 'master-futbol-v70';
const ARCHIVOS = ['./datos26.txt','./datos26b.txt','./datos26c.txt','./puestos.txt','./', 'index.html', 'manifest.webmanifest', 'icono-192.png', 'icono-512.png', 'icono-maskable-512.png', 'apple-touch-icon.png', 'estadio.webp', 'escudo.webp', 'nombre.webp', 'sonidos/gol.mp3', 'sonidos/contra.mp3', 'sonidos/uh.mp3', 'sonidos/pito.mp3', 'sonidos/pito2.mp3', 'sonidos/pito3.mp3', 'sonidos/tribuna.mp3', 'sonidos/campeon.mp3', 'sonidos/patea.mp3', 'sonidos/toca.mp3', 'sonidos/abre.mp3', 'jugadas.js', 'jugadas.json', 'per/copas.webp', 'per/copas-m.webp', 'per/tunel.webp', 'per/adios0.webp', 'per/adios1.webp', 'per/adios2.webp', 'per/banderas.webp', 'per/debut.webp', 'per/debut1.webp', 'per/debut2.webp', 'per/f0.webp', 'per/f1.webp', 'per/f10.webp', 'per/f11.webp', 'per/f12.webp', 'per/f13.webp', 'per/f14.webp', 'per/f15.webp', 'per/f2.webp', 'per/f3.webp', 'per/f4.webp', 'per/f5.webp', 'per/f6.webp', 'per/f7.webp', 'per/f8.webp', 'per/f9.webp', 'per/fondo.webp', 'per/mesa.webp', 'per/oficina.webp', 'per/oficina1.webp', 'per/oficina2.webp', 'per/vestuario.webp', 'per/p0.webp', 'per/p1.webp', 'per/p2.webp', 'per/p3.webp', 'per/p4.webp', 'per/p5.webp', 'per/p6.webp', 'per/p7.webp', 'per/prensa.webp', 'per/prensa1.webp', 'per/prensa2.webp', 'per/ropa.webp', 'per/ropat.webp', 'per/t0.webp', 'per/t1.webp', 'per/t2.webp', 'per/t3.webp', 'per/t4.webp', 'per/t5.webp', 'per/t6.webp', 'per/t7.webp', 'fuentes/saira-condensed-latin-600-normal.woff2', 'fuentes/saira-condensed-latin-700-normal.woff2', 'fuentes/saira-condensed-latin-800-normal.woff2'];

// Un wifi con página de entrada o un error del sitio pueden contestar "todo bien" con otra cosa: eso no se guarda.
async function sirve(r, url) {
  if (!r || !r.ok || r.redirected) return false;
  const n = new URL(url, location.href).pathname.split('/').pop(), pagina = n === '' || n === 'index.html';
  if (/text\/html/.test(r.headers.get('content-type') || '') !== pagina) return false;
  if (!pagina) return true;
  const t = await r.clone().text();
  return t.includes('const JUEGO_V=') && /<\/html>\s*$/.test(t);
}
async function instala() {
  const c = await caches.open(CACHE);
  try {
    await Promise.all(ARCHIVOS.map(async a => {
      const r = await fetch(new Request(a, { cache: 'reload' }));
      if (!await sirve(r, a)) throw new Error('no sirve ' + a);
      await c.put(a, r);
    }));
  } catch (e) { await caches.delete(CACHE); throw e; }
}

self.addEventListener('install', e => {
  e.waitUntil(instala().then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith('master-futbol-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  // solo se guarda el juego: las páginas para armar paquetes y revisar escudos van siempre a internet
  const ruta = new URL(e.request.url).pathname.split('/').pop();
  if (/\.html$/.test(ruta) && ruta !== 'index.html') return;
  if (ruta === 'comunidad.json') return e.respondWith(fetch(e.request.url, { cache: 'no-store' }));
  e.respondWith(caches.open(CACHE).then(async c => {
    const guardada = await c.match(e.request, { ignoreSearch: true });
    const red = fetch(e.request.url, { cache: 'no-cache' }).then(async r => {
      const copia = r.clone();
      if (await sirve(r, e.request.url)) await c.put(e.request.url.split('?')[0], copia).catch(() => {});
      return r;
    }).catch(() => guardada);
    return guardada || red;
  }).catch(() => fetch(e.request)));
});
