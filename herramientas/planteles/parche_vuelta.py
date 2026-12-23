# Mi club y Mi jugador: después de jugar se vuelve a tu liga (o a la copa que jugaste), aunque antes estuvieras mirando otro país. Va después de parche_sel.py
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
rep("function despuesDeJugar(){\n","""let PV_UL=null; // la competición del partido que acabás de jugar
function volverALoMio(){
  const u=PV_UL,l=S.mc&&mcLiga();PV_UL=null;if(!S.mc)return;if(l){ui.liga=l.id;ui.pais=l.p;ui.miOtros=false;}ui.cajaCopa=false;
  if(CU_HOY&&CU_HOY.length){const c=CU_HOY.includes(u)?u:CU_HOY.find(id=>comp(id)&&copaMia(comp(id)));if(c)ui.copa=c;}
}
function despuesDeJugar(){
  volverALoMio();
""")
rep("const m=S.mc,p=m.pv;delete m.pv;ui.pvc=null;","const m=S.mc,p=m.pv;delete m.pv;PV_UL=p.c;ui.pvc=null;")
rep("if(l&&ui.tab==='ligas'){ui.liga=l.id;","if(l&&ui.tab==='ligas'&&!S.mc){ui.liga=l.id;")
open(f,'w').write(s);print('vuelta ok')
# Mi club, Mi carrera: en el celular la ficha del técnico entra entera
s=open(f).read();i=s.index("</style>")
s=s[:i]+"""@media(max-height:480px){.mc-ca .mc-p{--py:9px}.mc-ca>.mc-p:first-child .mc-f{min-height:36px;padding:2px 0}.mc-ca .mc-cara{width:46px;height:52px}.mc-ca .mc-dtc{margin-bottom:5px}.mc-ca{margin-bottom:-24px}}
@media(max-width:860px){.ec-lar{display:none}}
@media(max-height:375px){.mc-ca>.mc-p:first-child .mc-f{min-height:30px}.mc-ca .mc-cara{width:40px;height:45px}}
"""+s[i:]
open(f,'w').write(s)
