# Contratos y cláusulas (micontrato.js): a las figuras de los grandes no las venden, se paga la cláusula o se espera a que queden libres
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("/* --- qué dice el club y qué dice el jugador --- */",open('/home/claude/scripts/micontrato.js').read()+"/* --- qué dice el club y qué dice el jugador --- */")
rep("let no=v*f*.76,si=v*f*1.14;","const li=ctLibre(t,j),cer=!li&&ctCerrado(t,j,fig,pos<O),cl=ctCl(t,j,v,fig);if(li)f*=.62;let no=v*f*.76,si=v*f*1.14;")
rep("if(no>=si)no=si*.9;","if(cer){si=cl||v*99;no=si*.9999;}else if(cl&&si>cl)si=cl;if(no>=si)no=si*.9;")
rep("return{v,no,si,it,no2,","return{v,no,si,it,no2,cer,cl,")
rep(":[lu?-.16:-.18,'Acá jugaría poco']);",":[j[5]>=Math.max(70,Y.lv-1)?-.45:lu?-.16:-.18,'Acá jugaría poco']);")
rep("mi===1?[lu?0:-.05,'Pelearía el puesto']","mi===1?[j[5]>=Math.max(70,Y.lv+1)?-.18:lu?0:-.05,'Pelearía el puesto']")
rep("function fpOferta(){\n  const O=ui.mrcO,","function fpOferta(m=ui.mrcO.m){\n  const O=ui.mrcO,")
rep("const c=fpCuenta(O.m,valorDe(","const c=fpCuenta(m,valorDe(")
rep("I.mio+1}.º`:'el mejor'}.</p>`","I.mio+1}.º`:'el mejor'}. ${ctTx(O.t,j,I.cer?0:I.cl)}</p>`") if s.count("I.mio+1}.º`:'el mejor'}.</p>`") else rep("I.mio+1}.º`:'el mejor'}.</p>","I.mio+1}.º`:'el mejor'}. ${ctTx(O.t,j,I.cer?0:I.cl)}</p>")
rep("  if(R&&R.t==='nj')return caja(`${cl} aceptó ${plata(O.m)}`,'Pero él no quiere venir',","  if(R&&R.t==='lib')return caja('Queda libre',`${esc(apellidoJ(j[0],j[3]))} firmó con vos`,`Llega gratis cuando empiece la próxima temporada. Te quedan ${ctPl(Math.max(0,M.plata))} para fichar.`,'<button class=\"btn prim\" data-act=\"mrcVolver\">Seguir buscando</button>');\n  if(R&&R.t==='nj')return caja(R.lib?'Queda libre a fin de año':O.cla?`Pusiste la cláusula: ${plata(O.m)}`:`${cl} aceptó ${plata(O.m)}`,R.lib?'No quiere venir':'Pero él no quiere venir',")
rep("  const cerr=!V.ab?","  const ctP=ctPanel(O,I,j,cl,caja);if(ctP)return ctP;\n  const cerr=!V.ab?")
# el filtro: van con el precio, porque salen gratis
rep("if(f==='al')q.al=!!v;","if(f==='al'){q.al=v==='1';q.li=v==='l';}")
rep("[['1','Me alcanza'],['','Cualquiera']],q.al?'1':'')","[['1','Me alcanza'],['','Cualquiera'],['l','Quedan libres']],q.al?'1':q.li?'l':'')")
rep("if(q.al&&v>plataY)continue;","if(q.al?v>plataY:q.li&&!ctLibre(t,j))continue;")
rep("Object.assign(q,{pu:'',al:false,","Object.assign(q,{pu:'',al:false,li:false,")
# la semana, los botones y el cambio de temporada
rep("  if(e.vd&&e.vd.length&&S.se.fecha===0)","  const li=S.mc.lib&&S.se.fecha===0&&!S.se.fin?S.mc.lib:[];if(li.length)o.push(`<div class=\"mc-f\"><span>${li.length>1?`Llegaron gratis ${li.length} jugadores`:`Llegó gratis ${esc(li[0].split('|')[0])}`}<small>${li.length>1?li.map(k=>esc(apellidoJ(k.split('|')[0]))).join(', '):'Se le había terminado el contrato'}</small></span></div>`);\n  const ctA=ctAviso();if(ctA)o.push(ctA);\n  if(e.vd&&e.vd.length&&S.se.fecha===0)")
rep("  if(a.startsWith('mrc')){","  if(/^ct[A-Z]/.test(a)){ctAct(a,v,id);render();return;}\n  if(a.startsWith('mrc')){")
rep("if(S.jug){mercadoJugadores(S.lvAntes);","if(S.jug){ctLlegan();mercadoJugadores(S.lvAntes);")
open(f,'w').write(s);print('contratos ok')
