# El muy bueno que no juega se enoja y pide irse. Mete mibanco.js y lo conecta. python3 parche_banco.py [index]
import sys
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("/* ---------- la economía de Mi club ----------",open('/home/claude/scripts/mibanco.js').read()+"/* ---------- la economía de Mi club ----------")
rep("m.sus=m.sus||{};m.am=m.am||{};const cc","bqPartido(cid,p);m.sus=m.sus||{};m.am=m.am||{};const cc") # cada partido, antes de descontar suspensiones
rep("rtFecha();}if(S.mc)","bqFecha();rtFecha();}if(S.mc)")                 # después de cada fecha
rep("rtNueva();tiNueva();","bqNueva();rtNueva();tiNueva();")              # al empezar el año
rep("mrcPedido=(o,v)=>","mrcPedido=(o,v)=>o.bq?bqPide(o,v):")            # pedir más por el que se quiere ir
# La semana: recién enojado va arriba; después, si queda lugar
rep("if(o[1])f.push(","const bq=bqFila();if(bq)f[bq[1]?'unshift':'push'](bq[0]);if(o[1])f.push(")
# la lista de Vender (los que se quejan, primero) y la ficha
rep("L=mcL().slice().sort((a,b)=>'PDMA'","L=mcL().slice().sort((a,b)=>bqEs(jk(b))-bqEs(jk(a))||'PDMA'")
rep(":en?(V.ab?'Todavía",":bqEs(k)?bqTx(k):en?(V.ab?'Todavía")
rep("(nu||(q&&!en))?'disabled'","(nu||(q&&!en)||en&&bqEs(k)===2)?'disabled'")
rep("<span>vale hoy</span></div></div>","<span>vale hoy</span></div></div>${bqFicha(tid,j)}")
open(f,'w').write(s);print('banco ok')
