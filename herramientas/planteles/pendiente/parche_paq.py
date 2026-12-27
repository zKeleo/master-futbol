# Los paquetes de afuera (mipaq.js): entrada segura, biblioteca y lista de la comunidad. Va después de parche_creador.py. python3 parche_paq.py [index]
import sys,os,re
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f).read();A=os.path.dirname(os.path.abspath(__file__))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
previas='S.previas' in s # el parche del mundo inventado ya las lee
rep("/* ---------- render y eventos ---------- */\n",open(A+'mipaq.js').read().rstrip()+"\n\n/* ---------- render y eventos ---------- */\n")
# el paquete trae la camiseta de cada club, los colores y los puntos de antes (extra), y dice si los jugadores ya vienen como quedan
rep("  if(!pk.sinPlanteles)armarPlanteles(st);","""  const X=pk.extra||{};for(const id in X.camisetas||{})if(st.teams[id])st.teams[id].kit=X.camisetas[id].slice();for(const id in X.colores_conocidos||{}){const t=st.teams[id];if(t&&!t.c1)[t.c1,t.c2]=X.colores_conocidos[id];}
  if(X.promedios_previos)st.previas=clone(X.promedios_previos);if(X.crecidos)st.cre=1;
  if(!pk.sinPlanteles)armarPlanteles(st);
  // el de afuera queda como lo hizo su autor: no le entran los datos ni los puestos de los paquetes del juego
  if(X.fijo){st.puV=3;st.d26=DATOS.length;for(const id in st.jug||{})paqSinRep(st.jug[id]);}""")
rep("t.sel||0,t.k||''].join()","t.sel||0,t.k||'',t.kit||''].join()")
rep("f=!t.sel&&KIT_T.get(t.p+t.n)","f=!t.sel&&(t.kit||KIT_T.get(t.p+t.n))")
if not previas:rep("const v=PREVIAS[id]&&/Sudam|Mundo/.test(S.pack.nombre)&&PREVIAS[id];","const v=S.previas?S.previas[id]:PREVIAS[id]&&/Sudam|Mundo/.test(S.pack.nombre)&&PREVIAS[id];")
rep("...(S.campeones?{campeones:clone(S.campeones)}:{})","...(S.campeones?{campeones:clone(S.campeones)}:{}),...(S.continentes?{continentes:clone(S.continentes)}:{}),extra:paqExtra()")
# las dos puertas viejas (Armado) pasan por la entrada nueva
rep("async function cargarPack(obtener){\n","const paqSuelto=async fn=>{msgPack('Revisando el paquete…',false);const r=await fn();if(r.mal)throw new Error(r.mal);return clone(PAQ.pk.pk);};\nasync function cargarPack(obtener){\n")
rep("cargarPack(()=>packDesdeLink(u))","cargarPack(()=>paqSuelto(()=>paqDeLink(u)))")
rep("cargarPack(async()=>parsear(await leerArchivo(f),'un paquete'))","cargarPack(()=>paqSuelto(()=>paqDeArchivo(f)))")
a=s.index("async function packDesdeLink(url){");b=s.index("async function cargarPartida(f){",a);s=s[:a]+s[b:]
# doble defensa: los colores solo si son colores, y los nombres de los países escapados como todo lo demás
rep("function colores(t){if(t.c1)return[t.c1,t.c2||t.c1];","function colores(t){if(t.c1&&HEX.test(t.c1))return[t.c1,HEX.test(t.c2)?t.c2:t.c1];")
n=0
for x in["PAISES[l.p]","PAISES[paisComp(id)]","PAISES[L.p]","PAISES[d.p]","PAISES[p]","PAISES[c.p]","PAISES[o.p]","PAISES[S.teams[t].p]","PAISES[S.teams[f.t].p]"]:
    # los titulares (texto:) se escapan más adelante, al dibujarse
    def cambia(m):
        global n
        if s[max(0,m.start()-40):m.start()].endswith("!=='OTR'?` de "):return m.group(0)
        n+=1;return'${esc('+x+')}'
    s=re.sub(re.escape('${'+x+'}'),cambia,s)
print('países escapados',n)
rep("</h2>${sub?`<span>${sub}</span>`:''}${cerrar?","</h2>${sub?`<span>${esc(sub)}</span>`:''}${cerrar?") # el nombre de la etapa, en el portal
open(f,'w').write(s);print('paquetes ok',len(s))
