# La economía de Mi club: se corre después de parche_jug.py y parche_mc.py (antes o después de parche_merc.py)
R='/home/claude/'
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
E=open(R+'scripts/mieconomia.js').read()+open(R+'scripts/micontrol.js').read()
rep("/* lo que se ve */\nconst FRANJAS","//ECONOMIA\n/* lo que se ve */\nconst FRANJAS");s=s.replace("//ECONOMIA\n",E)
# la plata que antes se inventaba
rep("if(m.club===h)m.plata+=Math.round(valorJug(m.club)*.0016);","ecPartido(cid,h,a,d);")
rep("m.plata=Math.round((m.plata*.5+mcCaja(m.club))/5e4)*5e4;","")
rep("  const add=(t,pos)=>{if(S.teams[t]&&!usados.has(t))","  if(c.p==='INT'&&fpFuera())usados.add(fpFuera());\n  const add=(t,pos)=>{if(S.teams[t]&&!usados.has(t))")
# los momentos del año
rep("mcDespues();mrcFecha();","mcDespues();mrcFecha();ecFecha();")
rep("if(S.mc)mcCierre(h);","if(S.mc){mcCierre(h);ecCierre(h);}")
rep("if(S.mc)mcNueva();","if(S.mc){mcNueva();ecNueva();}")
# lo que hacen las instalaciones en otras partes
rep(".011*(",".011*ecMedico()*(")
rep("*9);m.les","*9*ecMedico());m.les")
rep("function juvenil(L,T,p,ob=T.lv){","function juvenil(L,T,p,ob=T.lv){const ca=ecCantera(T);ob+=ca;")
rep("Math.random()<.012*(","Math.random()<.012*(1+ca*.5)*(")
# lo que se ve
rep("mcClub:vMcClub,","mcClub:vEcClub,")
rep("${plata(m.plata)}</b><small>para fichar</small>","${ecP(m.plata)}</b><small>${m.plata<0?'en rojo':'para fichar'}</small>")
rep("const p=mcPos(t);f.push(","f.unshift(...ecAvisos());const p=mcPos(t);f.push(")
rep("    case'mcAuto':","""    case'ecVer':ui.tab='mcClub';ui.ecV=v;ui.conf=null;scrollTo(0,0);break;
    case'ecK':ui.ecK=v;ui.conf=null;break;
    case'ecObra':return confirmar('obra'+v,()=>{ecObra(v);guardar();});
    case'mcAuto':""")
css="""/* Mi club: instalaciones y cuentas */
.ec-cab{display:flex;align-items:center;gap:16px;margin:0 0 10px}.ec-cab p{margin:0 0 0 auto;font-size:13px;line-height:1.3;color:var(--texto2);text-align:right}.ec-cab p b{font:800 17px/1 var(--tit);white-space:nowrap;margin-left:6px}.ec-seg{display:flex;flex:none;background:var(--panel2);border-radius:99px;padding:3px}.ec-seg button{min-height:44px;margin:-2px 0;padding:0 16px;border:0;border-radius:99px;background:none;color:var(--texto);font:600 14px system-ui,sans-serif;white-space:nowrap;cursor:pointer;transition:background var(--rapida)}.ec-seg button[aria-pressed=true]{background:var(--texto);color:var(--fondo)}
.ec-ins{display:grid;grid-template-columns:minmax(0,1.32fr) minmax(0,1fr);gap:14px}.ec-gr{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:6px}.ec-gr button{display:flex;flex-direction:column;justify-content:center;gap:2px;min-height:64px;padding:6px 14px;border:2px solid transparent;border-radius:12px;background:var(--panel2);color:var(--texto);text-align:left;cursor:pointer;transition:background var(--rapida)}.ec-gr button[aria-pressed=true]{background:var(--resalta);border-color:var(--texto)}.ec-gr b{font:700 17px/1.1 var(--tit)}.ec-gr small{font-size:12.5px;line-height:1.25;color:var(--texto2)}.ec-gr p{margin:0;padding:0 16px;display:flex;flex-direction:column;justify-content:center}.ec-gr p b{font:800 21px/1.1 var(--tit)}
.ec-niv{display:flex;gap:4px;margin-top:4px}.ec-niv u{flex:1;height:6px;border-radius:9px;background:var(--marca)}.ec-niv .si{background:var(--texto)}
.ec-det{display:flex;flex-direction:column;padding:12px 16px}.ec-det h2{margin:0 0 2px;font-size:20px}.ec-pie{margin-top:auto}.ec-pie .btn{width:100%}.ec-pie small{display:block;margin-top:5px;font-size:12.5px;line-height:1.3;color:var(--texto2)}.ec-obra{margin:0;font-size:13px;color:var(--texto2)}.ec-obra b{display:block;font:700 18px/1.2 var(--tit);color:var(--texto)}
.ec-ll{width:56px}.ec-cu{display:grid;grid-template-columns:236px minmax(0,1fr) minmax(0,1fr);gap:12px}.ec-cu .mc-p{padding:12px 14px}.ec-an{display:flex;flex-direction:column;background:var(--resalta);border-radius:14px;padding:12px 14px}.ec-an h2{margin:0;font:700 17px/1.1 var(--tit)}.ec-g{font:800 32px/1 var(--tit);margin:8px 0 8px;white-space:nowrap}.ec-an p{margin:auto 0 0;padding-top:10px;font-size:14px;line-height:1.4}.ec-an p b{white-space:nowrap}
.ec-2{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:4px 8px;align-items:center;font-size:13px}.ec-2 .num,.ec-r .num{font:800 17px/1 var(--tit);text-align:right;white-space:nowrap}.ec-2 i,.ec-r i{height:6px}.ec-2 u,.ec-r u{display:block;height:6px;border-radius:9px}.ec-cu .en{background:var(--sube)}.ec-cu .sa{background:var(--baja)}
.ec-r{display:grid;grid-template-columns:96px minmax(0,1fr) 78px;gap:8px;align-items:center;min-height:30px;border-top:1px solid var(--linea);font-size:13.5px}.ec-r:nth-child(2){border-top:0}.ec-his td.r,.ec-his th.r{width:auto}
.fp{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:14px}.fp .mc-p{padding:12px 16px}.fp h2{margin:0 0 4px;font-size:17px}.fp p{margin:8px 0 0;font-size:13.5px;line-height:1.4;color:var(--texto2)}.fp p b{color:var(--texto);white-space:nowrap}.fp-g{display:flex;align-items:baseline;gap:10px;font-size:14px;color:var(--texto2)}.fp-g b{font:800 42px/1 var(--tit);color:var(--texto)}.fp-g .bj{color:var(--baja)}
.fp-r{position:relative;height:14px;margin:28px 0 12px;border-radius:99px;background:var(--marca)}.fp-r u{position:absolute;left:0;top:0;bottom:0;border-radius:99px;background:var(--texto)}.fp-r .sa{background:var(--baja)}.fp-r i{position:absolute;top:-5px;width:3px;height:24px;margin-left:-1px;border-radius:2px;background:var(--campeon)}.fp-r em{position:absolute;top:-24px;font-style:normal;font-size:12.5px;color:var(--texto);white-space:nowrap;transform:translateX(-50%)}
.fp-p{display:grid;grid-template-columns:20px 1fr;gap:10px;padding:8px 0;border-top:1px solid var(--linea);font-size:13.5px;line-height:1.35;color:var(--texto2)}h2+.fp-p{border-top:0}.fp-p b{font:800 19px/1 var(--tit)}.fp-p.si{color:var(--texto);font-weight:600}.fp-of{display:block;color:var(--baja)}
@media(max-width:700px){.fp,.ec-ins,.ec-cu{grid-template-columns:minmax(0,1fr)}}
@media(max-height:480px){.ec-cab{margin:-8px 0 8px}.ec-gr{gap:5px}.ec-gr button{min-height:62px;padding:4px 14px}.ec-det{padding:9px 16px}.ec-det .mc-f{min-height:42px;padding:2px 0}.ec-cu .mc-p{padding:10px 14px 8px}.ec-r{min-height:28px}}
@media(min-width:1000px) and (min-height:600px){.ec-gr{gap:10px}.ec-gr button{min-height:104px;padding:12px 18px;gap:4px}.ec-gr b{font-size:21px}.ec-gr small{font-size:14px}.ec-niv{margin-top:8px}.ec-niv u{height:8px}.ec-cu{grid-template-columns:300px minmax(0,1fr) minmax(0,1fr)}.ec-g{font-size:42px}.ec-r{min-height:42px;font-size:15px;grid-template-columns:110px minmax(0,1fr) 90px}.ec-cu .mc-p,.ec-an{padding:16px 18px}}
"""
rep("/* el inicio y la bienvenida quedan fijos:",css+"/* el inicio y la bienvenida quedan fijos:")
open(f,'w').write(s);print('eco ok')
