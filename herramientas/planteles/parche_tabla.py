# Tabla: la copa que juegan todos no pinta nada, el descenso se ve siempre, cada copa con su color y el renglón marcado llega hasta la diagonal
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("  copas().forEach((c,k)=>c.fuentes.forEach(f=>{\n    if(f.liga!==id)return;","""  // el descenso manda sobre las copas: se pinta antes y en la referencia va al final
  const bd=bajaDe(id),low=bd&&comp(bd.a),txt=bd?'Desciende a '+(low?low.name:''):'',prom=!!bd&&!!ids&&!!Lz&&!!Lz.etapas&&!!d.descenso&&d.descenso!=='anual';
  if(bd&&!prom)for(let i=n-bd.n;i<n;i++)poner(i,'var(--desc)',txt);
  let k=0;const van=c=>c.fuentes.reduce((s,f)=>s+(f.liga===id?Math.min(n,f.hasta)-f.desde+1:0),0);
  // si a una copa van casi todos, el color no dice nada: no se pinta
  copas().filter(c=>c.fuentes.some(f=>f.liga===id)&&(c.efecto||van(c)<n*.7)).forEach(c=>{const pintadas=ley.length;c.fuentes.forEach(f=>{
    if(f.liga!==id)return;""")
rep("    for(let i=a;i<=b;i++)poner(i,ZC[k%4],l);\n  }));\n","    for(let i=a;i<=b;i++)poner(i,ZC[k%4],l);\n  });if(ley.length>pintadas)k++;});\n")
rep("  const bd=bajaDe(id);if(bd){const low=comp(bd.a),txt='Desciende a '+(low?low.name:'');if(ids&&Lz&&Lz.etapas&&d.descenso&&d.descenso!=='anual'){","  if(bd){if(prom){")
rep("}else for(let i=n-bd.n;i<n;i++)poner(i,'var(--desc)',txt);}\n  return{z,ley};","}else{const q=ley.findIndex(x=>x[1]===txt);if(q>=0)ley.push(...ley.splice(q,1));}}\n  return{z,ley};")
css="""/* el puesto: el color va en una pieza de atrás, así el renglón marcado sigue entero hasta la diagonal, sin línea en el medio */
.t td.pos,.t td.pos[style*="var("]{position:relative;isolation:isolate;clip-path:none;background:none}.t td.pos::before{content:"";position:absolute;inset:0;z-index:-1;background:var(--z,transparent);clip-path:polygon(0 0,100% 0,calc(100% - 7px) 100%,0 100%)}
.t tr.ult td,.t tr.ult td.pos[style*="var("]{background:var(--marca)}.t tr.ult td.pos{box-shadow:1.5px 0 0 var(--marca)}
.t tr.link:hover td,.t tr.link:hover td.pos[style*="var("]{background:var(--panel2)}.t tr.link:hover td.pos{box-shadow:1.5px 0 0 var(--panel2)}
"""
i=s.index("</style>");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('tabla ok')
