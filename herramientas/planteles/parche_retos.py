# Los retos de Mi club: se corre último, después de parche_eco.py
R='/home/claude/'
f=R+'master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
E=open(R+'scripts/miretos.js').read()
rep("/* lo que se ve */\nconst FRANJAS","//RETOS\n/* lo que se ve */\nconst FRANJAS");s=s.replace("//RETOS\n",E)
# los momentos: cada partido del club, cada fecha, el cierre y el año nuevo
rep("  if(S.mc)mcPartido(cid,h,a,gh,ga);\n","  if(S.mc){mcPartido(cid,h,a,gh,ga);if(mcMio(h)||mcMio(a))rtPartido(cid,h,a,gh,ga);}\n")
rep("mrcFecha();ecFecha();}","mrcFecha();ecFecha();rtFecha();}")
rep("mcCierre(h);ecCierre(h);}","mcCierre(h);ecCierre(h);rtCierre(h);}")
rep("mcNueva();ecNueva();}","mcNueva();ecNueva();rtNueva();}")
# si cambia de club, el reto va con él
rep("  const N=ui.mcn;if(N&&N.con){const q=N.con;","  if(m&&m.rt)S.mc.rt=m.rt;\n  const N=ui.mcn;if(N&&N.con){const q=N.con;")
# en Solo la cantera no se compra, y en Club fundido la deuda la cuenta la fila del reto
rep("const no2=fpNo()?","const no2=rtAnda('can')?'En este reto no se compra a nadie.':fpNo()?")
rep("  if(m.plata<0)o.push(","  if(m.plata<0&&!rtAnda('fun'))o.push(")
# en Diez hombres, a la figura lesionada no se la vende
rep("if(!j||j[11]===S.year||M.of.some(o=>o.k===k)||mrcQuedan(M.club,j))return null;","if(!j||rtAnda('diez')&&M.rt.sin===k||j[11]===S.year||M.of.some(o=>o.k===k)||mrcQuedan(M.club,j))return null;")
rep("q=!nu&&mrcQuedan(M.club,j),s=","q=!nu&&(rtAnda('diez')&&M.rt.sin===k?'les':mrcQuedan(M.club,j)),s=")
rep("q?(q==='arq'?","q?(q==='les'?'No juega en todo el año':q==='arq'?")
# lo que se ve
rep("${f.slice(0,4).join('')}","${f.slice(0,rtAnda()?3:4).join('')}")
rep("a==='mcAtras'||a==='canVer'?","a==='mcAtras'||a==='rtAtras'||a==='canVer'?")
rep("f.unshift(...ecAvisos());","f.unshift(...rtFila(),...ecAvisos());")
rep("  if(N.paso==='idea')return vMcIdea();","  if(N.paso==='retos')return vRetos();if(N.paso==='rtclub')return vRtClubes();\n  if(N.paso==='idea')return vMcIdea();")
rep("${S.hist.length||S.se.fecha?'':'<button class=\"btn chico mc-fun\" data-act=\"mcFundar\">Fundar un club</button>'}","${S.mc?'':'<button class=\"btn chico mc-fun\" data-act=\"rtLista\">Retos</button>'}${S.hist.length||S.se.fecha?'':'<button class=\"btn chico mc-fun\" data-act=\"mcFundar\">Fundar un club</button>'}")
rep("$('#vista').innerHTML=({inicio:","$('#vista').innerHTML=rtCartel()?vRtFin():({inicio:")
rep("  if(a.startsWith('mrc')){","  if(/^rt[A-Z]/.test(a)){if(rtAct(a,v))render();return;}\n  if(a.startsWith('mrc')){")
css="""/* Mi club: los retos */
.mc-fun+.mc-fun{margin-left:0}.rt-cu{margin-left:auto;text-align:right}.rt-cu b{display:block;font:800 22px/1 var(--tit)}.rt-cu small{display:block;margin-top:3px;font-size:12.5px;color:var(--texto2)}
.rt-g{display:grid;grid-template-columns:minmax(0,1fr) 262px;gap:14px}.rt-l{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.rt-l button{display:grid;grid-template-columns:24px minmax(0,1fr) auto;gap:11px;align-items:center;min-height:68px;padding:5px 12px;border:2px solid transparent;border-radius:14px;background:var(--panel2);color:var(--texto);text-align:left;cursor:pointer;transition:background var(--rapida)}.rt-l button>svg{color:var(--texto2)}.rt-l b{display:block;font:700 18px/1.1 var(--tit)}.rt-l small{display:block;margin-top:2px;font-size:12.5px;line-height:1.25;color:var(--texto2)}.rt-l button[aria-pressed=true]{background:var(--resalta);border-color:var(--texto)}.rt-l em{display:flex;color:var(--campeon)}
.rt-l.mas{gap:7px}.rt-l.mas button{min-height:51px;padding:3px 12px}.rt-l .ex,.rt-l .ex[aria-pressed=true]{background:#90DA8E}.rt-l .ex b,.rt-l .ex small,.rt-l .ex em,.rt-l .ex>svg{color:#14203C}.rt-d .rt-ab{margin:auto 0 8px;font-size:13px;font-weight:600;color:var(--texto);text-align:center}.rt-ab+.btn{margin-top:0}
.rt-d{display:flex;flex-direction:column;min-height:296px;padding:13px 16px 14px;border-radius:14px;background:var(--panel)}.rt-d h2{margin:0;font:700 24px/1 var(--tit)}.rt-d p{margin:7px 0 6px;font-size:13.5px;line-height:1.4;color:var(--texto2)}.rt-d dl{margin:0 0 10px}.rt-d dl div{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:31px;border-top:1px solid var(--linea);font-size:13px}.rt-d dt{color:var(--texto2);white-space:nowrap}.rt-d dd{margin:0;font-weight:600;text-align:right}.rt-d .btn{margin-top:auto;width:100%}.rt-e{display:flex;gap:6px;align-items:center}.rt-e img{object-fit:contain}.rt-e .dot{margin:0}
.rt-n{margin:0 0 0 auto;font-size:13px;color:var(--texto2)}.rt-f{justify-content:flex-start}.rt-f>svg{flex:none;color:var(--texto2)}
.mcw.rt-fin{position:fixed;z-index:6;display:grid;place-items:center}.rt-c{display:grid;grid-template-columns:200px minmax(0,1fr);gap:34px;align-items:center;width:min(720px,100%)}.rt-m{position:relative;height:230px;display:grid;place-items:center}.rt-m .dot{width:92px;height:106px;margin:0}.rt-m.si .dot{position:absolute;left:62px;top:105px;width:76px;height:88px}.rt-ci{position:absolute;inset:0;width:200px;height:230px}.rt-t h1{margin:0;font:800 40px/1 var(--tit)}.rt-t>b{display:block;margin:6px 0 10px;font:700 20px/1.1 var(--tit);color:var(--texto2)}.rt-t p{margin:0 0 6px;font-size:15px;line-height:1.45}.rt-t p+p{color:var(--texto2);font-size:14px}.rt-b{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
@media(prefers-reduced-motion:no-preference){.rt-m.si{animation:mcEntra 240ms var(--salida)}@keyframes mcEntra{from{opacity:0;transform:translateY(-14px)}}}
@media(max-width:700px){.rt-g,.rt-c{grid-template-columns:minmax(0,1fr)}.rt-m{justify-self:center;width:200px}}
@media(min-width:1000px) and (min-height:600px){.rt-g{grid-template-columns:minmax(0,1fr) 340px;gap:20px}.rt-l{gap:12px}.rt-l button{min-height:104px;padding:12px 18px;gap:16px}.rt-l.mas{gap:11px}.rt-l.mas button{min-height:82px;padding:9px 18px}.rt-l b{font-size:22px}.rt-l small{font-size:14px}.rt-d{padding:20px 22px}.rt-d h2{font-size:30px}.rt-d p{font-size:15px}.rt-d dl div{min-height:42px;font-size:15px}.rt-t h1{font-size:54px}}
"""
rep("/* el inicio y la bienvenida quedan fijos:",css+"/* el inicio y la bienvenida quedan fijos:")
open(f,'w').write(s);print('retos ok')
