# Base de las pruebas de seguridad de Master Fútbol. Levanta SU servidor (127.0.0.1:8775) sobre la copia que se le diga, contesta los paquetes
# desde el disco y corta (y anota) cualquier pedido a otro sitio. Nada sale a internet.
import asyncio,os,re,sys,json,threading,functools,http.server,socketserver
from playwright.async_api import async_playwright
AQUI=os.path.dirname(os.path.abspath(__file__));RAW='https://raw.githubusercontent.com/zKeleo/master-futbol-paquetes/main/';PUERTO=int(os.environ.get('PUERTO','8775'))
def busca_paquetes(j):
    for d in(os.environ.get('PAQUETES',''),j+'/paquetes','/home/claude/master-futbol-paquetes','/home/claude/pq'):
        if d and os.path.exists(d+'/sudamerica.json'):return d
    sys.exit('No encuentro los paquetes (PAQUETES=carpeta)')
class Srv(http.server.SimpleHTTPRequestHandler):
    otra={}   # ruta -> (codigo, tipo, cuerpo): lo que se quiere contestar distinto
    cero={}   # ruta -> veces pedida
    def do_GET(s):
        p=s.path.split('?')[0];Srv.cero[p]=Srv.cero.get(p,0)+1
        if p in Srv.otra:
            c,t,b=Srv.otra[p];s.send_response(c);s.send_header('Content-Type',t);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b);return
        super().do_GET()
    def log_message(s,*a):pass
    def handle_one_request(s):
        try:super().handle_one_request()
        except(BrokenPipeError,ConnectionResetError):s.close_connection=True
class TS(socketserver.ThreadingMixIn,http.server.HTTPServer):daemon_threads=True;allow_reuse_address=True
def sirve(carpeta):
    h=functools.partial(Srv,directory=carpeta);t=TS(('127.0.0.1',PUERTO),h);threading.Thread(target=t.serve_forever,daemon=True).start();return t
GANCHO='let grande=false;'
def engancha(html,vistas=True):
    assert html.count(GANCHO)==1,'cambió el arranque: no encuentro el gancho'
    html=html.replace(GANCHO,'window.__t=c=>eval(c);'+GANCHO)
    if vistas:html=re.sub(r'\bfunction (v[A-Z]\w*)\(([^()]*)\)\{',lambda m:m.group(0)+f'window.__v&&__v("{m.group(1)}");',html)
    return html
# marcas: una etiqueta m-N inventada. Si aparece como elemento, ese texto se metió como HTML (con eso alcanza para ejecutar código)
MARCAS="""(()=>{window.M_=[];window.V_={};window.__v=n=>{V_[n]=(V_[n]||0)+1};window.confirm=()=>true;window.alert=t=>{(window.AL_=window.AL_||[]).push(String(t).slice(0,160))};window.prompt=()=>null;
const ya=new Set();const mira=n=>{if(n.nodeType!==1)return;const f=e=>{if(/^M-\\d+$/i.test(e.tagName)){let p=e.parentElement,c='';for(let i=0;i<3&&p;i++,p=p.parentElement)c+=(p.tagName+'.'+(p.getAttribute('class')||'')).slice(0,24)+' ';const k=e.tagName+c;if(!ya.has(k)){ya.add(k);M_.push([+e.tagName.slice(2),c])}}};f(n);n.querySelectorAll('*').forEach(f)};
new MutationObserver(L=>{for(const m of L)m.addedNodes.forEach(mira)}).observe(document,{childList:true,subtree:true});
window.FU_=[];addEventListener('securitypolicyviolation',e=>FU_.push('csp '+e.violatedDirective));})()"""
class Juego:
    def __init__(s,carpeta,html=None,W=844,H=390):s.car=carpeta;s.html=html or open(carpeta+'/index.html',encoding='utf-8').read();s.pq=busca_paquetes(carpeta);s.W=W;s.H=H;s.fuera=[];s.err=[];s.cambia={}
    async def abre(s,p,marcas=True,sw='block',gancho=True,espera='.in-bt,.bv,.mcw,.it',extra='',ctx=None,url='/index.html'):
        s.b=s.b if ctx else await p.chromium.launch();s.c=ctx or await s.b.new_context(viewport={'width':s.W,'height':s.H},service_workers=sw,bypass_csp=True);pg=s.pg=await s.c.new_page()
        pg.on('pageerror',lambda e:s.err.append(str(e)[:220]))
        if not ctx:
            await s.c.route(lambda u:not u.startswith(f'http://127.0.0.1:{PUERTO}/') and not u.startswith(('data:','blob:')),s._fuera)
            if gancho:
                cuerpo=engancha(s.html);await s.c.route(re.compile(r'^http://127\.0\.0\.1:%d/(index\.html)?(\?.*)?$'%PUERTO),lambda r:r.fulfill(body=cuerpo,content_type='text/html; charset=utf-8'))
        if marcas:await pg.add_init_script(MARCAS)
        if extra:await pg.add_init_script(extra)
        await pg.goto(f'http://127.0.0.1:{PUERTO}{url}')
        if espera:await pg.wait_for_selector(espera,timeout=30000)
        return pg
    async def _fuera(s,r):
        u=r.request.url
        if u.startswith(RAW):
            n=u.split('/')[-1].split('?')[0]
            if n in s.cambia:
                q=s.cambia[n]
                if q is None:return await r.abort()
                return await r.fulfill(body=q,headers={'access-control-allow-origin':'*'})
            f=s.pq+'/'+n
            if os.path.exists(f):return await r.fulfill(body=open(f,'rb').read(),headers={'access-control-allow-origin':'*'})
            return await r.abort()
        s.fuera.append(u[:200]);await r.abort()
    async def ev(s,q,a=None):return await s.pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
    async def empieza(s,modo='mc',pq='sudamerica'):
        pg=s.pg;await pg.evaluate("()=>__t('cargaLista')(true)");await pg.wait_for_timeout(500)
        await pg.click('[data-act=paNueva]');await pg.click(f'[data-act=nmModo][data-v={modo}]');await pg.wait_for_selector('[data-act=pkJugar]');await s.ev("async([pq,mo])=>{ui.modoOk=true;await bvPreguntar();ui.pq=pq;ui.mcModo=mo==='mc';ui.mjModo=mo==='mj';bvBajar();}",[pq,modo]) # desde la v68 ya no está en la lista. Con el mundo inventado la partida va a IndexedDB y estas pruebas la necesitan en localStorage
        await pg.wait_for_function("()=>!__t('S').sinElegir",timeout=90000);await pg.wait_for_timeout(200)
    async def cierra(s):await s.b.close()
