#!/usr/bin/env python3
"""La lista "De la comunidad" del juego: sumar, controlar y sacar paquetes.

  comunidad.py ver     PAQUETE            qué trae un paquete, sin sumarlo (un link o un archivo)
  comunidad.py sumar   LINK [--id ID]     lo baja, lo pasa por el mismo control que el juego y suma su renglón con la huella
  comunidad.py revisar                    vuelve a bajar todos y avisa cuál cambió, se cayó o ya no pasa
  comunidad.py lista                      los que hay
  comunidad.py sacar   ID [--bloquear]    borra el renglón (deja de ofrecerse); con --bloquear tampoco se puede cargar desde un link
  comunidad.py bloquear HUELLA | desbloquear HUELLA

Opciones: --lista ARCHIVO (por defecto comunidad.json, al lado de este archivo) y --juego index.html (el juego ya armado: de ahí sale el control).
Solo cambia el archivo de la lista. Para que se vea en el juego hay que publicarlo al lado del juego (master-futbol/comunidad.json), que es donde lo busca mipaq.js."""
import argparse,asyncio,base64,datetime,hashlib,json,os,re,sys,unicodedata,urllib.error,urllib.request
AQUI=os.path.dirname(os.path.abspath(__file__));TOPE=60_000_000
DENTRO=("let grande=false;","window.__t=c=>eval(c);let grande=false;")
class Mal(Exception): pass
def lee(f):
    if not os.path.exists(f): return {'v':1,'paquetes':[],'bloqueadas':[]}
    d=json.load(open(f,encoding='utf8'));d.setdefault('paquetes',[]);d.setdefault('bloqueadas',[]);return d
def escribe(f,d):
    t='{"v":1,"actualizada":%s,\n"paquetes":[\n%s\n],\n"bloqueadas":%s}\n'%(json.dumps(datetime.date.today().isoformat()),',\n'.join(json.dumps(p,ensure_ascii=False) for p in d['paquetes']),json.dumps(d['bloqueadas']))
    json.loads(t);open(f+'.nuevo','w',encoding='utf8').write(t);os.replace(f+'.nuevo',f)
# el control es el del juego mismo, en un navegador sin red: si cambia el juego, cambia acá
class Juego:
    def __init__(s,html): s.html=html
    async def __aenter__(s):
        from playwright.async_api import async_playwright
        h=open(s.html,encoding='utf8').read()
        if 'async function paqEntra(' not in h or h.count(DENTRO[0])!=1: raise Mal(f'{s.html} no es un juego con los paquetes de afuera adentro.')
        h=re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>','',h).replace(*DENTRO);s.p=await async_playwright().start();s.b=await s.p.chromium.launch();s.pg=await(await s.b.new_context(service_workers='block')).new_page();s.x=b''
        async def ruta(r):
            u=r.request.url
            if u=='https://juego.invalid/':await r.fulfill(body=h,content_type='text/html')
            elif u=='https://juego.invalid/paquete':await r.fulfill(body=s.x)
            else:await r.abort()
        await s.pg.route('**/*',ruta);await s.pg.goto('https://juego.invalid/');await s.pg.wait_for_function('()=>!!window.__t');return s
    async def __aexit__(s,*a): await s.b.close();await s.p.stop()
    ev=lambda s,q,a=None:s.pg.evaluate('([q,a])=>__t(q)(a)',[q,a])
    async def directo(s,link):
        r=await s.ev('l=>paqLinkDirecto(l)',link)
        if r.get('mal'): raise Mal(r['mal'])
        return r['url']
    async def controla(s,x):
        s.x=x;r=await s.ev("async()=>paqDeArchivo(new File([await(await fetch('/paquete')).arrayBuffer()],'paquete'))")
        if r.get('mal'): raise Mal(r['mal'])
        return r['prev']
    async def colores(s): # los doce primeros, como escuditos de colores: la lista no lleva imágenes
        return await s.ev("()=>{const pk=clone(PAQ.pk.pk);for(const t of pk.equipos)delete t.escudo;return paqPrev(pk,{id:'x'}).escudos}")
def baja(url):
    q=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Origin':'https://zkeleo.github.io'})
    try:
        with urllib.request.urlopen(q,timeout=60) as r:
            if not r.url.startswith('https://'): raise Mal('Ese link termina en un sitio sin https.')
            x=r.read(TOPE+1)
    except urllib.error.HTTPError as e: raise Mal(f'El sitio respondió con un error ({e.code}).'+(' El archivo no es público.' if e.code in(401,403) else ''))
    except (urllib.error.URLError,OSError) as e: raise Mal(f'No se pudo bajar: {e}')
    if len(x)>TOPE: raise Mal('Pesa más de 57 MB.')
    # ¿y desde un navegador? Se pide otra vez como lo pediría el juego: Drive, por ejemplo, a las páginas web les dice que no
    q=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Origin':'https://zkeleo.github.io','Sec-Fetch-Site':'cross-site','Sec-Fetch-Mode':'cors','Sec-Fetch-Dest':'empty'})
    try:
        with urllib.request.urlopen(q,timeout=60) as r:cors=r.headers.get('access-control-allow-origin','')
    except (urllib.error.URLError,OSError):cors=''
    return x,cors in('*','https://zkeleo.github.io')
def cuenta(p,x): print(f"  {p['nombre']}, de {p['autor'] or 'nadie'}: {p['clubes']} clubes de {p['paises']} países, {p['torneos']} torneos, {p['jugadores']} jugadores, {len(x)/1048576:.1f} MB");[print('  ojo:',a) for a in p['avisos']];print('  huella',hashlib.sha256(x).hexdigest())
def nombre_id(n,ya):
    b=re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',n).encode('ascii','ignore').decode().lower()).strip('-')[:24] or 'paquete';i=b;k=2
    while i in ya:i=f'{b}-{k}';k+=1
    return i
async def main(a):
    d=lee(a.lista);ids={p['id'] for p in d['paquetes']}
    if a.que=='lista':
        for p in d['paquetes']:print(f"{p['id']:26} {p['nombre']}, de {p['autor'] or 'nadie'}  {p['peso']/1048576:.1f} MB  {p['link']}")
        print(len(d['paquetes']),'en la lista,',len(d['bloqueadas']),'bloqueadas');return 0
    if a.que=='sacar':
        p=next((p for p in d['paquetes'] if p['id']==a.cual),None)
        if not p: raise Mal('No hay ninguno con ese id. Miralos con: comunidad.py lista')
        d['paquetes'].remove(p)
        if a.bloquear and p['huella'] not in d['bloqueadas']:d['bloqueadas'].append(p['huella'])
        escribe(a.lista,d);print('Sacado',p['nombre'],'y bloqueado' if a.bloquear else '');return 0
    if a.que in('bloquear','desbloquear'):
        h=(a.cual or '').lower()
        if not re.fullmatch('[0-9a-f]{64}',h): raise Mal('La huella son 64 letras y números. Está en el texto del reporte.')
        d['bloqueadas']=[x for x in d['bloqueadas'] if x!=h]+([h] if a.que=='bloquear' else []);n=len(d['paquetes'])
        if a.que=='bloquear':d['paquetes']=[p for p in d['paquetes'] if p['huella']!=h]
        escribe(a.lista,d);print('Listo.','También se sacó de la lista.' if len(d['paquetes'])<n else '');return 0
    async with Juego(a.juego) as J:
        if a.que=='revisar':
            mal=0
            for p in d['paquetes']:
                try:
                    x,cors=baja(await J.directo(p['link']))
                    if hashlib.sha256(x).hexdigest()!=p['huella']: raise Mal('el archivo cambió desde que lo aprobaste')
                    await J.controla(x);print('bien ',p['id'],'' if cors else '(ojo: ese sitio no deja bajarlo desde la versión web)')
                except Mal as e:mal+=1;print('MAL  ',p['id'],e)
            print(len(d['paquetes']),'revisados,',mal,'con problemas');return 1 if mal else 0
        archivo=os.path.exists(a.cual or '')
        if archivo:
            if a.que=='sumar': raise Mal('Para sumarlo tiene que estar en internet: pasá el link.')
            x,cors=open(a.cual,'rb').read(TOPE+1),True
        else:x,cors=baja(await J.directo(a.cual))
        p=await J.controla(x);h=hashlib.sha256(x).hexdigest();cuenta(p,x)
        if not cors:print('  ojo: ese sitio no deja bajarlo desde la versión web del juego. Mejor subirlo a Dropbox o a GitHub.')
        if a.que=='ver':return 0
        if h in d['bloqueadas']: raise Mal('Ese paquete está bloqueado.')
        if any(q['huella']==h and q['id']!=a.id for q in d['paquetes']): raise Mal('Ese paquete ya está en la lista.')
        if not cors: raise Mal('No lo sumé: a la gente no le andaría.')
        if a.id and not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,30}',a.id): raise Mal('El id va en minúsculas, con números y guiones.')
        i=a.id or nombre_id(p['nombre'],ids);r=dict(id=i,nombre=p['nombre'],autor=p['autor'],link=re.search(r'https://\S+',a.cual).group(0),peso=len(x),huella=h,clubes=p['clubes'],paises=p['paises'],torneos=p['torneos'],jugadores=p['jugadores'],descripcion=p['descripcion'],muro=await J.colores())
        # que el juego la lea entera antes de escribirla
        if not await J.ev('r=>paqFilas({paquetes:[r]}).F.length',r): raise Mal('El juego no aceptaría ese renglón. Probá con --id y otro nombre.')
        k=next((k for k,q in enumerate(d['paquetes']) if q['id']==i),None)
        if k is None:d['paquetes'].append(r)
        else:d['paquetes'][k]=r
        escribe(a.lista,d);print('Sumado como' if k is None else 'Actualizado',i,'en',a.lista);return 0
if __name__=='__main__':
    q=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);q.add_argument('que',choices=['ver','sumar','revisar','lista','sacar','bloquear','desbloquear']);q.add_argument('cual',nargs='?');q.add_argument('--id');q.add_argument('--bloquear',action='store_true');q.add_argument('--lista',default=os.path.join(AQUI,'comunidad.json'));q.add_argument('--juego',default='/home/claude/master-futbol/index.html');a=q.parse_args()
    if a.que in('ver','sumar','sacar','bloquear','desbloquear') and not a.cual:q.error('falta decir cuál')
    try:sys.exit(asyncio.run(main(a)))
    except Mal as e:print('NO:',e);sys.exit(1)
