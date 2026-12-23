f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("gs=e.fijos.map(l=>l.filter(t=>ts.includes(t)));","gs=e.fijos.map(l=>ts.filter(t=>l.includes(t)||l.includes(S.teams[t].p)));")
rep("(e.fijos: una lista de clubes por zona)","(e.fijos: una lista de clubes o de países por zona)")
rep("    llaveRonda(L,e,0);return;\n","    // cruces 'zona': mientras queden varios de cada conferencia, se enfrentan entre ellos; la final es entre los dos campeones\n    if(e.cruces==='zona'){const g=L.etapas.slice(0,L.etapas.indexOf(e)).reverse().find(x=>x.grupos&&x.grupos.length>1);if(g){e.cup.zn={};g.grupos.forEach((l,k)=>l.forEach(t=>e.cup.zn[t]=k));}}\n    llaveRonda(L,e,0);return;\n")
rep("  else for(let i=0;i<resto.length/2;i++)ties.push(mk(resto[i],resto[resto.length-1-i]));\n  return {ties};","""  else{
    let gs=[resto];if(cup.zn){const z={};resto.forEach(t=>(z[cup.zn[t]]=z[cup.zn[t]]||[]).push(t));const q=Object.values(z);if(q.every(g=>g.length%2===0))gs=q;}
    for(const g of gs)for(let i=0;i<g.length/2;i++)ties.push(mk(g[i],g[g.length-1-i]));
  }
  return {ties};""")
rep("cruces 'posicion' o 'sorteo'; rondas","cruces 'posicion', 'sorteo' o 'zona' (dentro de la conferencia hasta la final); rondas")
rep("segm('emCz',[['posicion','El mejor con el peor'],['sorteo','Por sorteo']],","segm('emCz',[['posicion','El mejor con el peor'],['sorteo','Por sorteo'],...(e.cruces==='zona'?[['zona','Por conferencia']]:[])],")
rep("fijos: una lista de clubes","fijos: una lista de clubes")
open(f,'w').write(s)
