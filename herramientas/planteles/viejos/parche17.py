f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("    else if(e.fijos&&e.fijos.length===z){","""    else if(e.regiones){
      // regiones [{p:[países],z:cuántos grupos}]: cada grupo es de clubes de la misma región; dentro de ella, por sorteo con bombos
      gs=[];for(const g of e.regiones){const de=ts.filter(t=>g.p.includes(S.teams[t].p)).sort((a,b)=>S.teams[b].lv-S.teams[a].lv),q=Array.from({length:g.z},()=>[]);for(let i=0;i<de.length;i+=g.z)shuffle(de.slice(i,i+g.z)).forEach((t,k)=>q[k].push(t));gs.push(...q);}
      for(const t of ts)if(!gs.some(g=>g.includes(t)))gs.reduce((a,b)=>b.length<a.length?b:a).push(t);
    }
    else if(e.fijos&&e.fijos.length===z){""")
rep("if(g){e.cup.zn={};g.grupos.forEach((l,k)=>l.forEach(t=>e.cup.zn[t]=k));}}","if(g){let r=0;const deR=k=>{if(!g.regiones)return k;let n=0;for(let i=0;i<g.regiones.length;i++){n+=g.regiones[i].z;if(k<n)return i;}return 0;};e.cup.zn={};g.grupos.forEach((l,k)=>l.forEach(t=>e.cup.zn[t]=deR(k)));}}".replace("let r=0;",""))
open(f,'w').write(s)
p='/home/claude/scripts/paq.py';s=open(p).read()
rep("c.get('pais') in('CAN',)","c.get('pais') in('CAN','NZL')")
rep("    def alta(s,c,p,pais=None):\n","    def alta(s,c,p,pais=None):\n        ex=EXTRA.get(f'{p}|{c[\"n\"]}')\n        if ex: c={**c,**{k:v for k,v in ex.items() if v and not c.get(k)}}\n")
rep("def ron(n):","EXTRA=leer(OUT+'escudos-extra.json') or {}\ndef ron(n):")
open(p,'w').write(s)
