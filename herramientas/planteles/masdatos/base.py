import asyncio,sys,json,threading,functools,http.server,socketserver,base64,struct,zlib
from playwright.async_api import async_playwright
M='/home/claude/masdatos/';J=M+'juego/';F=M+'fotos/';U='http://127.0.0.1:8781/'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
class T(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True;allow_reuse_address=True
class Srv:
    def __enter__(s):s.t=T(('127.0.0.1',8781),functools.partial(H,directory=J));threading.Thread(target=s.t.serve_forever,daemon=True).start();return s
    def __exit__(s,*a):s.t.shutdown();s.t.server_close()
SEM="window.confirm=()=>true;let __s=1;const __m=()=>{__s=(__s+0x6D2B79F5)|0;let t=Math.imul(__s^__s>>>15,1|__s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};window.__sem=n=>{__s=n;Math.random=__m;};"
GAN='let grande=false;'
async def pagina(b,html='index.html',vp=(844,390)):
    c=await b.new_context(viewport={'width':vp[0],'height':vp[1]},service_workers='block',device_scale_factor=1.5);pg=await c.new_page();pg.err=[]
    pg.on('pageerror',lambda e:pg.err.append(str(e)[:300]));await pg.add_init_script(SEM);t=open(J+html).read();assert t.count(GAN)==1
    async def idx(r):await r.fulfill(body=t.replace(GAN,'window.__t=c=>eval(c);'+GAN,1),content_type='text/html')
    await pg.route('**/index.html',idx);await pg.route(lambda u:not u.startswith((U,'data:','blob:')),lambda r:r.abort())
    pg.ev=lambda q,a=None:pg.evaluate('([q,a])=>__t(q)(a)',[q,a]);await pg.goto(U+'index.html');await pg.wait_for_function("()=>window.__t&&__t('()=>!!S&&!!S.se')()",timeout=30000);await pg.wait_for_timeout(500);return pg
def png(w,h,fn):
    c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d));raw=b''.join(b'\0'+b''.join(bytes(fn(x,y)) for x in range(w)) for y in range(h))
    return 'data:image/png;base64,'+base64.b64encode(b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+c(b'IDAT',zlib.compress(raw))+c(b'IEND',b'')).decode()
def corre(main):
    async def m():
        with Srv():
            async with async_playwright() as p:
                b=await p.chromium.launch()
                try:await main(b)
                finally:await b.close()
    asyncio.run(m())
