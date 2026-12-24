# Atacar, defender y los cambios pesan de verdad en Mi club, y el rival reacciona (mipeso.js)
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("// goles esperados en los 90 si todo siguiera como está ahora: [míos, del rival]\n",open('/home/claude/scripts/mipeso.js').read()+"// goles esperados en los 90 si todo siguiera como está ahora: [míos, del rival]\n")
rep("z=.05*pvCruce(e,p.re),A=PV_AC[p.act+1];","z=.05*pvCruce(e,p.re),A=pvPeso(p);")
rep("p.km[k]+=p.pi[k]*PV_AC[p.act+1][2];","p.km[k]+=p.pi[k]*(S.mj?PV_AC:PESO_AC)[p.act+1][2];pvAvisa(p);")
rep("[-5,0,3][p.act+1]-6*p.vac.length","(S.mj?[-5,0,3]:[-9,0,7])[p.act+1]-pvAnimo(p)*5-6*p.vac.length")
rep("case'pvAct':p.act=+v;return true;","case'pvAct':pvOrden(p,+v);return true;")
rep("PV_I={gol:","PV_I={tc:'<path d=\"M8 19V5M4.500 8.500L8 5l3.500 3.500M16 5v14M12.500 15.500L16 19l3.500-3.500\"/>',gol:")
open(f,'w').write(s);print('peso ok')
