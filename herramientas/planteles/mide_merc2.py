# Cuántos querrían venir a tu club, antes (mimercado.js) y ahora (mimerc2.js), por edad, lugar en su club y división. python3 mide_merc2.py [paquete]
import sys,re,json;sys.path.insert(0,'/home/claude/scripts')
from t_mjug_base import corre
PQ=sys.argv[1] if len(sys.argv)>1 else 'sudamerica'
v=open('/home/claude/scripts/mimercado.js').read();i=v.index('function mrcInfo(t,j){');VIEJO='window.__viejo='+v[i:v.index('\n}\n',i)+2]+';0'
CL={'sudamerica':[('Fénix','URU'),('Danubio','URU'),('Boston River','URU'),('Gimnasia','ARG'),('Nacional','URU'),('Flamengo','BRA')],'europa':[('Leganés','ESP'),('Getafe','ESP'),('Sevilla','ESP')]}.get(PQ,[])
MIDE="""(q)=>{const t=Object.keys(S.teams).filter(t=>S.jug[t]&&S.teams[t].n.includes(q[0])&&S.teams[t].p===q[1])[0];if(!t)return'no está '+q;S.mc.club=t;S.mc.mr=null;S.mc.on=[];S.mc.plata=mcCaja(t);PLANT.clear();mcMejores();MRC=null;mrcEstado();
const Y=S.teams[t],mi=mcLiga().tier,c=mrcCtx(),o={},g={},P=[];
for(const u in S.jug){if(u===t||!S.teams[u]||S.teams[u].p!==Y.p)continue;const ti=c.ti[u]||1;for(const j of S.jug[u]){const e=edadJ(j),lu=mrcLugar(S.jug[u],j),v=valorJ(j,u),a=__viejo(u,j).p,n=mrcQuiere(u,j,c).p,n3=mrcQuiere(u,j,c,3).p,k=(ti===mi?'su división':ti<mi?'una más arriba':'una más abajo')+' | '+(lu?'suplente':'titular')+' | '+(e<=22?'hasta 22':e<=30?'23 a 30':e<=33?'31 a 33':'34 o más');const x=o[k]=o[k]||[0,0,0,0];x[0]++;x[1]+=a;x[2]+=n;x[3]+=n3;
 for(const[z,p]of[['antes',a],['ahora',n]])if(p>=.5&&v<=S.mc.plata)g[z]=(g[z]||0)+1;if(n>=.5&&v<=S.mc.plata&&j[5]>Y.lv+3)P.push(j[0]+' '+e+' niv'+j[5]+' '+plata(v)+' '+S.teams[u].n);}}
return{club:Y.n,lv:Math.round(Y.lv),mi,plata:plata(S.mc.plata),puedo:g,mejores:P.length+': '+P.slice(0,6).join('; '),t:Object.entries(o).sort().map(([k,x])=>k.padEnd(40)+String(x[0]).padStart(5)+[1,2,3].map(i=>(Math.round(x[i]/x[0]*100)+' %').padStart(8)).join(''))}}"""
async def c(pg,ev,foto):
    await ev("()=>{Object.assign(S.mjN,{n:'Mateo Silvera',p:%s,pu:7,nu:9});mjPrimeras();mjArranca(S.mjN.of[0]);for(const t in S.jug)S.jug[t]=S.jug[t].filter(j=>!j[13]);delete S.mj;S.mc.hasta=2099;PLANT.clear();S.mc.can=null;canIni();mcMejores();}"%("'URU'" if PQ!='europa' else "'ESP'"))
    await pg.evaluate("c=>__t(c)",VIEJO)
    for q in CL:
        r=await pg.evaluate("([f,q])=>__t(f)(q)",[MIDE,list(q)])
        if isinstance(r,str): print(r);continue
        print('\n',r['club'],'nivel',r['lv'],'división',r['mi'],'plata',r['plata'],'| me alcanza y vendría (del país):',r['puedo'],'\n  mejores que lo mío',r['mejores']);print('  '+'donde juega | lugar | edad'.ljust(40)+'cant   antes   ahora  ×3 plata');[print('  '+x) for x in r['t']]
    print('\nun mercado entero comprando');[print('  ',*await pg.evaluate("([f,q])=>__t(f)(q)",[COMPRA,list(q)]),sep='\n   ') for q in CL[:3]+CL[4:5]]
# Comprando todo lo mejor que alcance en un solo mercado: hasta dónde sube el nivel del club
COMPRA='''(q)=>{const t=Object.keys(S.teams).filter(t=>S.jug[t]&&S.teams[t].n.includes(q[0])&&S.teams[t].p===q[1])[0],R=[],J0=JSON.stringify(S.jug),T0=JSON.stringify(S.teams);const mL=ligas().find(l=>l.teams.includes(t)),pr=ligas().find(l=>l.p===q[1]&&l.tier===1),prom=l=>Math.round(l.teams.reduce((s,x)=>s+S.teams[x].lv,0)/l.teams.length);
for(const modo of['antes','ahora','ahora pagando el doble','ahora con 20 veces la plata'])for(let v=0;v<3;v++){S.jug=JSON.parse(J0);S.teams=JSON.parse(T0);S.mc.club=t;S.mc.mr=null;S.mc.on=[];S.mc.plata=mcCaja(t)*(modo.includes('20')?20:1);PLANT.clear();S.jugN=(S.jugN||0)+1;MRC=null;mrcEstado();const n0=S.teams[t].lv;let n=0,ver=0;const su={};
 const C=[];for(const u in S.jug)if(u!==t&&S.teams[u])for(const j of S.jug[u])if(j[5]>n0&&j[5]<n0+27&&valorJ(j,u)<S.mc.plata)C.push([j,u]);C.sort((a,b)=>b[0][5]-a[0][5]);
 for(const[j,u]of C){if(ver>250||n>=7||mcL().length>=30)break;const q0=mcL().filter(x=>x[2]===j[2]&&x[5]>=j[5]).length;if(q0>=ONCE[j[2]]||(su[j[2]]||0)>=3)continue;const I=mrcInfo(u,j),x=modo.endsWith('doble')?2:1,m=Math.max(I.si*1.01,I.v*x),p=modo==='antes'?__viejo(u,j).p:I.q(m).p;if(I.no2||m>S.mc.plata||p<.3)continue;ver++;if(Math.random()<p){mrcMover(j,u,t,Math.round(m));n++;su[j[2]]=(su[j[2]]||0)+1;}}
 R.push(modo+': compró '+n+', nivel '+n0.toFixed(1)+' a '+S.teams[t].lv.toFixed(1)+', queda '+plata(Math.max(0,S.mc.plata)));}
S.jug=JSON.parse(J0);S.teams=JSON.parse(T0);MRC=null;PLANT.clear();return[S.teams[t].n+' (promedio de su liga '+prom(mL)+', de Primera '+prom(pr)+')',...R]}'''
corre(c,844,390,PQ)
