# las llaves de las copas enteras en la pantalla (millav.js y millav.css)
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
i=s.index("    h+=`<h2>Eliminatorias</h2><div class=\"llaves\">`;");j=s.index("    h+=`</div>`;\n  }\n  return h+cuadroGoleadores(ui.copa);",i)
s=s[:i]+"    h+=`<h2>Eliminatorias</h2>`+cuadroCopa(cup,ui.copa);\n"+s[j+len("    h+=`</div>`;\n"):]
# las llaves de adentro de una liga o de una copa con etapas
rep("  let h='<div class=\"llaves\">';\n  for(let r=0;r<J;r++){","""  if(J===R&&R>1){
    const PT=(t,ro)=>{const o=[];let tap=false;if(t.bye)return{o,tap};for(let j=0;j<ro.n;j++){const m=t.ix&&t.ix[j]!=null&&L.rounds[ro.f+j]&&L.rounds[ro.f+j][t.ix[j]];if(!m||m[2]==null)continue;if(ocultos.has(m)){tap=true;continue;}o.push([m,ro.f+j+1]);}return{o,tap};};
    const rs=Array.from({length:R},(_,r)=>{const ro=e.cup.ko[r];return{n:nomRondaLl(e,r),ties:ro?ro.ties.map(t=>{const{o,tap}=PT(t,ro),lg=o.map(([m])=>m[0]===t.a?[m[2],m[3]]:[m[3],m[2]]),fin=t.w&&!tap;return{a:t.a,b:t.b,bye:t.bye,w:fin?t.w:null,legs:lg,tot:ro.n>2&&t.sr&&!tap?t.sr:null,pen:fin&&ro.n<3&&t.pen||null,nota:fin&&t.gv?'Pasó por gol de visitante':''};}):null};}),cid=Object.keys({...S.se.ligas}).find(k=>S.se.ligas[k]===L)||Object.keys(S.se.copas).find(k=>S.se.copas[k].L===L)||'';
    const q=e.cup.ko[R-1];return vCuadro('e'+cid+e.id,rs,(r,i)=>{const ro=e.cup.ko[r],t=ro.ties[i];return PT(t,ro).o.map(([m,fe],k)=>`<div class="ll-p">${ro.n===2?`<small>${k?'Vuelta':'Ida'}</small>`:ro.n>2?`<small>Partido ${k+1}</small>`:''}${partido(m,{gl:llGoles(m,goles(cid,'',m[0],m[1],m[2],m[3],fe))})}</div>`).join('');})+(q&&q.fin&&e.cup.ter?`<div class="ronda"><h3>Tercer puesto</h3>${cruce(e.cup.ter,q,1)}</div>`:'');
  }
  let h='<div class="llaves">';
  for(let r=0;r<J;r++){""")
rep("  if(/^pv[A-Z]/.test(a)){","  if(a==='llVer'||a==='llRon'){const X=b.closest('.cuadro'),q=a==='llRon'?v:X.dataset.vi;ui.ll={c:X.dataset.c,v:q==='c'?'c':+q,s:a==='llVer'?v:null};render();return;}\n  if(/^pv[A-Z]/.test(a)){")
js=open('/home/claude/scripts/millav.js').read()
i=s.index("function llaveEtapa(e,ocultos,L){");s=s[:i]+js+s[i:]
i=s.index("</style>");s=s[:i]+open('/home/claude/scripts/millav.css').read()+s[i:]
open(f,'w').write(s);print('llaves ok')
