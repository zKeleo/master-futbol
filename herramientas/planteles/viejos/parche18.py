f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
rep("    let o=[];\n    if(f.copa){const cup=S.se&&S.se.copas[f.copa];","""    if(f.paises){ // los mejores de esos países hasta juntar 'cuantos', contando los que ya entraron, con un tope por país
      const de=t=>S.teams[t]&&f.paises.includes(S.teams[t].p),por={};out.forEach(x=>{if(de(x.id)){const p=S.teams[x.id].p;por[p]=(por[p]||0)+1;}});
      let n=f.cuantos-out.filter(x=>de(x.id)).length;
      for(const t of Object.keys(S.teams).filter(t=>de(t)&&!usados.has(t)&&!S.teams[t].filial).sort((a,b)=>S.teams[b].lv-S.teams[a].lv)){if(n<=0)break;const p=S.teams[t].p;if((por[p]||0)>=(f.tope||99))continue;por[p]=(por[p]||0)+1;add(t,50);n--;}
      continue;
    }
    if(f.copa&&f.ultimas){ // campeones de las últimas ediciones ya terminadas
      const y=new Map();for(const[a,t]of(S.campeones&&S.campeones[f.copa])||[])y.set(a,t);for(const h of S.hist)if(h.year<S.year&&h.copas[f.copa])y.set(h.year,h.copas[f.copa].champ);
      [...y].filter(([a])=>a>=S.year-f.ultimas&&a<S.year).sort((a,b)=>b[0]-a[0]).forEach(([,t])=>add(t,1));continue;
    }
    let o=[];
    if(f.copa){const cup=S.se&&S.se.copas[f.copa];""")
rep("if(f.lista){n+=Math.min(f.cuantos|0,f.lista.length);continue;}","if(f.lista){n+=Math.min(f.cuantos|0,f.lista.length);continue;}if(f.paises){n+=f.cuantos|0;continue;}if(f.ultimas)continue;")
rep("   {equipo}                                        siempre el mismo\n","   {equipo}                                        siempre el mismo\n   {copa,ultimas:4}                                los campeones de esas últimas ediciones\n   {paises:[…],cuantos,tope}                       los de mejor nivel de esos países hasta llegar a 'cuantos' (tope por país)\n   c.cada={n:4,desde:2029}: la copa se juega cada tantos años.\n")
rep("function armarTemporada(){\n","// las copas que tocan este año\nconst tocaCopa=(c,y)=>!c.cada||(y>=c.cada.desde&&(y-c.cada.desde)%c.cada.n===0);\nconst proximaCopa=(c,y)=>{if(!c.cada)return y;const{n,desde}=c.cada;return y<=desde?desde:desde+Math.ceil((y-desde)/n)*n;};\nfunction armarTemporada(){\n")
rep("copas().filter(c=>c.cuando==='durante'&&!c.efecto)){","copas().filter(c=>c.cuando==='durante'&&!c.efecto&&tocaCopa(c,S.year))){")
rep("let pend=copas().filter(c=>c.cuando==='despues'||c.efecto)","let pend=copas().filter(c=>(c.cuando==='despues'||c.efecto)&&tocaCopa(c,S.year))")
rep("mundial_clubes:'Mundial de Clubes'};","mundial_clubes:'Mundial de Clubes',intercontinental_fifa:'Intercontinental de la FIFA',caf_supercopa:'Supercopa de África',ofc_pro:'Liga Profesional de Oceanía',afc_challenge:'Challenge League de Asia'};")
rep("['liga','copa','champions','libertadores','concachampions','afc_elite','caf_champions','ofc_champions','mundial_clubes',","['liga','copa','champions','libertadores','concachampions','afc_elite','caf_champions','ofc_champions','mundial_clubes','intercontinental_fifa','ofc_pro',")
rep("'afc_two','caf_confed',","'afc_two','caf_confed','caf_supercopa','afc_challenge',")
# validador
rep("        if(f.lista!=null){","        if(f.paises!=null){if(!Array.isArray(f.paises)||!(f.cuantos>=1))e(`La copa ${q} tiene una lista de países que no cierra.`);continue;}\n        if(f.lista!=null){")
rep("    if(f.lista)return`<div class=\"fuente\">","    if(f.paises||f.ultimas)return`<div class=\"fuente\"><span style=\"flex:1 1 auto\">${f.ultimas?`Campeones de las últimas ${f.ultimas} ediciones de ${esc(nomComp(f.copa))}`:`Los mejores de ${f.paises.length} países, hasta juntar ${f.cuantos}`}</span><button class=\"x\" data-act=\"quitarF\" data-i=\"${i}\" aria-label=\"Quitar\">×</button></div>`;\n    if(f.lista)return`<div class=\"fuente\">")
open(f,'w').write(s)
