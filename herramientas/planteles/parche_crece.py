# El techo se gana en la cancha, alguno explota de grande y los pibes prometen distinto (micrece.js)
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
i=s.index("// una vez por año, alguno pega el estirón");j=s.index("return j[6]-t0;\n}\n",i)+len("return j[6]-t0;\n}\n")
s=s[:i]+open('/home/claude/scripts/micrece.js').read()+s[j:]
rep("if(e>=27||j[6]<j[5])j[6]=j[5];","if(e>=29||j[6]<j[5])j[6]=j[5];")
rep("else if(e<27&&j[5]<j[6])","else if(e<29&&j[5]<j[6])")
rep("if(j[6]<j[5]||edadJ(j)>=27)j[6]=j[5];","if(j[6]<j[5]||edadJ(j)>=29)j[6]=j[5];")
rep("const canPibe=j=>edadJ(j)<=23&&j[5]<j[6]","const canPibe=j=>edadJ(j)<=28&&j[5]<j[6]")
rep("const canJugo=(j,mi,no)=>{pibJugo(j);if(!S.mj&&canPibe(j))canSuma(j,(edadJ(j)<=20?4.6:2.6)","const canJugo=(j,mi,no)=>{pibJugo(j);if(!S.mj)creceNota(j,mi,no);if(!S.mj&&canPibe(j))canSuma(j,(edadJ(j)<=20?4.6:edadJ(j)<=23?2.6:2)")
rep("if(canPibe(j))canSuma(j,edadJ(j)<=20?1.4:.8);","if(canPibe(j))canSuma(j,edadJ(j)<=20?1.4:edadJ(j)<=23?.8:.4);")
rep("&&mcMio(t)&&edadJ(j)<=24&&j[5]<j[6]){","&&mcMio(t)&&edadJ(j)<=29&&j[5]<j[6]){")
rep("j[6]=Math.min(97,j[6]+1);\n","j[6]=Math.min(97,j[6]+1);\n      if(!(S.mc&&!S.mj&&mcMio(t)))creceOtro(j,edadJ(j),bien);\n")
rep("if(so&&Math.abs(so[1])>=4)m.nov.push({k:'can',t:so[1]>0?`${so[0][0]} pegó el estirón: puede llegar más alto de lo que se pensaba`:`${so[0][0]} se estancó: ya no promete tanto`});","if(so&&Math.abs(so[1])>=(edadJ(so[0])>21?2:4))m.nov.push({k:'can',t:creceTx(so[0],so[1])});m.nt={};m.tc={};")
rep("function armarPlanteles(st){st.jug=st.jug||{};","function armarPlanteles(st){st.jug=st.jug||{};creceAbre(st);")
i=s.index("function normalizar(s){");k=s.index("puCorrige(s.jug);",i);assert k-i<900;s=s[:k]+"{puCorrige(s.jug);creceAbre(s);}"+s[k+len("puCorrige(s.jug);"):]
rep("async function escArregla(){\n","async function escArregla(){\n  await datosPone();\n")
# los promedios arrancan con las temporadas de verdad anteriores a la partida
rep("function promedios(id){\n","const PREVIAS="+open('/home/claude/scripts/previas.json').read()+";\nfunction promedios(id){\n")
rep("return{id:r.id,pts:p,pj:j,prom:j?p/j:0};}).sort((a,b)=>b.prom-a.prom);","const v=PREVIAS[id]&&/Sudam|Mundo/.test(S.pack.nombre)&&PREVIAS[id];if(v)for(let y=S.se.year-k+1;y<S.se.year;y++)if(v[y]&&v[y][r.id]&&!S.hist.some(h=>h.year===y)){p+=v[y][r.id][0];j+=v[y][r.id][1];}return{id:r.id,pts:p,pj:j,prom:j?p/j:0};}).sort((a,b)=>b.prom-a.prom);")
open(f,'w').write(s);print('crecer ok')
