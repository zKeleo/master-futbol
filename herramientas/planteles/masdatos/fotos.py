from base import *
D=open(M+'pru/demo.json').read()
ENTRA="""async([txt,modo])=>{__sem(5);const r=await paqDeArchivo(new File([txt],'x.json'));if(r.mal)return r;ui.mcModo=modo==='mc';ui.mjModo=modo==='mj';const e=await paqEmpieza(r.prev);if(e.mal)return e;S.config.ritmo='todos';const L=ligas()[0];S.miPais=L.p;usarMiPais();
 if(modo==='mc'){ui.mcn={paso:'dt',dt:{n:'Prueba',p:L.p,e:38,o:'futbolista',es:'parejo',c:0}};mcFirmar(L.teams.find(t=>S.teams[t].n==='Puerto Tiza'));delete S.mcN;}
 if(modo==='mj'){mjBorr();Object.assign(S.mjN,{n:'Tino Tiza',p:L.p,pu:9,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);}
 if(modo==='sim')S.elegido=1;render();return[r.prev.avisos,Object.keys(ESC)];}"""
async def foto(pg,n):
    await pg.wait_for_timeout(350);await pg.screenshot(path=F+n+'.png');o=await pg.evaluate("""()=>{const W=innerWidth,r=[];document.querySelectorAll('.lg-c,.bd.bi,.lg-c img,svg.cam').forEach(e=>{const b=e.getBoundingClientRect();if(!b.width&&!b.height){r.push('vacío '+e.className);return;}if(b.right>W+1&&!e.closest('.chips,.seg,.scroll'))r.push('sale '+(e.className.baseVal||e.className)+' '+Math.round(b.right));});document.querySelectorAll('.lg-c img,.bd.bi img').forEach(i=>{if(i.complete&&!i.naturalWidth)r.push('rota');});return[document.documentElement.scrollWidth>W+1?'desborda '+document.documentElement.scrollWidth:'',...new Set(r)].filter(Boolean)}""");print(n,o,pg.err[-2:])
async def main(b):
    vp=tuple(map(int,sys.argv[2].split('x'))) if len(sys.argv)>2 else (844,390);x='' if vp[0]==844 else '-%d'%vp[0];modos=(sys.argv[1] if len(sys.argv)>1 else 'sim,mc,mj').split(',')
    if 'sim' in modos:
        pg=await pagina(b,vp=vp);print(await pg.ev(ENTRA,[D,'sim']))
        await pg.ev("()=>{for(let i=0;i<9;i++)jugarFecha();ui.rev=null;ui.tab='ligas';render()}");await foto(pg,'sim-liga'+x)
        await pg.ev("()=>{ui.portal=true;render()}");await foto(pg,'sim-portal'+x);await pg.ev("()=>{ui.portal=false;ui.tab='copas';ui.copa=copas()[0].id;render()}");await foto(pg,'sim-copa'+x)
        await pg.ev("()=>{while(!S.se.fin)jugarFecha();ui.rev=null;ui.tab='copas';render()}");await foto(pg,'sim-copa-fin'+x)
        await pg.ev("()=>{const e=document.querySelector('.ll');e&&e.scrollIntoView({block:'center'})}");await foto(pg,'sim-llaves'+x);await pg.ev("()=>{ui.copa=copas()[1].id;render();const e=document.querySelector('.ll');e&&e.scrollIntoView({block:'center'})}");await foto(pg,'sim-llaves-plata'+x)
        await pg.ev("()=>{scrollTo(0,0);ui.tab='temporada';render()}");await foto(pg,'sim-cierre'+x);await pg.ev("()=>{document.querySelector('.copas-camp').scrollIntoView({block:'center'})}");await foto(pg,'sim-cierre-copas'+x)
        await pg.ev("()=>{scrollTo(0,0);ui.tab='ligas';ui.portal=true;render()}");await foto(pg,'sim-portal-fin'+x)
        await pg.ev("()=>{ui.portal=false;ui.tab='palmares';ui.pal='campeones';ui.palComp=copas()[0].id;render()}");await foto(pg,'sim-palmares'+x);await pg.ev("()=>{ui.pal='titulos';render()}");await foto(pg,'sim-titulos'+x)
        t=await pg.ev("()=>Object.keys(S.teams).find(t=>S.teams[t].n==='Puerto Tiza')");await pg.ev("t=>{ui.panel={t:'equipo',id:t};ui.fcTab='club';render()}",t);await foto(pg,'sim-ficha'+x);await pg.ev("t=>{ui.panel={t:'jugador',id:t,i:S.jug[t].findIndex(j=>j[14])};render()}",t);await foto(pg,'sim-jugador'+x);await pg.context.close()
    if 'mc' in modos:
        pg=await pagina(b,vp=vp);print(await pg.ev(ENTRA,[D,'mc']));await foto(pg,'mc-semana'+x)
        print(await pg.ev("()=>[S.mc.plata,plata(mcCaja(S.mc.club)),S.mc.sl,ec().ins,ec().g0,ecAnual().sueldos,ctFin(S.mc.club,S.jug[S.mc.club].find(j=>j[14]))]"))
        # el partido con Nube Alta: chocan (azul con azul)
        r=await pg.ev("""()=>{const t=S.mc.club,r=Object.keys(S.teams).find(x=>S.teams[x].n==='Nube Alta');const O=[];for(const loc of[1,0]){S.mc.pv=pvNuevo(ligas()[0].id,loc?t:r,loc?r:t,0);const q=pvKits(S.mc.pv);O.push(q&&Object.entries(q).map(([k,v])=>nombre(k)+' '+v.a+' '+(v.te||'')));}S.mc.pv=pvNuevo(ligas()[0].id,r,t,0);ui.pvf=null;ui.tab='mcSem';render();return O;}""");print('choque',r);await foto(pg,'mc-previa-choque'+x)
        await pg.ev("()=>{const p=S.mc.pv;p.st='viv';p.min=30;p.pa=1;render()}");await foto(pg,'mc-vivo'+x);await pg.ev("()=>{const p=S.mc.pv;p.go.push([1,p.on[9],30,20]);p.gm=1;pvFesteja(p,true)}");await pg.wait_for_timeout(500);await foto(pg,'mc-gol'+x);await pg.wait_for_timeout(2600)
        await pg.ev("()=>{const p=S.mc.pv;p.ent=1;p.pa=1;p.min=45;render()}");await foto(pg,'mc-entretiempo'+x);await pg.ev("()=>{const p=S.mc.pv;p.ent=0;pvBorra(p);render()}");await foto(pg,'mc-cambios'+x)
        await pg.ev("()=>{ui.pvc=null;delete S.mc.pv;ui.tab='mcEq';render()}");await foto(pg,'mc-equipo'+x);await pg.ev("()=>{const t=S.mc.club,j=S.jug[t].find(j=>j[14]);ui.tab='mcSem';ui.rnR={k:jk(j),j,t:Object.keys(S.teams)[3],si:1,s:1e6,m:2.5e7};render()}");await foto(pg,'mc-cara'+x)
        await pg.context.close()
    if 'mj' in modos:
        pg=await pagina(b,vp=vp);print(await pg.ev(ENTRA,[D,'mj']));print(await pg.ev("()=>[S.mj.p,ciDe().c,ciDe().eq.map(slN),ciDe().fx.length,S.mc.dt.n,mjPais(S.mj.p)]"));await foto(pg,'mj-semana'+x)
        await pg.ev("()=>{ui.torV=1;S.mj.ver=null;const c=ciDe();ciPasa(c,1);ui.tab='mjTor';render()}");await foto(pg,'mj-elim'+x)
        await pg.ev("()=>{const c=S.mj.ci;for(let i=0;i<40&&!torEsta(c.cc=ciArma(c,'cc'),S.mj.p);i++);c.h=4;c.V=c.V;S.mj.ver='cc';render()}");await foto(pg,'mj-grupos'+x);await pg.ev("()=>{const t=S.mj.ci.cc;torTodo(t);t.ko[t.ko.length-1][0][0]=S.mj.p;t.ko[t.ko.length-1][0][2]=3;t.ko[t.ko.length-1][0][3]=0;t.camp=S.mj.p;ui.torL='ll';render()}");await foto(pg,'mj-llaves'+x)
        r=await pg.ev("()=>{S.mj.ver=null;ui.torV=0;ui.tab='mcSem';const O=slPorPais(),yo=mjJ(),L=slPlantel(S.mj.p,O,[yo,99]);S.mj.se={an:mjAnio(),tec:50,hin:45,nu:9,ve:1,ri:[],y0:S.year};const N=slNumeros(L,9);S.mj.sl={k:'el',w:ciDe().V[0],p:S.mj.p,n:9,L:N,i:0,ps:[]};S.mj.ci=null;ciDe();slOtro(O);ui.tab='mjConv';render();return[L.length,L.slice(0,6).map(j=>j[0])]}");print(r);await foto(pg,'mj-convocatoria'+x)
        await pg.ev("()=>{slIr();slAbre();render()}");await foto(pg,'mj-seleccion-previa'+x);await pg.context.close()
corre(main)
