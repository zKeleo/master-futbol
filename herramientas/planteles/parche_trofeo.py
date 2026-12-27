# Un trofeo para cada torneo (mitrofeo.js y .css). Va después de parche_torneos.py y ANTES de parche_csp.py. python3 parche_trofeo.py [index]
# Si al lado del juego está per/copas.webp (la lámina de recorta_copas.py), la usa y la suma al sw.js; si no, todo sigue con la copa dibujada de siempre.
import sys,os
f=sys.argv[1] if len(sys.argv)>1 else '/home/claude/master-futbol/index.html';s=open(f,encoding='utf-8',newline='').read();A=os.path.dirname(os.path.abspath(__file__))+'/';C=os.path.dirname(os.path.abspath(f))+'/'
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:130]);s=s.replace(a,b)
assert 'function trHtml(' not in s,'este parche ya está puesto'
hay=os.path.exists(C+'per/copas.webp') and os.path.exists(C+'per/copas-m.webp')
# la pantalla de imagen e importancia del creador se cambia entera: la de antes, afuera
i=s.index("function pkTImagen(c){");j=s.index("\n}\n",i)+3;s=s[:i]+s[j:]
rep("/* ---------- render y eventos ---------- */\n",open(A+'mitrofeo.js',encoding='utf-8').read().replace('const TR_HAY=0;',f'const TR_HAY={int(hay)};').rstrip()+"\n\n/* ---------- render y eventos ---------- */\n")
i=s.index("</style>",s.index("Master Fútbol, dirección A"));s=s[:i]+open(A+'mitrofeo.css',encoding='utf-8').read().rstrip()+"\n"+s[i:]

# --- 1. el dato: paquete de afuera, creador, exportar y partidas ---
rep("d.logo=c.logo;else A.sinImg++;}\n    pk.competiciones.push(d);","d.logo=c.logo;else A.sinImg++;}if(trEntra(c,d))A.sinImg++;\n    pk.competiciones.push(d);")
rep("...pk.competiciones.filter(c=>c.logo).map(c=>[c,'logo']),","...pk.competiciones.filter(c=>c.logo).map(c=>[c,'logo']),...pk.competiciones.filter(c=>typeof c.trofeo==='string').map(c=>[c,'trofeo']),")
rep("efecto sin inicio cada logo col metal imp tramo'","efecto sin inicio cada logo col metal imp tramo trofeo'")
rep("for(const k of['logo','col','metal','imp','tramo'])delete o[k];msComp(c,o);","for(const k of['logo','col','metal','imp','tramo','trofeo'])delete o[k];msComp(c,o);trEntra(c,o);trBien(o);")
rep("for(const c of st.comps)if(c.logo==='db')L.push('c~'+c.id);","for(const c of st.comps){if(c.logo==='db')L.push('c~'+c.id);if(c.trofeo==='db')L.push('r~'+c.id);}")
rep("for(const c of st.comps)if(c.logo)msGuarda(c,'logo','c~'+c.id);","for(const c of st.comps){if(c.logo)msGuarda(c,'logo','c~'+c.id);trBien(c);if(typeof c.trofeo==='string')msGuarda(c,'trofeo','r~'+c.id);}")
rep("if(s)d.logo=s;else delete d.logo;}return d;});","if(s)d.logo=s;else delete d.logo;}if(d.trofeo==='db'){const s=msSrc('db','r~'+c.id);if(s)d.trofeo=s;else delete d.trofeo;}return d;});")
rep("for(const c of s.comps||[]){if(c.col!=null","for(const c of s.comps||[]){if(!c||typeof c!=='object')continue;trBien(c);if(c.col!=null")
rep("n+=(c.logo||'').length*k;","n+=((c.logo||'').length+(typeof c.trofeo==='string'?c.trofeo.length:0))*k;")
rep("if((S.gid||'p1')===g){ptAnotar();render();}}catch(e){}ptSana();}","if((S.gid||'p1')===g){ptAnotar();trPrepara();render();}}catch(e){}ptSana();}")
rep("escGuardar(ESC_NUEVOS);}ESC_NUEVOS=null;","escGuardar(ESC_NUEVOS);trPrepara();}ESC_NUEVOS=null;")
# el creador: elegir modelo; y el metal elegido a mano se guarda aunque sea oro (ahora a algunos les toca plata o bronce)
rep("if(c.logo===null)cdpPC(o,'logo',null);","if(c.logo===null)cdpPC(o,'logo',null);if('trofeo'in c)cdpPC(o,'trofeo',trNum(+c.trofeo)||null);")
rep("cdpPC(o,'metal',paqDe(c.metal,['plata','bronce'])||null);","cdpPC(o,'metal',c.metal!==trAuto(o,[...CDP.p.C.values()]).t&&paqDe(c.metal,TR_MET)||null);")
rep("metal:c.metal||'oro',imp:c.imp||''","metal:trQue(c,[...CDP.p.C.values()]).t,trofeo:c.trofeo||'',imp:c.imp||''")

# --- 2. donde sale la copa ---
i=s.index("const msCopa=id=>{");j=s.index("\n",i);s=s[:i]+"const msCopa=id=>trDib(id,{alto:0,k:'ll-co'});"+s[j:]
rep("${cid?msCopa(cid):LL_COPA}","${cid?msCopa(cid):trDibDe(null,{alto:0,k:'ll-co'})}")
rep("<div class=\"s-fi\">${LL_COPA}<b>","<div class=\"s-fi\">${trDibDe({m:t.k==='mu'?5:7,t:'oro'},{alto:0,k:'ll-co'})}<b>") # la de selecciones
rep("${msLogo(d.id,'md')||icoCopa}<span class=\"cc-t\">","${trDib(d.id,{alto:32})}<span class=\"cc-t\">")
rep("${msLogo(c.id,'md')||icoCopa}<div><span>","${trDib(c.id,{alto:34})}<div><span>")
rep("<div class=\"vit-item\"><b class=\"num\">","<div class=\"vit-item\">${trDib(id,{alto:34})}<b class=\"num\">")
rep("<div class=\"vit-item falta\"><span>","<div class=\"vit-item falta\">${trDib(c.id,{alto:28,apagado:true})}<span>")
rep("${msLogo(cur,'md')}<span><small>","${msLogo(cur,'md')||trDib(cur,{alto:34})}<span><small>")
rep("${a.g.length?`${MJ_COPITA}${","${a.g.length?`${trDe(a.y,a.t,a.g[0],{alto:26})}${")
# la vitrina de la ficha: cada renglón con el trofeo de su torneo
rep("nom[k]=c.name;mias[k]=(mias[k]||0)+((T[c.id]||[]).length);}","nom[k]=c.name;tri[k]=tri[k]||c.id;mias[k]=(mias[k]||0)+((T[c.id]||[]).length);}")
rep("  const nom={...NOM_TIT};\n","  const nom={...NOM_TIT},tri={};\n")
rep("return v+m?`<li><b>${v+m}</b><span>","return v+m?`<li><b>${trDib(tri[k]||k,{alto:36})}${v+m}</b><span>")
# la prensa: el que salió campeón, con su trofeo
rep("peso:peso+impP(cup.def),cid:id});","peso:peso+impP(cup.def),cid:id,tr:fin&&!cup.def.efecto?1:0});")
rep("peso:70+impP(comp(cid)),cid});}","peso:70+impP(comp(cid)),cid,tr:1});}")
# la llave que define una liga: el trofeo de esa liga
rep("m[2],m[3],fe))})}</div>`).join('');})+(q&&q.fin","m[2],m[3],fe))})}</div>`).join('');},cid)+(q&&q.fin")
rep("${x.cid?msLogo(x.cid,'ch'):''}${esc(x.titulo)}","${x.tr?trDib(x.cid,{alto:24}):x.cid?msLogo(x.cid,'ch'):''}${esc(x.titulo)}")

# el festejo: el final del partido en que saliste campeón, y el cierre del año del futbolista
rep("<p class=\"pt-f\">${fr}</p>","${/^¡Campeones/.test(cop)?`<p class=\"pt-f tr-fin\">${trDib(p.c,{alto:44})}<span>${fr}</span></p>`:`<p class=\"pt-f\">${fr}</p>`}")
rep("?`<p class=\"mj-go\">${cop||p.go.map(","?`<p class=\"mj-go${/^¡Campeones/.test(cop)?' tr-fin':''}\">${/^¡Campeones/.test(cop)?trDib(p.c,{alto:36}):''}${cop||p.go.map(")
rep("<p class=\"${gan.length?'':'no'}\">${ti}</p>","<p class=\"${gan.length?'tr-an':'no'}\">${gan.length?`<i>${[...(F.camp?[F.l]:[]),...F.cop].slice(0,3).map(n=>trDe(S.year,S.mc.club,n,{alto:38})).join('')}</i>${[...(F.camp?[F.l]:[]),...F.cop].slice(0,gan.length>2?1:2).map(n=>`<span>${esc(n)}</span>`).join('')}${gan.length>2?`<span>y ${gan.length-1} más</span>`:''}`:ti}</p>")

# --- 3. el creador ---
rep("[['img','Imagen e importancia',c.logo?'Con imagen propia':'La copa dibujada del juego']]","[['img','Trofeo, logo e importancia',trResumen(c)]]")
rep("${nue?pkTPan('Nuevo torneo'","${K.trs?trPanel(des):nue?pkTPan('Nuevo torneo'")
rep("'Este país todavía no tiene torneos.'}</p>`}</div></section>","'Este país todavía no tiene torneos.'}</p>`}${trFila()}</div></section>")
rep("K.seg='';if(a!=='pkTDo')K.dice='';","K.seg='';K.trs=null;if(a!=='pkTDo')K.dice='';")
rep("  if(a==='pkTVer'){K.tor=v;K.mas=0;}","  if(/^pkTR/.test(a))trAct(a,da);\n  else if(a==='pkTVer'){K.tor=v;K.mas=0;}")
open(f,'w',encoding='utf-8',newline='').write(s)
# --- 4. sin internet: la lámina entra en lo que se guarda ---
w=C+'sw.js'
if hay and os.path.exists(w):
    q=open(w,encoding='utf-8',newline='').read()
    if 'per/copas.webp' not in q:
        assert q.count("'per/banderas.webp'")==1;open(w,'w',encoding='utf-8',newline='').write(q.replace("'per/banderas.webp'","'per/copas.webp', 'per/copas-m.webp', 'per/banderas.webp'"))
print('trofeos ok,','con' if hay else 'SIN','lámina,',len(s))
