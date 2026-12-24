# el puesto exacto de cada jugador (mipos.js). Va después de parche_part.py
import re
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
# datos: el paquete lo trae en el lugar 10 de cada jugador
rep("[t.id]=e.pl.map(j=>j.slice());","[t.id]=e.pl.map(j=>{const r=j.slice(0,10);r[10]=null;if(j[10])r[12]=''+j[10];return r;});")
rep("e.pl=S.jug[t.id].map(j=>j.slice(0,10));","e.pl=S.jug[t.id].map(j=>[...j.slice(0,10),puDe(j)]);")
rep("slice(0,26);for(const t of Object.values(st.teams))t.lv=","slice(0,26);for(const k in st.jug)puReparte(st.jug[k]);st.puV=1;for(const t of Object.values(st.teams))t.lv=")
rep("function mcRinde(j,p){const k=jk(j),e=mcEn(k),q=j[2]===p?0:(j[2]==='P')!==(p==='P')?34:(p==='D'&&j[2]==='A')||(p==='A'&&j[2]==='D')?14:7;","function mcRinde(j,p){const k=jk(j),e=mcEn(k),q=puLejos(j,p);")
rep("[i<d?'D':i<d+m?'M':'A',x,y])];};","[i<d?'D':i<d+m?'M':'A',x,y])].map((s,i)=>[...s,puLugar(k,i,...s)]);};")
rep("sl.forEach(([p],i)=>{const j=m.on[i]&&mcJ(m.on[i]);","sl.forEach(([,,,p],i)=>{const j=m.on[i]&&mcJ(m.on[i]);")
i=s.index("  const L=mcL().filter(j=>!mcNo(jk(j)));\n  for(const nat of[true,false])");j=s.index("\n",s.index("for(const nat of",i))
s=s[:i]+"  const L=mcL().filter(j=>!mcNo(jk(j))),B=puArma(L.filter(j=>!usa.has(jk(j))),sl.map(s=>s[3]),(j,c)=>mcRinde(j,c)-(mcEn(jk(j))<45?20:0),on.map(k=>k&&mcJ(k)));B.forEach((j,i)=>{if(j)on[i]=jk(j);});"+s[j:]
rep("p=sl[i][0];let b=null,bv=mcRinde(j,p);","p=sl[i][3];let b=null,bv=mcRinde(j,p);")
rep("p0=sel>=0?sl[sel][0]:null;","p0=sel>=0?sl[sel][3]:null;")
s=s.replace("(p0?mcRinde(b,p0)-mcRinde(a,p0)","(p0!=null?mcRinde(b,p0)-mcRinde(a,p0)").replace("nvC(p0?Math.round(mcRinde(j,p0)):j[5])}\">${p0?Math","nvC(p0!=null?Math.round(mcRinde(j,p0)):j[5])}\">${p0!=null?Math")
rep("const ju=sl.map(([p,x,y],i)=>{","const ju=sl.map(([,x,y,p],i)=>{")
rep("+jugNv(Math.round(mcRinde(j,p)))+(mcAm(k)===4?","+jugNv(Math.round(mcRinde(j,p)))+puFuera(j,p)+(mcAm(k)===4?")
rep("`¿Quién entra por ${esc(apellidoJ(j0[0],j0[3]))}?`","PUS[p0][1]")
rep(":'Suplentes'}</h2><div class=\"mc-lista\">",":'Suplentes'}</h2>${j0&&puNota(j0,p0)?`<p class=\"pu-no\">${puNota(j0,p0)}</p>`:''}<div class=\"mc-lista\">")
# el partido
rep("j?mcRinde(j,sl[i][0]):null;","j?mcRinde(j,sl[i][3]):null;")
rep("const b=pvBanco(p,sl[i][0])[0];","const b=pvBanco(p,sl[i][3])[0];")
rep("pvBanco=(p,pu)=>mcL().filter(j=>p.en[jk(j)]==null&&!mcNo(jk(j))).sort((a,b)=>mcRinde(b,pu||b[2])-mcRinde(a,pu||a[2]));","pvBanco=(p,pu)=>mcL().filter(j=>p.en[jk(j)]==null&&!mcNo(jk(j))).sort((a,b)=>pu==null?b[5]-a[5]:mcRinde(b,pu)-mcRinde(a,pu));")
i=s.index("  for(const p of['P','D','M','A'])J.map((j,i)=>[j,i])");j=s.index("  return{on,b};",i)
s=s[:i]+"""  const U=J.filter(j=>true).sort((a,b)=>b[5]-a[5]).slice(0,28),pon=j=>{const i=J.indexOf(j),x=P.findIndex(r=>r.j===i);return{j:j.slice(0,6),x,w:x<0?0:P[x].w};},E=puArma(U,mcSlots(f).map(s=>s[3]),(j,c)=>j[5]-puLejos(j,c));
  E.forEach(j=>on.push(pon(j)));for(const p of['D','M','A'])U.filter(j=>j[2]===p&&!E.includes(j)).slice(0,2).forEach(j=>b.push(pon(j)));
"""+s[j:]
rep("lin=q=>{const a=[],b=p.ri.on.filter(o=>o.j[2]===q).map(o=>o.j[5]);","sr=mcSlots(p.rf),lin=q=>{const a=[],b=p.ri.on.filter((o,i)=>sr[i]&&sr[i][0]===q).map(o=>o.j[5]);")
# lo que se lee
s=s.replace("${pue(j[2])}","${puj(j)}")
rep("<p>${PUESTO[j[2]]}, ${ed} años","<p>${puTx(j)}, ${ed} años");rep("<dt>Puesto</dt><dd>${PUESTO[j[2]]}</dd>","<dt>Puesto</dt><dd>${puTx2(j)}</dd>")
s=s.replace("`<p>${PUESTO[j[2]]}${NACION","`<p>${puTx(j)}${NACION").replace("<span>${PUESTO[j[2]]}, ${edadJ(j)} años, nivel","<span>${puTx(j)}, ${edadJ(j)} años, nivel").replace("<small>${PUESTO[x[2]]}, ${edadJ(x)}","<small>${puTx(x)}, ${edadJ(x)}")
rep("<p>${PUESTO[j[2]]}, ${e} años<br>","<p>${puTx2(j)}<br>${e} años<br>")
s=s.replace('${PUESTO[c.j[2]]}','${puTx(c.j)}')
# el mercado busca por línea o por puesto
rep("if(q.pu&&j[2]!==q.pu)continue;","if(q.pu&&(q.pu.length>1?!puDe(j).includes(q.pu[1]):j[2]!==q.pu))continue;")
m=re.search(r"\[\['','[^']*'\],\.\.\.PUESTOS\],q\.pu\)",s) or re.search(r"mrcSel\('pu','[^']*',(.{0,200}?),q\.pu\)",s);assert m;print(m.group(0)[:160])
MP=m.group(0)
a=MP[MP.index("[["):] if MP.startswith("mrcSel") else MP
s=s.replace(MP,MP.replace(",q.pu)",".flatMap(o=>[o,...PUS.map((x,c)=>['='+c,'\\u2003'+x[1]]).filter((x,c)=>o[0]&&PU_L(c)===o[0]&&c)]),q.pu)"))
js=open('/home/claude/scripts/mipos.js').read()+"// el puesto del jugador, siempre a la vista: en rojo cuando está lejos de lo suyo\nconst puFuera=(j,c)=>{const q=+puDe(j)[0];return`<i class=\"fp${puLejos(j,c)>3?'':' p'+PU_L(q)}\">${PUS[q][0]}</i>`;};\n// puestos corregidos a mano (los avisó el usuario): nombre|año, lo que traía el paquete y lo que va\nconst PU_COR=[['José Alberti',1997,'7','17','D']],puCorrige=J=>{for(const k in J||{})for(const j of J[k])for(const c of PU_COR)if(j[0]===c[0]&&j[4]===c[1]&&j[12]===c[2]){j[12]=c[3];j[2]=c[4];}if(!PU_M){PU_M=new Map();for(let i=0;i<PU_URU.length;i+=8)PU_M.set(PU_URU.slice(i,i+6),PU_URU.slice(i+6,i+8).trim());}for(const k in J||{})for(const j of J[k]){if(j[13]||j[3]!=='URU'&&!/^t\\d+$/.test(k))continue;const q=PU_M.get(hash(j[0]+'|'+j[4]).toString(36).padStart(6,'0'));if(q)j[12]=q;}};\n// los puestos de Primera de Uruguay, revisados uno por uno (arma_datos29.py)\nlet PU_M=null;const PU_URU='"+open('/home/claude/scripts/uru_pu29.txt').read()+"';\n"
i=s.index("/* ---------- Mi club ----------");s=s[:i]+js+s[i:]
rep("async function escArregla(){\n","async function escArregla(){\n  puPone();\n")
css=""".pu-no{margin:0 0 6px;font-size:12.5px;line-height:1.35;color:var(--texto2)}.pu-no b{color:var(--texto)}
.ju .fp{position:absolute;left:auto;right:calc(50% + 16px);top:9px;isolation:isolate;width:auto;min-width:25px;margin:0;padding:3px 0 2px;font-style:normal!important;font:800 11px/1 var(--tit);text-align:center;color:#fff}.ju .fp::before{content:"";position:absolute;inset:0;z-index:-1;transform:skewX(-14deg);border-radius:3px;background:#C2453B}
.fj dd small,.jg p small{display:block;font:400 12px/1.2 system-ui,sans-serif;color:var(--texto2)}
@media(min-width:1000px) and (min-height:600px){.ju .fp{right:calc(50% + 26px);top:17px;font-size:15px;min-width:30px;padding:3px}}
"""
i=s.index("</style>");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('puestos exactos ok')

s=open(f).read()
rep("for(const k in st.jug)puReparte(st.jug[k]);st.puV=1;","puCorrige(st.jug);for(const k in st.jug)puReparte(st.jug[k]);st.puV=1;")
rep("function normalizar(s){","function normalizar(s){if(s&&s.jug)puCorrige(s.jug);",1)
open(f,'w').write(s)
