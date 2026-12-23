f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("let x=HTXT.get(h);if(x)return x;const L={};for(const id in h.ligas)L[id]={...h.ligas[id],tabla:tablaCorta(h.ligas[id].tabla)};\n  x=JSON.stringify({...h,ligas:L});","""let x=HTXT.get(h);if(x)return x;const L={},C={},N=S.nomh||(S.nomh={});
  // el nombre, el país y la división se repiten todos los años: van una sola vez en S.nomh, y acá solo si cambiaron
  const sin=(id,o)=>{const n=N[id]||(N[id]=[o.name,o.p,o.tier||0]);if(n[0]!==o.name||n[1]!==o.p||n[2]!==(o.tier||0))return{...o};const{name,p,tier,...r}=o;return r;};
  for(const id in h.ligas){const o=L[id]=sin(id,h.ligas[id]);o.tabla=tablaCorta(o.tabla);if(!o.asc.length)delete o.asc;if(!o.desc.length)delete o.desc;}
  for(const id in h.copas){const o=C[id]=sin(id,h.copas[id]);if(!o.promo)delete o.promo;}
  x=JSON.stringify({...h,ligas:L,copas:C});""")
rep("function partidaTxt(){const{hist,...r}=S,t=JSON.stringify(r);return","function partidaTxt(){const H=S.hist.map(histTxt),{hist,...r}=S,t=JSON.stringify(r);return")
rep("hist.map(histTxt).join(',')+']}'","H.join(',')+']}'")
rep("for(const id in h.ligas)h.ligas[id].tabla=tablaLarga(h.ligas[id].tabla);}\n","""
    const con=(id,o)=>{const n=s.nomh&&s.nomh[id];if(o.name==null&&n){o.name=n[0];o.p=n[1];if(n[2])o.tier=n[2];}};
    for(const id in h.ligas){const o=h.ligas[id];con(id,o);o.asc=o.asc||[];o.desc=o.desc||[];o.tabla=tablaLarga(o.tabla);}
    for(const id in h.copas){const o=h.copas[id];con(id,o);if(o.promo===undefined)o.promo=null;}
  }
""")
rep("return h+`<p class=\"nota\">${temps} temporada${temps>1?'s':''} sumadas.</p>","return h+`<p class=\"nota\">${temps} temporada${temps>1?'s':''} sumadas.${S.hist.some(x=>x.fino)&&paisComp(id)!==S.miPais?' De las más viejas solo suman los dos primeros, para que la partida entre en el celular.':''}</p>")
open(f,'w').write(s)
s=open('/home/claude/scripts/largo.py').read()
s=s.replace("if(a!==b)mal.push('no vuelve igual')","const ord=x=>x&&typeof x==='object'?Array.isArray(x)?x.map(ord):Object.fromEntries(Object.keys(x).sort().map(k=>[k,ord(x[k])])):x;if(JSON.stringify(ord(S.hist))!==JSON.stringify(ord(normalizar(JSON.parse(partidaTxt())).hist)))mal.push('no vuelve igual')")
s=s.replace("return{o,mal,","const pp={},q=JSON.parse(partidaTxt()),u=q.hist[q.hist.length-1],w=q.hist[3];for(const k in u)pp[k]=[JSON.stringify(u[k]).length,JSON.stringify(w[k]||0).length];return{pp,h2h:JSON.stringify(S.h2h).length,o,mal,")
open('/home/claude/scripts/largo.py','w').write(s)
