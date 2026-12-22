import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
M=open('/home/claude/scripts/miclub.js').read()
rep("/* lo que se ve */\nconst FRANJAS","//MICLUB\n/* lo que se ve */\nconst FRANJAS");s=s.replace("//MICLUB",lambda m:M) if False else s.replace("//MICLUB",M)
# partidos
rep("  const d=(S.teams[h].lv+adv-S.teams[a].lv)/100;\n  return [poisson(1.25*Math.exp(k*d)),poisson(1.25*Math.exp(-k*d))];","  const d=(nvP(h)+adv-nvP(a))/100;if(S.mc&&(S.mc.club===h||S.mc.club===a))return mcGoles(h,a,d,k).map(poisson);\n  return [poisson(1.25*Math.exp(k*d)),poisson(1.25*Math.exp(-k*d))];")
rep("function goleada(cid,h,a,gh,ga){\n","function goleada(cid,h,a,gh,ga){\n  if(S.mc)mcPartido(cid,h,a,gh,ga);\n")
rep("  const f=++se.fecha;\n","  const f=++se.fecha;if(S.mc)mcAntes();\n")
rep("  if(se.fecha>=se.total)cerrarTemporada();\n}","  if(S.mc)mcDespues();\n  if(se.fecha>=se.total)cerrarTemporada();\n}")
rep("S.hist.push(h);const lv0=","S.hist.push(h);if(S.mc)mcCierre(h);const lv0=")
rep("mercadoJugadores(S.lvAntes);delete S.lvAntes;}armarTemporada();","mercadoJugadores(S.lvAntes);delete S.lvAntes;}armarTemporada();if(S.mc)mcNueva();")
rep("  if(S.jug&&S.jug[tid]&&S.jug[tid].length)return plantelGol(tid);","  if(mcMio(tid))return mcPlantel();\n  if(S.jug&&S.jug[tid]&&S.jug[tid].length)return plantelGol(tid);")
rep("  const lado=(tid,n)=>{const P=plantel(tid,y),tot=P.reduce((s,p)=>s+p.w,0),out=[];","  const lado=(tid,n)=>{let P=plantel(tid,y);const out=[];if(mcMio(tid)){const q=S.mc.al[mcClave(cid,a,b,ga,gb)];if(q)P=P.map((p,i)=>q.includes(i)?p:{...p,w:0});if(!P.length)return out;}const tot=P.reduce((s,p)=>s+p.w,0);")
rep("pj=Math.min(n,Math.max(pj,Math.ceil(g*.7)));","pj=Math.min(n,Math.max(pj,Math.ceil(g*.7)));if(mcMio(tid))pj=S.mc.pj[jk(j)]||0;")
# el mercado no toca a tu club: eso lo decidís vos
rep("for(const t of shuffle(ids.slice())){const T=S.teams[t],","for(const t of shuffle(ids.slice())){if(mcMio(t))continue;const T=S.teams[t],")
rep("if(j[2]!==pu||f===t||","if(j[2]!==pu||f===t||mcMio(f)||")
rep("const g=ob-fuerzaJ(L),a=Math.sign(g)*Math.min(Math.abs(g)*.6,2.2);","const g=mcMio(t)?0:ob-fuerzaJ(L),a=Math.sign(g)*Math.min(Math.abs(g)*.6,2.2);")
# entrar y moverse
rep("function vTop(){\n","function vTop(){\n  if(S.mc)return vMcTop();\n")
rep("const vTabs=()=>TABS.map(","const vTabs=()=>(S.mc?MC_TABS:TABS).map(")
rep("equipos:vEquipos,armado:vArmado}[ui.tab])()","equipos:vEquipos,armado:vArmado,mcSem:vMcSem,mcEq:vMcEq,mcClub:vMcClub}[ui.tab])()")
rep("  if(enBienvenida()){setTimeout(bvPreguntar);return vBienvenida();}\n","  if(enBienvenida()){setTimeout(bvPreguntar);return vBienvenida();}\n  if(S.mcN)return vMcNuevo();\n")
rep("document.body.classList.toggle('en-inicio',ini);","document.body.classList.toggle('en-inicio',ini);document.body.classList.toggle('con-mc',!!S.mc);")
rep("/></svg>',46),'Jugando',true)}" if False else "ICO('<path d=\"M12 3l7 3v5c0 5-3.2 8.3-7 10-3.8-1.7-7-5-7-10V6z\"/><path d=\"M10 5v14M14 5v14\"/>',46),'Pronto',false)","ICO('<path d=\"M12 3l7 3v5c0 5-3.2 8.3-7 10-3.8-1.7-7-5-7-10V6z\"/><path d=\"M10 5v14M14 5v14\"/>',46),S.mc?'Jugando':PT.l.some(p=>p.mc)?'Seguir':'Nuevo',!!S.mc,'mcIr')")
rep(",46),'Jugando',true)}",",46),S.mc?'Abrir':'Jugando',!S.mc,'simIr')}")
rep("const modo=(n,ico,tag,activo)=>`<div class=\"modo2${activo?' activo':''}\"${activo?' data-act=\"seguir\" role=\"button\" tabindex=\"0\"':''}>","const modo=(n,ico,tag,activo,act)=>`<div class=\"modo2${activo?' activo':act?' listo':''}\"${act?` data-act=\"${act}\" role=\"button\" tabindex=\"0\"`:''}>")
rep("case'seguir':ui.tab=S.se.fin","case'seguir':if(S.mc){ui.tab=S.se.fin?'temporada':'mcSem';break;}ui.tab=S.se.fin")
rep("Object.assign(x,{pack:S.pack.nombre,","Object.assign(x,{mc:S.mc?S.mc.club:'',pack:S.pack.nombre,")
rep("else if(L&&se.fecha&&d){const t=posiciones(ui.liga);","else if(S.mc){const p=mcPos(S.mc.club);dato=`<div class=\"ini-dato\">${dot(S.mc.club)}<div><span>${esc(S.mc.dt.n)} dirige a</span><b>${esc(nombre(S.mc.club))}</b></div>${p?`<em class=\"num\">${p[0]}.º</em>`:''}</div>`;}\n  else if(L&&se.fecha&&d){const t=posiciones(ui.liga);")
rep("function bvTermina(){ui.bv=null;","function bvTermina(){ui.bv=null;if(ui.mcModo&&S.jug)S.mcN=1;")
i=s.index("const c=cont" ) if False else None
rep("    case'seguir':if(S.mc)","""    case'mcIr':if(S.mc){ui.tab=S.se.fin?'temporada':'mcSem';break;}{const x=PT.l.find(p=>p.mc);if(x){ptAbrir(x.id).then(()=>{if(S.mc){ui.tab='mcSem';render();}});return;}}
      if(PT.l.length>=PT_LUGARES&&!S.sinElegir){ui.partidas=true;alert('Tenés las dos partidas ocupadas. Borrá una para empezar Mi club.');break;}ui.mcModo=true;ptNueva();return;
    case'simIr':if(!S.mc){ui.tab=S.se.fin||!S.se.fecha?'temporada':'ligas';break;}{const x=PT.l.find(p=>!p.mc);if(x){ptAbrir(x.id);return;}ui.mcModo=false;ptNueva();return;}
    case'mcSalir':ui.partidas=true;break;
    case'mcAtras':if(v){ui.mcn.paso='dt';}else{delete S.mcN;ui.mcn=null;ui.tab='temporada';}break;
    case'mcAClub':{const D=ui.mcn.dt;if(!D.n.trim()){const i=$('.mc-form input');if(i)i.focus();return;}D.y=S.year;ui.mcn.paso='club';break;}
    case'mcCara':{const D=ui.mcn.dt;D.c=(D.c+(+v)+DTS.length)%DTS.length;break;}
    case'mcOr':ui.mcn.dt.o=v;break;
    case'mcLiga':ui.mcn.l=v;ui.mcn.t=null;break;
    case'mcClub':ui.mcn.t=v;break;
    case'mcFirma':{const otro=!!S.mc;mcFirmar(ui.mcn.t);if(otro){nuevaTemporada();ui.tab='mcSem';}scrollTo(0,0);guardarYa();break;}
    case'mcBuscar':S.mcN=1;ui.mcn={paso:'club',dt:S.mc.dt,p:S.teams[S.mc.club].p};ui.tab='inicio';break;
    case'mcSigue':ui.libro=false;ui.tab='mcSem';scrollTo(0,0);break;
    case'mcCambiar':ui.mcSel=+v;ui.tab='mcEq';break;
    case'mcJu':{const i=+v,m=S.mc;if(ui.mcSel===i)ui.mcSel=null;else if(ui.mcSel!=null){[m.on[i],m.on[ui.mcSel]]=[m.on[ui.mcSel],m.on[i]];ui.mcSel=null;guardar();}else ui.mcSel=i;break;}
    case'mcSup':if(ui.mcSel!=null){S.mc.on[ui.mcSel]=v;ui.mcSel=null;guardar();}break;
    case'mcFor':S.mc.f=v;ui.mcSel=null;mcMejores();guardar();break;
    case'mcAuto':ui.mcSel=null;mcMejores();guardar();break;
    case'seguir':if(S.mc)""")
rep("    case'nVarias':ui.nVarias=+v;break;","    case'nVarias':ui.nVarias=+v;break;\n    case'mcN':ui.mcn.dt.n=v.trim().slice(0,24);return;\n    case'mcP':ui.mcn.dt.p=v;ui.mcn.p=v;return;\n    case'mcE':ui.mcn.dt.e=+v;return;\n    case'mcS':ui.mcn.dt.es=v;return;\n    case'mcPais':ui.mcn.p=v;ui.mcn.l=ui.mcn.t=null;break;")
css='''/* Mi club */
.mc-top{display:flex;align-items:center;gap:12px;margin:0 0 10px}.mc-top h1{margin:0;font:800 26px/1 var(--tit)}.mc-top .btn.prim{margin-left:auto}
.mcw{position:absolute;inset:0;padding:10px max(3vw,16px);overflow:hidden auto;scrollbar-width:none;background:var(--fondo);z-index:3}
.mc-dt{display:grid;grid-template-columns:232px 212px minmax(0,1fr);gap:14px}.mc-foto{position:relative;border-radius:18px;overflow:hidden;min-height:308px}.mc-foto>svg{position:absolute;inset:0;width:100%;height:100%}.mc-foto button{position:absolute;top:50%;width:44px;height:44px;margin-top:-22px;border-radius:50%;border:0;background:rgba(14,26,54,.72);color:var(--texto);display:grid;place-items:center;cursor:pointer}
.mc-form label{display:block;margin:0 0 11px}.mc-form label:last-child{margin:0}.mc-form span,.mc-or>span{display:block;font-size:12.5px;color:var(--texto2);margin:0 0 5px}.mc-form input,.mc-form select,.mc-filtro select{width:100%;min-height:44px;padding:0 14px;border:1px solid var(--marca);border-radius:12px;background:var(--fondo);font-size:16px;font-weight:600}
.mc-or{display:grid;gap:8px;align-content:start}.mc-or>span{margin:0 0 -3px}.mc-or button{display:flex;flex-direction:column;justify-content:center;min-height:62px;padding:7px 14px;border:2px solid transparent;border-radius:12px;background:var(--panel2);color:var(--texto);text-align:left;cursor:pointer;transition:background var(--rapida)}.mc-or b{font:700 18px/1.1 var(--tit)}.mc-or small{font-size:12.5px;line-height:1.3;color:var(--texto2);margin-top:2px}.mc-or button[aria-pressed=true],.mc-c[aria-pressed=true]{background:var(--resalta);border-color:var(--texto)}
.mc-filtro{display:flex;gap:10px;align-items:center;margin:0 0 12px}.mc-filtro select{width:auto;flex:none;border-radius:99px;font-size:14px}.mc-filtro .chips{margin:0}
.mc-clubes{display:flex;gap:12px;overflow:auto hidden;scrollbar-width:none;margin:0 calc(-1*max(3vw,16px));padding:0 max(3vw,16px) 6px}.mc-c{flex:none;width:176px;min-height:248px;border:2px solid transparent;border-radius:16px;background:var(--panel);color:var(--texto2);display:flex;flex-direction:column;align-items:flex-start;gap:3px;padding:14px;text-align:left;font-size:13px;line-height:1.35;cursor:pointer;transition:background var(--rapida)}.mc-c .dot{width:50px;height:58px}.mc-c b{font:800 22px/1 var(--tit);color:var(--texto);margin-top:8px}.mc-c i.num{font:800 24px/1 var(--tit);color:var(--texto)}.mc-c em{font-style:normal;margin-top:auto;color:var(--texto);font-weight:600}.mc-c em small,.mc-f small{display:block;font-weight:400;font-size:12px;color:var(--texto2)}.mc-c:disabled{cursor:default}.mc-c:disabled .dot,.mc-c:disabled b,.mc-c:disabled span{opacity:.5}
.con-mc .top{flex-wrap:nowrap}.mc-yo{display:flex;align-items:center;gap:10px;padding:0;border:0;background:none;color:var(--texto);text-align:left;cursor:pointer}.mc-yo .dot{width:34px;height:40px}.mc-yo b{display:block;font:800 21px/1 var(--tit)}.mc-yo small,.mc-pl small{display:block;font-size:12.5px;color:var(--texto2);margin-top:3px}.mc-pl{margin-left:auto;text-align:right;white-space:nowrap}.mc-pl b{font:800 21px/1 var(--tit)}.con-mc .top .acciones{margin:0}
.mc-p{background:var(--panel);border-radius:14px;padding:14px 16px}.mc-p h2{margin:0 0 8px;font:700 17px/1.1 var(--tit)}
.mc-sem,.mc-cl{display:grid;grid-template-columns:minmax(0,1.28fr) minmax(0,1fr);gap:14px;align-items:stretch}.mc-sem .mc-p{min-height:236px}.mc-sem .mc-p:first-child{display:flex;flex-direction:column}.mc-cl{grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:start}
.mc-duelo{display:grid;grid-template-columns:minmax(0,1fr) auto minmax(0,1fr);align-items:center;gap:6px;margin:auto 0}.mc-duelo em{font:800 24px/1 var(--tit);font-style:normal;color:var(--texto2)}.mc-duelo button{border:0;background:none;color:var(--texto);cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:3px;padding:0}.mc-duelo .dot{width:62px;height:72px;margin-bottom:4px}.mc-duelo b{font:800 20px/1.05 var(--tit);text-align:center}.mc-duelo small{font-size:12.5px;color:var(--texto2)}
.mc-fo{display:flex;gap:3px;min-height:18px;margin-top:4px}.mc-fo i{width:20px;height:18px;border-radius:4px;background:var(--panel2);font:700 12px/18px var(--tit);text-align:center}.mc-fo .G{color:var(--sube)}.mc-fo .P{color:var(--baja)}
.mc-f{display:flex;align-items:center;gap:10px;justify-content:space-between;min-height:44px;padding:4px 0;border-top:1px solid var(--linea);font-size:14px;line-height:1.3}.mc-p h2+.mc-f{border-top:0}.mc-f .cl{display:flex;gap:10px;align-items:center}.mc-f .cl .dot{width:24px;height:28px;margin:0}.mc-f .btn{flex:none}.mc-bar{flex:none;width:96px;height:8px;border-radius:9px;background:var(--panel2);overflow:hidden}.mc-bar u{display:block;height:100%;background:var(--texto);border-radius:9px}
.mc-eq{display:grid;grid-template-columns:minmax(0,1fr) 262px;gap:10px 14px}.cancha{position:relative;border-radius:14px;overflow:hidden;background:#1F6B45;height:clamp(206px,calc(100vh - 192px),560px)}.cancha svg.f{position:absolute;inset:0;width:100%;height:100%}.circ{position:absolute;left:50%;top:50%;width:14%;aspect-ratio:1;border:1.600px solid rgba(242,244,248,.38);border-radius:50%;transform:translate(-50%,-50%)}
.ju{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;width:92px;min-height:44px;padding:0;border:0;background:none;color:var(--texto);cursor:pointer}.ju span{font:600 12px/1.15 system-ui,sans-serif;margin-top:1px;white-space:nowrap;text-shadow:0 1px 0 #0B3A24}.ju em{font:800 13px/1 var(--tit);font-style:normal}.ju .can{color:#FFD7A0}.ju.sel .cam{outline:2.500px solid var(--texto);outline-offset:2px;border-radius:9px}.ju.sel span{margin-top:6px}
.mc-sup{display:flex;flex-direction:column;gap:8px;min-height:0;height:clamp(206px,calc(100vh - 192px),560px)}.mc-sup .chips{margin:0;flex:none}.mc-sup .mc-p{padding:10px 4px 4px;flex:1;min-height:0;display:flex;flex-direction:column}.mc-sup h2{margin:0 12px 6px}.mc-lista{overflow:hidden auto;scrollbar-width:thin}.mc-lista .jf{grid-template-columns:28px minmax(0,1fr) 34px 30px;padding:0 10px;font-size:13.5px;min-height:44px}.mc-lista .jf small{display:block;font-size:12px;color:var(--baja)}.mc-lista .jf .e{font-size:12px}.mc-lista .jf:disabled{cursor:default}
.mc-pie{grid-column:1/-1;display:flex;align-items:center;gap:16px;font-size:14px}.mc-pie b{font-size:20px}.mc-pie .btn{margin-left:auto}.mc-pie .suave{color:var(--texto2);font-size:13px}
.mc-dtc{display:flex;gap:12px;align-items:center;margin-bottom:8px}.mc-dtc h2{font:800 22px/1.05 var(--tit)!important;margin:0!important}.mc-dtc p{margin:2px 0 0;font-size:13px;color:var(--texto2)}.mc-cara{width:58px;height:66px;border-radius:12px;overflow:hidden;flex:none}.mc-cara svg{width:100%;height:100%;display:block}.mc-h{font:700 19px/1 var(--tit);margin:20px 0 4px}
.modo2.listo{cursor:pointer}
@media(max-width:700px){.mc-dt,.mc-sem,.mc-cl,.mc-eq{grid-template-columns:minmax(0,1fr)}}
@media(min-width:1000px) and (min-height:600px){.ju .cam{width:64px;height:auto}.ju span{font-size:14px}.ju em{font-size:17px}.ju{width:130px}.mc-eq{grid-template-columns:minmax(0,1fr) 330px}}
'''
rep("/* el inicio y la bienvenida quedan fijos:",css+"/* el inicio y la bienvenida quedan fijos:")
open(f,'w').write(s);print('mc ok')
