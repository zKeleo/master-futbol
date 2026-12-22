# La pantalla de inicio: el nombre del logo entre las dos luces y tres botones (continuar, mis partidas, tienda).
# El modo se elige al crear una partida nueva. Se corre último.
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("if(enBienvenida()){setTimeout(bvPreguntar);return vBienvenida();}","if(ui.nm)return vModo();\n  if(enBienvenida()&&(ui.modoOk||ui.cambiaPack)){setTimeout(bvPreguntar);return vBienvenida();}")
i=s.index("  const se=S.se,d=comp(ui.liga),L=se.ligas[ui.liga],nh=S.hist.length;\n  const estado=");j=s.index("${S.miPais?'':vElegirPais()}</div>`;\n}",i)
s=s[:i]+r"""  // la última partida: la que está abierta o, si quedó una a medio crear, la última que se jugó
  const x=S.sinElegir?ptUltima():null,hay=!S.sinElegir||!!x,se=S.se,mc=x?x.mc:S.mc,g=x||PT.l.find(p=>p.id===(S.gid||'p1'))||{};
  const n=mc?x?x.mcn||g.pais||g.pack:nombre(S.mc.club):g.n||g.pais||g.pack||S.pack.nombre,fin=x?x.fin:se.fin,fe=x?x.f:se.fecha,tot=x?x.tot:se.total;
  const sub=`${esc(n)}, ${mc?'Mi club':'Simulador'}, ${fin?'temporada terminada':fe?`fecha ${fe} de ${tot}`:'por empezar'}`;
  return `<div class="inicio">${escenaEstadio()}
<div class="in-c"><h1><img src="nombre.webp" alt="Master Fútbol" width="1000" height="309"></h1>
<nav class="in-bt" aria-label="Inicio">${hay?`<button class="btn prim" data-act="seguir"><b>Continuar mi partida</b><small>${sub}</small></button><button data-act="partidas">Mis partidas</button>`:'<button class="btn prim" data-act="paNueva"><b>Nueva partida</b></button>'}${tiHay()?'<button data-act="tiAbrir">Tienda</button>':''}</nav></div>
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
rep('<link rel="preload" as="image" href="carga.webp">\n','<link rel="preload" as="image" href="carga.webp">\n<link rel="preload" as="image" href="nombre.webp">\n')
css="""/* el inicio: el nombre entre las dos luces y los tres botones en el medio */
.in-c{position:relative;z-index:1;box-sizing:border-box;height:100vh;height:100dvh;display:flex;flex-direction:column;align-items:center;padding:21vh 24px max(14px,env(safe-area-inset-bottom))}
.in-c h1{margin:0;line-height:0;flex:none}.in-c h1::after{display:none}.in-c img{display:block;width:auto;height:min(18vh,150px)}
.in-bt{display:flex;flex-direction:column;gap:10px;width:min(100%,380px);margin:auto 0}
.in-bt button{min-height:50px;width:100%;padding:0 18px;border:1px solid var(--marca);border-radius:14px;background:var(--panel);color:var(--texto);font:700 20px/1 var(--tit);cursor:pointer;transition:background-color 120ms ease-out,transform 120ms ease-out}.in-bt button:hover{background:var(--panel2)}.in-bt button:active{transform:translateY(2px)}
.in-bt .btn.prim{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;min-height:62px;border:0;background:var(--lima);color:var(--fondo);box-shadow:0 5px 0 #8FB22C;margin-bottom:4px}.in-bt .btn.prim:active{box-shadow:0 2px 0 #8FB22C;transform:translateY(3px)}.in-bt .prim b{font:800 23px/1 var(--tit)}.in-bt .prim small{max-width:100%;font:500 13px/1.25 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
@media(max-height:350px){.in-bt{gap:8px}.in-bt button{min-height:44px}.in-bt .btn.prim{min-height:56px}}
@media(min-width:1000px) and (min-height:600px){.in-bt{gap:14px;width:460px}.in-bt button{min-height:62px;font-size:24px}.in-bt .btn.prim{min-height:80px}.in-bt .prim b{font-size:29px}.in-bt .prim small{font-size:15px}}
/* partida nueva: elegir el modo */
.nm{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:auto 0;max-width:1080px;width:100%}.nm-c{box-sizing:border-box;min-height:210px;border:0;border-radius:18px;background:var(--panel);color:var(--texto);padding:18px;display:flex;flex-direction:column;align-items:flex-start;text-align:left;cursor:pointer;transition:background-color 120ms ease-out,transform 120ms ease-out}.nm-c svg{color:var(--texto2)}.nm-c b{margin-top:auto;font:800 27px/1.05 var(--tit)}.nm-c p{margin:5px 0 0;font-size:14px;line-height:1.35;color:var(--texto2);min-height:2.7em}button.nm-c:hover{background:var(--panel2)}button.nm-c:active{transform:scale(.98);background:var(--resalta)}.nm-c.no{background:rgba(23,37,72,.7);color:var(--texto2);cursor:default}
"""
i=s.index("/* Mi club: los retos */");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('inicio ok')
