# El técnico pesa: el lado por donde atacás, la formación contra la de ellos, el cruce de ideas y el entretiempo (mitecnico.js)
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("// goles esperados en los 90 si todo siguiera como está ahora: [míos, del rival]\n",open('/home/claude/scripts/mitecnico.js').read()+"// goles esperados en los 90 si todo siguiera como está ahora: [míos, del rival]\n")
rep("if(pl)D.es=pl;\n  const k=K[S.config.sorpresas]","if(p.es)D.es=p.es;if(pl)D.es=pl;\n  const k=K[S.config.sorpresas]")
rep("z=.05*pvCruce(e,p.re),A=pvPeso(p);","z=(S.mj?.05:dif<-8?.07:.09)*pvCruce(e,p.re),A=pvPeso(p);")
rep("  return[f*x*(1-.01*r),c*y*(1+.018*r)];","  const[t,u]=pvTecnico(p);return[f*x*t*(1-.01*r),c*y*u*(1+.018*r)];")
# la previa, el entretiempo y sus botones
i=s.index("function vPvPre(p,t){");j=s.index('<footer class="pt-pie">',i);s=s[:j]+"${S.mj?'':vPvAyuda(p)}"+s[j:] # en Mi jugador no elegís nada: eso es del técnico
# la cancha quedó un poco más baja: los dos equipos se juntan apenas para que nada toque el borde
i=s.index("function vPvPre(p,t){");j=s.index("</footer>",i);k=s[i:j].replace("L=pvLug(p.fo),M=pvLug(p.rf)","L=pvLugP(p.fo),M=pvLugP(p.rf)");assert "pvLugP(p.rf)" in k;assert k.count("p.loc?L[i][1]:100-L[i][1]")==1;s=s[:i]+k.replace("p.loc?L[i][1]:100-L[i][1]","pvY(p.loc?L[i][1]:100-L[i][1])")+s[j:];rep("p.loc?100-M[i][1]:M[i][1],30)","pvY(p.loc?100-M[i][1]:M[i][1]),30)")
rep("ui.pvc?vPvCam(p,t):vPvViv(p,t)","ui.pvc?vPvCam(p,t):p.ent&&p.pa&&!S.mj?vPvEnt(p,t):vPvViv(p,t)")
rep("case'pvAct':pvOrden(p,+v);return true;","case'pvAct':pvOrden(p,+v);return true;case'pvLa':p.la=p.la===+v?0:+v;guardar();return true;case'pvAb':ui.pve=ui.pve===v?null:v;return true;case'pvEl':if(p.ent){if(ui.pve==='fo')pvArma(p,v);else pvIdea(p,v);}ui.pve=null;guardar();return true;case'pvCh':if(p.ent&&!p.ch&&CHARLA[v])pvCharla(p,v);guardar();return true;")
rep("if(!p.pa&&p.ent){p.ent=0;","if(!p.pa&&p.ent){p.ent=0;ui.pve=null;")
# Mi jugador solo juega: ningún botón de técnico hace nada ahí, aunque alguna pantalla nueva lo muestre por error
rep("  switch(a){\n    case'pvSale':","  if(S.mj&&/^pv(Eq|Act|Du|La|Ab|El|Ch|Cam|No|Des|S|E)$/.test(a))return true;\n  switch(a){\n    case'pvSale':")
i=s.index("</style>");s=s[:i]+open('/home/claude/scripts/mitecnico.css').read()+s[i:]
g='/home/claude/master-futbol/sw.js';w=open(g).read()
if 'per/vestuario.webp' not in w:w=w.replace("'per/oficina2.webp',","'per/oficina2.webp', 'per/vestuario.webp',");open(g,'w').write(w)
open(f,'w').write(s);print('técnico ok')
