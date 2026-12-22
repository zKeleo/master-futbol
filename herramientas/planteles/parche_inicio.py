# La pantalla de inicio: el nombre del logo entre las dos luces y tres botones (continuar, mis partidas, tienda).
# El modo se elige al crear una partida nueva. Se corre último.
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("if(enBienvenida()){setTimeout(bvPreguntar);return vBienvenida();}","if(ui.pf&&PF)return vPerfil();\n  if(ui.nm)return vModo();\n  if(enBienvenida()&&(ui.modoOk||ui.cambiaPack)){setTimeout(bvPreguntar);return vBienvenida();}")
i=s.index("  const se=S.se,d=comp(ui.liga),L=se.ligas[ui.liga],nh=S.hist.length;\n  const estado=");j=s.index("${S.miPais?'':vElegirPais()}</div>`;\n}",i)
s=s[:i]+r"""  // la última partida: la que está abierta o, si quedó una a medio crear, la última que se jugó
  const x=S.sinElegir?ptUltima():null,hay=!S.sinElegir||!!x,se=S.se,mc=x?x.mc:S.mc,g=x||PT.l.find(p=>p.id===(S.gid||'p1'))||{};
  const n=mc?x?x.mcn||g.pais||g.pack:nombre(S.mc.club):g.n||g.pais||g.pack||S.pack.nombre,fin=x?x.fin:se.fin,fe=x?x.f:se.fecha;
  let sub=`${n}, ${fin?'fin de temporada':fe?`fecha ${fe}`:'por empezar'}`;if(sub.length>39)sub=n;
  // la franja de la izquierda: tu escudo en Mi club, el trofeo en el Simulador
  const u=x&&(x.top||[])[0],cel=mc?x?u?u.e?`<img src="${esc(u.e)}" alt="">`:`<i class="dot" style="--c1:${esc(u.c[0])};--c2:${esc(u.c[1])}"></i>`:'':dot(S.mc.club):ICO('<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5c0 3 1.3 4.5 3.2 4.8M16 6h3c0 3-1.3 4.5-3.2 4.8"/><path d="M12 13v4M8.5 20h7M10 17h4v3h-4z"/>',30);
  const bot=(k,act,c,t,sm)=>`<button class="ib ${k}" data-act="${act}"><span class="ib-c">${c}</span><span class="ib-t"><b>${t}</b>${sm?`<small${sm.length>34?' class="l"':''}>${esc(sm)}</small>`:''}</span>${k==='ib-k'?'<svg class="ib-f" viewBox="0 0 12 14" aria-hidden="true"><path d="M1 1l10 6-10 6z" fill="currentColor"/></svg>':''}</button>`;
  const entra=!ui.inVisto;ui.inVisto=true;
  return `<div class="inicio">${escenaEstadio()}${pfTop()}
<div class="in-c"><h1><img src="nombre.webp" alt="Master Fútbol" width="1000" height="309"></h1>
<nav class="in-bt${entra?' entra':''}" aria-label="Inicio">${hay?bot('ib-k','seguir',cel,'Continuar mi partida',sub)+bot('ib-p','partidas',ICO('<path d="M8 4h11a1 1 0 0 1 1 1v11"/><rect x="4" y="8" width="12" height="12" rx="1.5"/><path d="M7.5 12h5M7.5 16h3"/>',23),'Mis partidas'):bot('ib-k','paNueva',ICO('<path d="M12 5v14M5 12h14"/>',30),'Nueva partida','Elegís el modo y dónde jugar')}${tiHay()?bot('ib-t2','tiAbrir',ICO('<path d="M5 8h14l1 12H4z"/><path d="M8.5 10.5V7a3.5 3.5 0 0 1 7 0v3.5"/>',23),'Tienda'):''}</nav></div>
"""+(s[j:].replace("${S.miPais?'':vElegirPais()}</div>`;\n}","""${S.miPais||S.sinElegir?'':vElegirPais()}</div>`;
}
const ptUltima=()=>PT.l.slice().sort((a,b)=>(b.t||0)-(a.t||0))[0]||null;
// partida nueva: primero el modo, después el paquete
function vModo(){
  const m=(k,n,t,ico)=>`<${k?'button':'div'} class="nm-c${k?'':' no'}"${k?` data-act="nmModo" data-v="${k}"`:''}>${ICO(ico,46)}<b>${n}</b><p>${t}</p></${k?'button':'div'}>`;
  return`<div class="inicio">${escenaEstadio()}<div class="bv-velo"></div><div class="pa"><div class="pa-cab"><button class="casa" data-act="nmVolver" aria-label="Volver">${ICO('<path d="M15 5l-7 7 7 7"/>',22)}</button><h1>¿Qué querés jugar?</h1></div><div class="nm">${m('sim','Simulador','Mirás cómo sale todo y armás tus torneos.','<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5c0 3 1.3 4.5 3.2 4.8M16 6h3c0 3-1.3 4.5-3.2 4.8"/><path d="M12 13v4M8.5 20h7M10 17h4v3h-4z"/>')}${m('mc','Mi club','Dirigís un club: equipo, fichajes y cantera.','<path d="M12 3l7 3v5c0 5-3.2 8.3-7 10-3.8-1.7-7-5-7-10V6z"/><path d="M10 5v14M14 5v14"/>')}${m('','Mi jugador','Pronto','<path d="M8.5 3L4 6l2 4 2-1v12h8V9l2 1 2-4-4.5-3c-.6 1.6-2 2.6-3.5 2.6S9.1 4.6 8.5 3z"/>')}</div></div></div>`;
}""",1))
rep("bv:null,cambiaPack:false,partidas:false,tab:'inicio'}","bv:null,cambiaPack:false,partidas:false,nm:false,modoOk:false,tab:'inicio'}")
rep("ptPoner(st);S.gid='p'+k;armarTemporada();render();","ptPoner(st);ui.modoOk=true;S.gid='p'+k;armarTemporada();render();")
rep("case'paNueva':ptNueva();return;","case'paNueva':ui.nm=true;ui.partidas=false;break;\n    case'nmVolver':ui.nm=false;ui.partidas=!!PT.l.length;break;\n    case'nmModo':ui.mcModo=v==='mc';ui.nm=false;ptNueva();return;\n    case'bvModo':ui.modoOk=false;ui.nm=true;ui.bv=null;break;")
rep("""PT.l.length?'<button class="bv-volver" data-act="partidas">Volver a mis partidas</button>':'';""","""'<button class="bv-volver" data-act="bvModo">Volver</button>';""")
rep("case'seguir':if(S.mc)","case'seguir':if(S.sinElegir){const u=ptUltima();if(u)ptEntrar(u.id);return;}if(S.mc)")
rep("case'paAbrir':ptAbrir(v);return;","case'paAbrir':ptEntrar(v);return;")
rep("async function ptNueva(){","// abre una partida y entra directo, sin volver a pasar por el inicio\nasync function ptEntrar(id){await ptAbrir(id);if(S.sinElegir||(S.gid||'p1')!==id||!S.miPais||S.mcN)return;ui.tab=S.mc?S.se.fin?'temporada':'mcSem':S.se.fin||!S.se.fecha?'temporada':'ligas';ui.conf=null;render();}\nasync function ptNueva(){")
rep("Object.assign(x,{mc:S.mc?S.mc.club:'',","Object.assign(x,{mc:S.mc?S.mc.club:'',mcn:S.mc?nombre(S.mc.club):'',")
rep("const top=Object.values(S.teams).filter(t=>!mp||t.p===mp)","const top=S.mc&&S.teams[S.mc.club]?[S.teams[S.mc.club]]:Object.values(S.teams).filter(t=>!mp||t.p===mp)")
rep("<p>${esc(x.pack)}${x.pais&&x.n?', '+esc(x.pais):''}</p>","<p>${x.mc?'Mi club':'Simulador'}, ${esc(x.pack)}</p>")
rep('value="${esc(x.n||x.pais||x.pack)}"','value="${esc(x.n||x.mcn||x.pais||x.pack)}"')
rep("<h1>Tus partidas</h1>","<h1>Mis partidas</h1>")
rep("<p>Con un paquete o con tus propios torneos. La que tenés queda guardada.</p>","<p>Elegís el modo y dónde jugar. ${PT.l.length?'La que tenés queda guardada.':''}</p>")
# los accesos viejos por modo ya no se usan
i=s.index("    case'mcIr':");j=s.index("    case'",s.index("    case'simIr':")+10);s=s[:i]+s[j:]
rep('<link rel="preload" as="image" href="escudo.webp">\n','<link rel="preload" as="image" href="escudo.webp">\n<link rel="preload" as="image" href="nombre.webp">\n')
css="""/* el inicio: el nombre entre las dos luces y los tres botones en el medio */
.in-c{position:relative;z-index:1;box-sizing:border-box;height:100vh;height:100dvh;display:flex;flex-direction:column;align-items:center;padding:21vh 24px max(14px,env(safe-area-inset-bottom))}
.in-c h1{margin:0;line-height:0;flex:none}.in-c h1::after{display:none}.in-c img{display:block;width:auto;height:min(18vh,150px)}
/* los botones llevan la inclinación, los dos tonos y el borde fino de las letras del logo; cada uno con su color */
.in-bt{display:flex;flex-direction:column;align-items:center;gap:10px;margin:auto 0 0}
.ib{--c:#6CC4F5;--d:#3FA3E2;--r:#23648F;box-sizing:border-box;position:relative;isolation:isolate;display:flex;align-items:center;width:270px;height:44px;padding:0;border:0;background:none;color:var(--texto);text-align:left;cursor:pointer;transition:transform 120ms ease-out}
.ib::before,.ib-c::before{content:"";position:absolute;inset:0;transform:skewX(-14deg);border-radius:7px}
.ib::before{z-index:-2;border:1.5px solid var(--c);background:linear-gradient(rgba(35,54,100,.88) 50%,rgba(22,36,70,.88) 50%);box-shadow:0 3px 0 var(--r);transition:box-shadow 120ms ease-out}
.ib-c{position:relative;flex:none;width:54px;height:100%;display:grid;place-items:center;color:var(--fondo)}.ib-c::before{z-index:-1;border-radius:7px 0 0 7px;background:linear-gradient(var(--c) 50%,var(--d) 50%)}
.ib-t{flex:1;min-width:0;padding:0 14px 0 16px;display:flex;flex-direction:column;gap:3px}.ib b{font:800 21px/1 var(--tit)}.ib small{font:600 12.5px/1.2 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ib small.l{font-size:11px;letter-spacing:-.01em}
.ib:active{transform:translateY(2px)}.ib:active::before{box-shadow:0 1px 0 var(--r)}.ib:focus-visible{outline:2px solid var(--texto);outline-offset:5px}
.ib-t2{--c:#F7D259;--d:#E2AE1C;--r:#8A6A12}
.ib-k{--r:#7C9F22;width:332px;height:58px;color:var(--fondo)}.ib-k::before{border-color:#EEFFC0;background:linear-gradient(#D3F768 50%,var(--lima) 50%);box-shadow:0 5px 0 var(--r)}.ib-k:active::before{box-shadow:0 2px 0 var(--r)}.ib-k b{font-size:25px}
.ib-k .ib-c{width:68px;color:var(--lima)}.ib-k .ib-c::before{background:linear-gradient(var(--panel2) 50%,var(--panel) 50%);box-shadow:inset 0 0 0 1.5px #EEFFC0}.ib-k .ib-c .dot{width:30px;height:36px;margin:0;border-radius:4px 4px 15px 15px}.ib-k .ib-c>img,.ib-k .ib-c .dot.esc{width:42px;height:44px;border-radius:0;object-fit:contain}
.ib-f{flex:none;width:13px;height:15px;margin-right:22px}.ib-k .ib-t{padding-right:8px}
@media(hover:hover){.ib:hover{transform:translateY(-1px)}.ib:hover:active{transform:translateY(2px)}}
@media(prefers-reduced-motion:no-preference){.in-bt.entra .ib{animation:ibEntra 220ms cubic-bezier(.2,.8,.2,1) backwards}.in-bt.entra .ib:nth-child(2){animation-delay:50ms}.in-bt.entra .ib:nth-child(3){animation-delay:100ms}}
@keyframes ibEntra{from{opacity:0;transform:translateX(-18px)}}
@media(max-height:350px){.in-bt{gap:9px}.ib-k{height:52px}}
@media(min-width:1000px) and (min-height:600px){.in-bt{gap:16px;margin:auto 0}.ib{width:360px;height:58px}.ib b{font-size:27px}.ib-c{width:70px}.ib-c svg{width:29px;height:29px}.ib-k{width:430px;height:78px}.ib-k b{font-size:34px}.ib small{font-size:15.5px}.ib-k .ib-c{width:92px}.ib-k .ib-c svg{width:40px;height:40px}.ib-k .ib-c .dot{width:42px;height:50px}.ib-k .ib-c>img,.ib-k .ib-c .dot.esc{width:56px;height:60px}.ib-t{padding-left:22px}.ib-f{width:17px;height:20px;margin-right:30px}}
/* partida nueva: elegir el modo */
.nm{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:auto 0;max-width:1080px;width:100%}.nm-c{box-sizing:border-box;min-height:210px;border:0;border-radius:18px;background:var(--panel);color:var(--texto);padding:18px;display:flex;flex-direction:column;align-items:flex-start;text-align:left;cursor:pointer;transition:background-color 120ms ease-out,transform 120ms ease-out}.nm-c svg{color:var(--texto2)}.nm-c b{margin-top:auto;font:800 27px/1.05 var(--tit)}.nm-c p{margin:5px 0 0;font-size:14px;line-height:1.35;color:var(--texto2);min-height:2.7em}button.nm-c:hover{background:var(--panel2)}button.nm-c:active{transform:scale(.98);background:var(--resalta)}.nm-c.no{background:rgba(23,37,72,.7);color:var(--texto2);cursor:default}
"""
i=s.index("/* Mi club: los retos */");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('inicio ok')
