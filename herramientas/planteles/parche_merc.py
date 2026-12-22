# El mercado de Mi club. Va después de parche_jug.py y parche_mc.py.
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
M=open('/home/claude/scripts/mimercado.js').read()
rep("/* lo que se ve */\nconst FRANJAS",M+"/* lo que se ve */\nconst FRANJAS")
# goleadores de las fechas viejas cuando a otro club le cambia el plantel, y partidos del que llegó en la mitad
rep("return plantelGol(tid);","return mrcPlantel(tid);")
rep("return out;}const tot=","return out;}else P=mrcGol(P,tid,cid,clave,a,b,ga,gb);const tot=")
rep("if(mcMio(tid))pj=S.mc.pj[jk(j)]||0;","if(mcMio(tid))pj=S.mc.pj[jk(j)]||0;else if(S.mc)pj=mrcPj(j,tid,pj,n,g);")
# cada fecha
rep("if(S.mc)mcDespues();","if(S.mc){mcDespues();mrcFecha();}")
# pantallas
rep("['mcEq','Equipo'],","['mcEq','Equipo'],['mcMerc','Mercado'],")
rep("mcSem:vMcSem,","mcSem:mrcSem,mcMerc:vMercado,")
rep("if(S.mc)return vMcTop();","if(S.mc)return mrcTop(vMcTop());")
rep("const f=[],can=m.on","const f=mcFilasOfertas(),can=m.on")
rep("  switch(a){\n    case'tab':","  if(a.startsWith('mrc')){if(mrcAct(a,v,id))render();return;}\n  switch(a){\n    case'tab':")
rep("    case'nVarias':ui.nVarias=+v;break;","    case'nVarias':ui.nVarias=+v;break;\n    case'mrcQ':case'mrcR':return;\n    case'mrcF':mrcQ()[el.dataset.f]=v;break;")
css='''/* el mercado de Mi club */
.mc-f .btn.chico{position:relative}.mc-f .btn.chico::after{content:'';position:absolute;inset:-6px -4px}.mc-sem .mc-f{line-height:1.25}
.mrc-f{display:flex;gap:8px;align-items:center;margin:0 0 10px}.mrc-f .chip,.mrc-f select{flex:none;min-height:44px}
.mrc-b{flex:1;display:flex;align-items:center;gap:8px;height:44px;border:1px solid var(--marca);border-radius:99px;padding:0 14px;color:var(--texto2)}.mrc-b:focus-within{border-color:var(--texto)}.mrc-b svg{flex:none}.mrc-b input{flex:1;height:42px;border:0;outline:0;background:none;color:var(--texto);font-size:16px;-webkit-appearance:none;appearance:none}.mrc-b input::placeholder{color:var(--texto2);opacity:1;font-size:14px}.mrc-b input::-webkit-search-cancel-button{-webkit-appearance:none}
.mrc-f select{-webkit-appearance:none;appearance:none;border:1px solid var(--linea);border-radius:99px;padding:0 34px 0 16px;font-weight:600;font-size:14px;cursor:pointer;color:var(--texto);background:var(--panel) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%23A7B2C8' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 9l7 7 7-7'/%3E%3C/svg%3E") no-repeat right 14px center}.mrc-f select.si{background-color:var(--texto);border-color:var(--texto);color:var(--fondo);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%230E1A36' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M5 9l7 7 7-7'/%3E%3C/svg%3E")}.mrc-f option{background:var(--panel);color:var(--texto)}
.mrc-f2{align-items:end}.mrc-f2 label{flex:1;font-size:12px;color:var(--texto2);display:grid;gap:4px}.mrc-f2 select{width:100%;text-overflow:ellipsis}
.mrc-av{margin:0 0 10px;font-size:13.5px;color:var(--texto2)}.mrc-l{background:var(--panel);border-radius:14px;padding:4px 2px}.mrc-fin{padding:4px 14px 8px;margin:0;border-top:1px solid var(--linea);line-height:30px}
.mrc-nada{padding:26px 16px 28px;text-align:center}.mrc-nada p{margin:0 0 14px;color:var(--texto2)}
.mf{display:grid;grid-template-columns:30px minmax(0,1.35fr) 40px 40px 46px minmax(0,.8fr) 98px;align-items:center;gap:10px;width:100%;min-height:46px;padding:0 14px;border:0;border-top:1px solid var(--linea);background:none;color:var(--texto);font:14px/1.25 system-ui,sans-serif;text-align:left;cursor:pointer;transition:background var(--rapida)}button.mf:hover:not(:disabled){background:var(--panel2)}.mf:last-child{border-radius:0 0 12px 12px}
.mf.enc{min-height:28px;border:0;font-size:12px;color:var(--texto2);cursor:default}.mf .dot{width:26px;height:30px;margin:0 auto}.mf small{display:block;font-size:12px;color:var(--texto2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.mf .r{text-align:right}.mf .suave,.mc-f .suave{color:var(--texto2)}.mf .nv{font:800 21px/1 var(--tit);font-variant-numeric:tabular-nums}.mf .num{font:800 18px/1 var(--tit)}.mf .d{font:800 17px/1 var(--tit);color:var(--texto2);text-align:center}
.mf.mv{grid-template-columns:30px minmax(0,1.6fr) 40px 40px 46px 98px 84px}.mf.mv.si{background:var(--resalta)}.mf.mv.si small{color:var(--texto)}.mf .ac{font-weight:600}.mf:disabled{cursor:default}
.mrc-of{display:grid;grid-template-columns:270px minmax(0,1fr);gap:14px}.mrc-of.mrc-in{grid-template-columns:minmax(0,1fr) 300px}.mrc-of.mrc-in .mrc-r{grid-column:1/-1}.mrc-of .mc-p{min-height:250px;display:flex;flex-direction:column}
.mrc-q{display:flex;gap:12px;align-items:center}.mrc-q b{display:block;font:800 25px/1 var(--tit)}.mrc-q span{font-size:13px;color:var(--texto2)}.mrc-c{display:flex;gap:6px;align-items:center;border:0;background:none;padding:0;min-height:44px;margin:-6px 0 -10px;cursor:pointer;text-align:left}.mrc-c span{line-height:1.15}.mrc-c .dot{width:18px;height:21px;margin:0}
.mrc-d{display:flex;justify-content:space-between;gap:12px;margin:12px 0 0}.mrc-d b{display:block;font:800 26px/1 var(--tit);font-variant-numeric:tabular-nums}.mrc-d span{display:block;margin-top:3px;font-size:12px;color:var(--texto2)}
.mrc-j .mrc-q b{font-size:23px}.mrc-j p{margin:6px 0 0;font-size:13px;line-height:1.38;color:var(--texto2)}.mrc-j p:first-of-type{margin-top:auto;padding-top:8px}.mrc-j p:last-child:not(:first-of-type){color:var(--texto)}.mrc-j p span{color:var(--texto2);display:block}
.mrc-m{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:4px 0 8px}.mrc-m button{width:52px;height:52px;flex:none;border:1.5px solid var(--texto);border-radius:14px;background:none;font:700 28px/1 var(--tit);cursor:pointer;transition:transform var(--rapida) var(--salida),background var(--rapida)}.mrc-m button:hover{background:var(--panel2)}.mrc-m button:active{transform:scale(.97)}.mrc-cifra{flex:1;text-align:center;font:800 44px/1 var(--tit)}
.mrc-regla{position:relative;display:flex;height:12px;margin:14px 0 34px}.mrc-regla i{height:12px;background:var(--marca)}.mrc-regla i:first-child{border-radius:99px 0 0 99px}.mrc-regla i:nth-child(2){background:#4A6BB3}.mrc-regla i:nth-child(3){background:#6F93DE;border-radius:0 99px 99px 0}.mrc-regla u{position:absolute;top:-5px;width:5px;height:22px;border-radius:3px;background:var(--texto);transform:translateX(-50%);pointer-events:none}.mrc-regla span{position:absolute;top:19px;transform:translateX(-50%);font-size:12px;color:var(--texto2);white-space:nowrap;pointer-events:none}.mrc-regla input{position:absolute;left:0;top:-16px;width:100%;height:44px;margin:0;opacity:0;cursor:pointer}.mrc-regla input:focus-visible+span,.mrc-regla:focus-within u{outline:2px solid var(--texto);outline-offset:2px}.mrc-regla input:focus-visible+span{outline:0}
.mrc-pie{display:flex;align-items:center;gap:14px;border-top:1px solid var(--linea);padding-top:12px;margin-top:auto}.mrc-pie p{flex:1;margin:0;font-size:13.5px;line-height:1.4}.mrc-pie small{display:block;font-size:13px;color:var(--texto2)}.mrc-pie .btn.prim{flex:none;min-height:50px;font-size:21px}
.mrc-g{font:800 32px/1.05 var(--tit)!important;margin:6px 0 0}.mrc-r p{margin:10px 0 0;font-size:14.5px;line-height:1.45;color:var(--texto2);max-width:60ch}.mrc-bs{display:flex;flex-wrap:wrap;justify-content:flex-end;gap:10px;margin-top:auto;padding-top:16px}.mrc-bs .btn{min-height:48px}.mrc-r .mrc-q .dot{width:52px;height:60px}
.mrc-qo{gap:16px;margin-bottom:14px}.mrc-qo .dot{width:58px;height:66px}.mrc-qo span{font-size:14px}.mrc-qo b{font-size:46px;margin-top:4px}
.mrc-re>div:last-child{margin-top:auto;padding-top:12px;display:grid;gap:8px}.mrc-re .mrc-q b{font-size:23px}.mrc-re .btn.prim{min-height:48px;margin-bottom:4px}.btn.liso{border-color:transparent}.mrc-re .nota{margin:0;font-size:13.5px}
.mrc-ap{animation:mrcAp var(--normal) var(--salida)}@keyframes mrcAp{from{opacity:0;transform:translateY(6px)}}
@media(max-width:700px){.mrc-of,.mrc-of.mrc-in{grid-template-columns:minmax(0,1fr)}.mrc-f{flex-wrap:wrap}.mrc-b{flex:1 1 100%}.mrc-f2 label{flex:1 1 45%}.mf,.mf.mv{grid-template-columns:26px minmax(0,1fr) 30px 36px 84px;padding:0 10px;gap:8px}.mf>:nth-child(3),.mf:not(.mv)>:nth-child(6),.mf.mv>:nth-child(6){display:none}}
@media(min-width:1000px) and (min-height:600px){.mrc-of{grid-template-columns:340px minmax(0,1fr)}.mrc-of.mrc-in{grid-template-columns:minmax(0,1fr) 360px}.mrc-of .mc-p{min-height:330px;padding:20px 22px}.mrc-cifra{font-size:60px}.mf{min-height:52px;font-size:15px}.mrc-j p,.mrc-pie p,.mrc-pie small{font-size:14.5px}}
'''
rep("/* el inicio y la bienvenida quedan fijos:",css+"/* el inicio y la bienvenida quedan fijos:")
open(f,'w').write(s);print('mercado ok')
