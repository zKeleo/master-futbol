# los sonidos: qué suena en un partido entero de Mi jugador con jugadas, el nivel de la tribuna, los botones y el interruptor. python3 t_sonidos.py
import sys;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
LOG="()=>{window.__l=[];window.__r=0;const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(){__r++;return o.apply(this,arguments)};const v=son;son=(n,q)=>{if(n)__l.push([n,(pvA()||{}).min,Math.round(performance.now()),q&&q.v]);return v(n,q)};}"
async def c(pg,ev,foto):
    await ev(LOG);niv=lambda:ev("()=>[sonNivel(),sonF&&sonF.g?+sonF.g.gain.value.toFixed(3):0,sonC&&sonC.state]")
    saca=lambda:ev("()=>__l.splice(0).map(x=>x[0]).join(' ')")
    await pg.fill('.mj-da input','Mateo Silvera');await pg.click('[data-act=mjSeg1]');print('seguir:',await saca());await pg.click('[data-act=mjFirma]');print('firmar:',await saca())
    for t in await pg.query_selector_all('#tabs [data-act=tab]'):
        if await t.is_visible():await t.click();break
    print('pestaña:',await saca(),'| en el menú',await niv())
    await ev("()=>{S.mj.tec=96;for(const k in S.mj.q)S.mj.q[k]+=9;mjPone();S.mj.pl=null;ui.tab='mcSem';render()}")
    await pg.click('[data-act=jugar]');await pg.wait_for_timeout(1500);print('jugar:',await saca(),'| previa',await niv());await pg.click('[data-act=pvIr]');await pg.wait_for_timeout(1500);print('empieza:',await saca(),'| jugando',await niv())
    jug=0;ent=0
    for i in range(2500):
        await pg.wait_for_timeout(80)
        if await ev("()=>!!ui.pvf"):break
        b=await pg.query_selector('[data-act=pvPau].prim')
        if b:
            await pg.wait_for_timeout(1500);print('ENTRETIEMPO',await niv());await b.click();continue
        if await pg.query_selector('#mjj .jv-elige'):
            if not jug:await pg.wait_for_timeout(900);print('JUGADA, pensando',await niv())
            jug+=1;await ev("()=>{__l.push(['[elige]'])}");await pg.click(f'#mjj [data-jug="{jug%3}"]');continue
        q=await pg.query_selector('#mjj .jv-fin [data-jug=sigue]')
        if q:
            t=await ev("()=>document.querySelector('#mjj .jg-tx strong').textContent");await ev("q=>0");
            try:await q.click(timeout=2000);await ev("()=>{__l.push(['[fin "+t.replace("'","").replace('"','')+"]'])}")
            except Exception:pass
    await pg.wait_for_timeout(1500);print('final',await niv(),'resultado',await ev("()=>[ui.pvf.gm,ui.pvf.gr,ui.pvf.loc]"));l=await ev("()=>__l.splice(0)");print(' '.join(f"{x[0]}@{x[1]}" if len(x)>1 else x[0] for x in l));print('relato',await ev("()=>ui.pvf.ev.filter(e=>/at|ti|ro|gol/.test(e[1])).map(e=>e[1]+(e[2]?1:0)+'@'+e[0]).join(' ')"));print('sonaron de verdad',await ev("()=>__r"),'cargados',await ev("async()=>{const o={};for(const n of SON_HAY){const b=await SON[n];o[n]=b?+b.duration.toFixed(2):0}return o}"))
    await pg.click('[data-act=pvSeg]');await pg.wait_for_timeout(1500);print('afuera',await saca(),await niv())
    await ev("()=>{const h={year:S.year,l:1};S.mj.fs=null;AJ.mudo=true;render()}");await saca();r=await ev("()=>__r");await pg.click('[data-act=tab] >> visible=true');print('mudo: sonaron',await ev("()=>__r")-r)
corre(c)
