from base import *
import re
H=open(J+'index.html').read();GAN='let grande=false;'
def servir(h):
    async def f(r): await r.fulfill(body=h.replace(GAN,'window.__t=c=>eval(c);'+GAN,1),content_type='text/html')
    return f
def sub(h,a,b,n=1,fl=re.S):
    r,k=re.subn(a,lambda m:b,h,flags=fl);assert k==n,(k,a[:60]);return r
CORTES={
 'KIT_T':lambda h:sub(h,r"const KIT_T=new Map\(\);`.*?`\.split\('\\n'\)",r"const KIT_T=new Map();``.split('\n')"),
 'COLR':lambda h:sub(h,r"const COLR=\{\};`[^`]*`","const COLR={};``"),
 'FRANJAS':lambda h:sub(h,r"const FRANJAS=new Set\('[^']*'\.split\(','\)\)","const FRANJAS=new Set()"),
 'PREVIAS':lambda h:sub(h,r"const PREVIAS=\{[^\n]*?\};","const PREVIAS={};"),
 'PU_URU':lambda h:sub(h,r"PU_URU='[^']*'","PU_URU=''"),
 'PU_COR':lambda h:sub(h,r"PU_COR=\[\[.*?\]\],puCorrige","PU_COR=[],puCorrige"),
 'NOM_TIT':lambda h:sub(h,r"const NOM_TIT=\{[^\n]*?\};","const NOM_TIT={};"),
 'PAQUETES':lambda h:sub(h,r"const PAQUETES='[^']*'","const PAQUETES='nada/'"),
}
NULO=lambda h:sub(h,r"const PACK_BASE=\(\(\)=>\{.*?\}\)\(\);\n","const PACK_BASE=null;\n")
# mismo esqueleto e ids, sin nombres: clubes 'Club n', ligas y copas genericas, sin clasicos
def neutro(h):
    i=h.index('const LIGAS0=[');k=h.index('const CLASICOS0=[');t=h[i:k];n=[0]
    def club(m):
        out=[]
        for c in m.group(1).split(';'):
            n[0]+=1;p=c.split(':');out.append(f'Club {n[0]}:{p[1]}')
        return '`'+';'.join(out)+'`'
    t=re.sub(r'`([^`]*)`',club,t);t=re.sub(r"\['(\w+)','(\w+)',(\d),'[^']*'",lambda m:f"['{m[1]}','{m[2]}',{m[3]},'{'Primera' if m[3]=='1' else 'Segunda'}'",t);h=h[:i]+t+h[k:]
    h=sub(h,r"const CLASICOS0=\[.*?\n\];","const CLASICOS0=[];");return h
def todo(h):
    for f in CORTES.values():h=f(h)
    return neutro(h)
VE='''()=>{const o={};o.pack=S.pack.nombre;o.clubes=Object.values(S.teams).filter(t=>!t.sel).length;o.nombres=Object.values(S.teams).map(t=>t.n).join('|').length;o.clas=(S.clasicos||[]).length;o.esc=Object.keys(ESC).length;o.jug=Object.values(S.jug||{}).flat().length;return o}'''
PAN='''async()=>{const T=S.mc?(S.mj?['mcSem','mjYo','mjEq','mjCar','copas','ligas']:['mcSem','mcEq','mcMerc','mcCan','mcClub','copas','ligas','palmares']):['inicio','temporada','ligas','copas','palmares','equipos','armado'],m=[];for(const t of T){ui.tab=t;try{render();}catch(e){m.push(t+': '+e.message);}await new Promise(r=>setTimeout(r,40));if(/undefined|NaN/.test(document.querySelector('#vista,body').innerText))m.push(t+' dice undefined');}return m}'''
SIG='''()=>{__sem(5);S.config.ritmo='todos';let n=0;const y=S.year,bajan={},kits=Object.fromEntries(Object.values(S.teams).filter(t=>!t.sel).map(t=>[t.id,JSON.stringify(kitT(t))])),col=Object.fromEntries(Object.values(S.teams).filter(t=>!t.sel).map(t=>[t.id,colores(t).join()]));
 while(S.year<y+2&&n++<260){if(S.mj&&S.mj.sl)slSimula();if(S.mc&&S.mc.dec)decElige('mala');if(S.se.fin){if(S.year===y)for(const l of ligas())if(S.se.ligas[l.id])bajan[l.id]=ordenDescenso(l.id).slice(-3).join();if(S.mj)S.mj.of=[];if(S.mc){S.mc.fuera=false;S.mc.ofs=[];S.mc.hasta=S.year+3;}nuevaTemporada();}else jugarFecha();ui.rev=null;}render();return{year:S.year,fecha:S.se.fecha,bajan,kits,col}}'''
async def crea(b,cual):
    pg=await pagina(b);await pg.goto(U);await pg.wait_for_selector('.in-bt');e=pg.ev
    if cual in('viejisima','sinpuestos'):
        await e("()=>{__sem(3);const n=aplicarPack(clone(PACK_BASE));bvTermina();S.miPais='URU';usarMiPais();S.config.ritmo='todos';for(let i=0;i<8;i++)jugarFecha();}")
        if cual=='viejisima':await e("()=>{delete S.paises;delete S.pack;delete S.clasicos;delete S.h2h;delete S.jug;delete S.escV;}")
        else:await e("()=>{delete S.puV;delete S.d26;delete S.escV;}")
    else:
        m,pq=cual.split('-');await pg.click('[data-act=paNueva]');await pg.click(f'[data-act=nmModo][data-v={m}]');await pg.wait_for_selector(f'.bv-pk[data-v={pq}]');await pg.click(f'.bv-pk[data-v={pq}]');await pg.click('[data-act=bvBajar]');await pg.wait_for_selector({'sim':'.elige','mc':'.mc-dt','mj':'.mj-cr'}[m],timeout=60000)
        if m=='sim':await e("()=>{S.miPais='URU';ui.elige=null;usarMiPais();}")
        elif m=='mc':
            await pg.fill('.mc-form input','Prueba');await pg.click('[data-act=mcAClub]');await pg.click('[data-act=mcVerClubes]');await pg.click('[data-act=mcFirma]');await pg.click('[data-act=mcFirma]')
        else:await e("()=>{Object.assign(S.mjN,{n:'Prueba Uno',p:'URU',pu:9,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);}")
        await e("()=>{S.config.ritmo='todos';for(let i=0;i<8;i++){if(S.mj){S.mj.le=null;S.mc.les={};}jugarFecha();}ui.rev=null;}")
    await e("()=>{guardarYa();render()}");await pg.wait_for_timeout(2500);t=await e('()=>partidaTxt()');err=list(pg.err);await pg.context.close();return t,err
async def corre(b,t,h,quita,rec):
    c=await pagina(b,red=not quita)
    await c.unroute('**/index.html');await c.route('**/index.html',servir(h))
    if quita:
        for f in['datos26.txt','datos26b.txt','datos26c.txt','puestos.txt']:await c.route('**/'+f,lambda r:r.fulfill(status=404,body=''))
    await c.goto(U);await c.wait_for_timeout(600)
    # la partida guardada queda donde la deja el juego y se vuelve a abrir la pagina
    ok=await c.evaluate('''async t=>{const p=JSON.parse(t);const db=await new Promise((k,m)=>{const r=indexedDB.open('master-futbol-escudos',2);r.onupgradeneeded=()=>{for(const q of['e','partidas','packs'])if(!r.result.objectStoreNames.contains(q))r.result.createObjectStore(q);};r.onsuccess=()=>k(r.result);r.onerror=()=>m(r.error);});db.close();try{localStorage.setItem('fechaafecha.v1',t);return'ls'}catch(e){return'grande'}}''',t)
    if ok=='ls':
        # que la pagina vieja no pise lo guardado al salir
        await c.evaluate("t=>{const s=Storage.prototype.setItem;Storage.prototype.setItem=function(){};s.call(localStorage,'fechaafecha.v1',t);}",t);await c.reload();await c.wait_for_timeout(1500)
    else: await c.ev('()=>1');await c.evaluate("t=>{window.__p=t}",t);await c.ev("()=>{ptPoner(normalizar(JSON.parse(window.__p)));usarMiPais();render();escCargar().then(escArregla);}");await c.wait_for_timeout(2500)
    r={'como':ok,'ve':await c.ev(VE)}
    r['dibuja']=await c.ev(PAN);r['sig']=await c.ev(SIG);r['dibuja2']=await c.ev(PAN);r['ve2']=await c.ev(VE);r['marcas']=await c.ev('()=>[S.escV,S.d26,S.puV]');r['err']=c.err[:4];r['red']=c.pide
    if rec:await c.ev("()=>{ui.tab=S.mc?'mcSem':'equipos';ui.eqPais='URU';render()}");await c.wait_for_timeout(200);await c.screenshot(path=AQ+f'img/s-{rec}.png')
    await c.context.close();return r
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    # a) PACK_BASE en null: que se rompe
    pg=await pagina(b);await pg.unroute('**/index.html');await pg.route('**/index.html',servir(NULO(H)));await pg.goto(U);await pg.wait_for_timeout(1500);print('PACK_BASE=null, arranque nuevo: errores',pg.err[:3],'| hay botones',await pg.evaluate("document.querySelectorAll('.in-bt button').length"));await pg.context.close()
    # b) todo sacado, juego nuevo sin red
    h=todo(H);open(AQ+'recortado.html','w').write(h);print('letras del juego',len(H),'recortado',len(h))
    pg=await pagina(b,red=False);await pg.unroute('**/index.html');await pg.route('**/index.html',servir(h));await pg.goto(U);await pg.wait_for_selector('.in-bt');await pg.click('[data-act=paNueva]');await pg.click('[data-act=nmModo][data-v=sim]');await pg.wait_for_timeout(300);await pg.click('[data-act=bvSin]');await pg.click('[data-act=crAzar]');await pg.wait_for_timeout(400);await pg.ev("()=>{S.miPais='URU';usarMiPais()}")
    print('RECORTADO, partida nueva con clubes al azar',await pg.ev(VE),await pg.ev(PAN),(await pg.ev(SIG))['year'],pg.err);await pg.context.close()
    for cual in sys.argv[1:] or['viejisima','sinpuestos','sim-sudamerica','sim-mundo','mc-sudamerica','mj-mundo']:
        t,e=await crea(b,cual);A=await corre(b,t,H,False,None);B=await corre(b,t,h,True,cual)
        d=lambda k:sum(A['sig'][k][x]!=B['sig'][k].get(x) for x in A['sig'][k])
        print('==',cual,'letras',len(t),'errores al crear',e,B['como']);print('  hoy      ',A['ve'],A['dibuja'],A['dibuja2'],'año',A['sig']['year'],'marcas',A['marcas'],'err',A['err'],A['red']);print('  recortado',B['ve'],B['dibuja'],B['dibuja2'],'año',B['sig']['year'],'marcas',B['marcas'],'err',B['err'],B['red'])
        print('  camisetas distintas',d('kits'),'de',len(A['sig']['kits']),'| colores distintos',d('col'),'| ligas con otros descendidos',[x for x in A['sig']['bajan'] if A['sig']['bajan'][x]!=B['sig']['bajan'].get(x)])
    await b.close()
if __name__=="__main__":
    with Srv(): asyncio.run(main())
