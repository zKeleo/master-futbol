# Lesiones, ayudas con anuncio y tienda: se corre último, después de parche_retos.py
R='/home/claude/'
f=R+'master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
E=open(R+'scripts/miayudas.js').read()
rep("/* lo que se ve */\nconst FRANJAS","//AYUDAS\n/* lo que se ve */\nconst FRANJAS");s=s.replace("//AYUDAS\n",E)
# jugar y repetir
rep("function jugar(h,a,neutral){\n  const adv","function jugar0(h,a,neutral){\n  const adv")
rep("const penales=(a,b)=>{const ga","const penales0=(a,b)=>{const ga")
rep("ui.rCopa=null;jugarFecha();despuesDeJugar();guardar();","ui.rCopa=null;tiAntes();jugarFecha();tiDespues();despuesDeJugar();guardar();")
rep("if(mcMio(h)||mcMio(a))rtPartido(cid,h,a,gh,ga);}","if(mcMio(h)||mcMio(a)){rtPartido(cid,h,a,gh,ga);tiPartido(cid,h,a,gh,ga);}}")
rep("ecNueva();rtNueva();}","ecNueva();rtNueva();tiNueva();}")
rep("m.fuera=m.conf<18;","m.fuera=m.conf<18&&!tiTiene('jefe');")
rep("multas:'Multas'}","multas:'Multas',inversor:'Inversor'}")
# lo que se ve
rep("f.push(`<div class=\"mc-f\"><span>${esc(n.j.split('|')[0])} se lesionó. Vuelve en ${n.d} ${n.d===1?'fecha':'fechas'}</span></div>`);","f.push(tiFilaLes(n));")
rep("<div class=\"acciones\">${b}</div>`;\n}\nconst MC_TABS","<div class=\"acciones\">${tiPuede()?'<button class=\"btn\" data-act=\"tiVer\">Repetirlo</button>':''}${b}</div>`;\n}\nconst MC_TABS")
rep("Podés volver a probar en el próximo mercado.`,volver);","Podés volver a probar en el próximo mercado.`,tiOferta()+volver);")
rep("`${R.tx}. ${intentos}`,volver+","`${R.tx}. ${intentos}`,tiOferta()+volver+")
rep("<p>${cerr}</p></section>","<p>${cerr}</p>${tiOferta()}</section>")
rep("Queda ${salto?'listo':'lista'} en ${ecFe(ob)}</p>`:","Queda ${salto?'listo':'lista'} en ${ecFe(ob)}</p>${tiObra(k)}`:")
rep("t==='oj'?'Los que encuentren llegan al empezar el año':","t==='oj'?tiJuv()||'Los que encuentren llegan al empezar el año':")
rep("a==='mcAtras'||a==='rtAtras'||","a==='mcAtras'||a==='rtAtras'||a==='tiCerrar'||a==='tiEdSale'||a==='tiEdJ'||")
rep("const ini=ui.tab==='inicio';document.body","const ini=ui.tab==='inicio'||tiPant();document.body")
rep("$('#vista').innerHTML=rtCartel()?vRtFin():","$('#vista').innerHTML=tiPant()?vTi():rtCartel()?vRtFin():")
rep("  if(/^rt[A-Z]/.test(a)){","  if(/^ti[A-Z]/.test(a)){if(tiAct(a,v,id))render();return;}\n  if(/^rt[A-Z]/.test(a)){")
rep("data-v=\"armado\">Armar torneos</button></nav>","data-v=\"armado\">Armar torneos</button>${tiHay()?'<button data-act=\"tiAbrir\">Tienda</button>':''}</nav>")
rep("    case'mrcQ':case'mrcR':return;","    case'edPais':ui.ed.p=v;ui.ed.l=null;break;\n    case'mrcQ':case'mrcR':return;")
rep("if(tb==='plantel')return h+vPlantel(id);","if(tb==='plantel')return h+(edPuede()?`<button class=\"btn chico ed-a\" data-act=\"tiEdAbre\" data-v=\"${id}\">Editar jugadores</button>`:'')+vPlantel(id);")
# lugares para guardar partidas
rep(",PT_LUGARES=2;",";")
rep("  c.push(`<div class=\"pa-c mas\"><em>Pronto</em><b class=\"t\">Más lugares</b><p>Para tener más de ${PT_LUGARES} partidas a la vez.</p></div>`);","  if(!tiTiene('sin'))c.push(tiHay()?'<button class=\"pa-c mas\" data-act=\"tiAbrir\"><b class=\"t\">Más lugares</b><p>Con \"Sin anuncios\" podés tener 4 partidas a la vez.</p></button>':'<div class=\"pa-c mas\"><em>Pronto</em><b class=\"t\">Más lugares</b><p>Para tener más de 2 partidas a la vez.</p></div>');")
s=s.replace("PT_LUGARES","ptLugares()");rep("Tenés las dos partidas ocupadas.","Tenés todos los lugares ocupados.")
css="""/* ayudas, tienda y anuncios */
.ti-an{display:flex;align-items:center;gap:12px;width:100%;min-height:52px;padding:6px 14px;border:1.5px dashed var(--marca);border-radius:14px;background:none;color:var(--texto);text-align:left;cursor:pointer}.ti-an:hover{background:var(--panel2)}.ti-an svg{flex:none;color:var(--texto2)}.ti-an span{flex:1;min-width:0}.ti-an b{display:block;font:700 18px/1.1 var(--tit)}.ti-an small{display:block;margin-top:2px;font-size:12.5px;line-height:1.3;color:var(--texto2)}.ti-an em{font:800 17px/1 var(--tit)}
.mc-sub>span .ti-an{min-height:42px;padding:3px 12px}.mc-sub>span .ti-an b{font-size:16px}.mc-sub>span .ti-an em{font:400 12.5px/1 inherit;color:var(--texto2)}.ec-pie .ti-an{margin-top:7px;min-height:46px}.ec-pie .ti-an b{font-size:16px}.mrc-r .ti-an{margin-top:14px}.mrc-bs .ti-an{margin:0}
.ti-no{margin:0;min-height:44px;display:flex;align-items:center;font-size:14px;color:var(--texto2)}.mcw .btn:focus-visible,.ti-an:focus-visible,.ti-op:focus-visible,.ti-c:focus-visible{outline:2.5px solid var(--texto);outline-offset:2px}
.ti-fi{max-width:660px;margin:0 auto}.ti-mar{display:grid;grid-template-columns:1fr auto 1fr;gap:20px;align-items:center;text-align:center;padding:4px 0 8px}.ti-mar div{display:grid;justify-items:center;gap:8px}.ti-mar .dot{width:74px;height:84px;margin:0}.ti-mar b{font:700 20px/1.1 var(--tit)}.ti-mar strong{font:800 74px/1 var(--tit);white-space:nowrap}.ti-gl{display:grid;grid-template-columns:1fr 1fr;gap:130px;min-height:36px;margin-bottom:14px;text-align:center;font-size:13px;line-height:1.35;color:var(--texto2)}.ti-fi .ti-no{justify-content:center}
.ti-le{display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:14px}.ti-le section:first-child{display:grid;gap:8px;align-content:start}.ti-op{display:flex;align-items:center;gap:14px;min-height:64px;padding:7px 16px;border:2px solid transparent;border-radius:14px;background:var(--panel2);color:var(--texto);text-align:left;cursor:pointer}.ti-op span{flex:1}.ti-op b{display:block;font:700 19px/1.1 var(--tit)}.ti-op small{display:block;margin-top:2px;font-size:13px;color:var(--texto2)}.ti-op em{font:800 18px/1 var(--tit)}.ti-op[aria-pressed=true]{background:var(--resalta);border-color:var(--texto)}.ti-op:disabled{opacity:.55;cursor:default}
.ti-oc{display:flex;align-items:center;gap:10px;min-height:44px;margin-left:auto;padding:0;border:0;background:none;color:var(--texto2);font-size:13px;cursor:pointer}.ti-oc i{position:relative;width:44px;height:26px;border-radius:99px;background:var(--panel2)}.ti-oc i::after{content:'';position:absolute;left:3px;top:3px;width:20px;height:20px;border-radius:50%;background:var(--texto2);transition:transform 140ms ease-out}.ti-oc[aria-checked=true] i{background:var(--marca)}.ti-oc[aria-checked=true] i::after{transform:translateX(18px);background:var(--texto)}
.ti-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}.ti-g h2{margin:0 0 7px;font:700 18px/1 var(--tit)}.ti-c{display:grid;grid-template-columns:34px minmax(0,1fr) auto;gap:14px;align-items:center;width:100%;min-height:70px;margin:0 0 7px;padding:7px 14px;border:0;border-radius:14px;background:var(--panel);color:var(--texto);text-align:left;cursor:pointer}.ti-c:hover:enabled{background:var(--panel2)}.ti-c svg{color:var(--texto2)}.ti-c b{display:block;font:700 19px/1.1 var(--tit)}.ti-c small{display:block;margin-top:2px;font-size:12.5px;line-height:1.3;color:var(--texto2)}.ti-c em{padding:11px 12px;border:1.5px solid var(--texto);border-radius:10px;font:800 17px/1 var(--tit);white-space:nowrap}.ti-c:disabled{cursor:default}.ti-c:disabled em{border-color:var(--marca);color:var(--texto2)}
.ti-pi{display:flex;align-items:center;gap:12px;min-height:46px;padding:0 2px;font-size:12.5px;line-height:1.4;color:var(--texto2)}.ti-pi svg{flex:none}.ti-pi b{display:block;font-size:14px;color:var(--texto)}.ti-pi span{flex:1}.ti-pi.pr{padding:4px 6px 4px 14px;border-radius:14px;background:var(--resalta)}
.ed-a{margin:0 0 10px}.ed-g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.ed-g .mc-p{align-self:start}.ed-l{display:flex;flex-direction:column;gap:6px;height:calc(100vh - 72px);height:calc(100dvh - 72px);margin-bottom:-10px;overflow:hidden auto;scrollbar-width:thin;overscroll-behavior:contain;padding-bottom:12px}.ed-l button{flex:none;display:grid;grid-template-columns:30px minmax(0,1fr) auto;gap:10px;align-items:center;min-height:50px;padding:2px 14px;border:2px solid transparent;border-radius:12px;background:var(--panel2);color:var(--texto);text-align:left;cursor:pointer}.ed-l i{font:700 17px/1 var(--tit);color:var(--texto2);text-align:center}.ed-l b{display:block;font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ed-l small{display:block;font-size:12px;color:var(--texto2)}.ed-l em{font:800 21px/1 var(--tit)}.ed-l [aria-pressed=true]{background:var(--resalta);border-color:var(--texto)}
.ed-h{display:flex;align-items:baseline;justify-content:space-between;gap:10px}.ed-h h2{margin:0 0 4px;font:800 24px/1 var(--tit)}.ed-h span{flex:none;font-size:13px;color:var(--texto2)}.ed-n{display:grid;grid-template-columns:minmax(0,1fr) 46px minmax(58px,auto) 46px;gap:4px;align-items:center;min-height:60px;border-top:1px solid var(--linea)}.ed-h+.ed-n{border-top:0}.ed-n b{display:block;font:700 18px/1.1 var(--tit)}.ed-n small{font-size:12.5px;color:var(--texto2)}.ed-n strong{font:800 30px/1 var(--tit);text-align:center;white-space:nowrap}.ed-n button{height:46px;padding:0;border:1.5px solid var(--marca);border-radius:12px;background:var(--panel2);color:var(--texto);font:700 22px/1 var(--tit);cursor:pointer;touch-action:manipulation;user-select:none;-webkit-user-select:none}.ed-n button:active{background:var(--resalta)}.ed-av{margin:0;min-height:18px;font-size:12.5px;color:var(--texto2)}.ed-b{display:flex;gap:10px;margin-top:4px}.ed-b .btn{flex:1}
.ti-ad{position:fixed;inset:0;z-index:99;display:grid;place-items:center;background:#05080F}.ti-ad div{text-align:center;padding:24px}.ti-ad b{font:800 34px/1 var(--tit)}.ti-ad p{margin:10px 0 18px;color:var(--texto2)}
@media(max-width:700px){.ti-le,.ti-g,.ed-g{grid-template-columns:minmax(0,1fr)}.ed-l{height:40vh}.ti-gl{gap:40px}}
@media(max-height:480px){.ti-c{min-height:66px;margin-bottom:6px}.ti-le .ti-op{min-height:61px}}
"""
i=s.index("/* Mi club: los retos */");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('ayudas ok')
