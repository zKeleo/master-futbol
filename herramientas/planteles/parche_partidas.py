# Mis partidas: borrar o cambiar de partida no le saca los escudos a la tarjeta de las otras. Va después de parche_vuelta.py
f='/home/claude/master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# la tarjeta conserva el escudo que ya tenía si las imágenes todavía no se cargaron
rep("  const top=S.mc&&S.teams[S.mc.club]?[S.teams[S.mc.club]]:Object.values(S.teams).filter(t=>!mp||t.p===mp).sort((a,b)=>b.lv-a.lv).slice(0,3);\n","  const top=ptTop(S),antes=x.top||[];\n")
rep("top:top.map(t=>({c:colores(t),e:t.escudo==='db'?ESC[t.id]||null:null}))","top:top.map(t=>{const c=colores(t),v=antes.find(q=>q.i?q.i===t.id:q.e&&String(q.c)===String(c));return{i:t.id,c,e:t.escudo==='db'?ESC[t.id]||(v?v.e:null):null};})")
rep("function ptAnotar(){\n","""// los escudos de la tarjeta: el de tu club, o los tres mejores de tu país
function ptTop(s){const mp=s.miPais,m=s.mj&&s.mj.sl&&s.mj.sl.c?s.mj.sl.c.mc:s.mc;return m&&s.teams[m.club]?[s.teams[m.club]]:Object.values(s.teams).filter(t=>!t.sel&&(!mp||t.p===mp)).sort((a,b)=>b.lv-a.lv).slice(0,3);}
// las tarjetas que ya habían quedado sin escudo se completan una vez con lo que esa partida tiene guardado
async function ptSana(){
  let n=0;for(const x of PT.l.slice()){if(x.sano||x.id===(S.gid||'p1')||!(x.top||[]).length||x.top.every(t=>t.e))continue;
    try{const t=await dbLeer('partidas',x.id);if(!t)continue;const L=ptTop(JSON.parse(t)),top=[];for(const q of L)top.push({i:q.id,c:colores(q),e:q.escudo==='db'?await dbLeer('e',x.id+'|'+q.id)||null:null});x.top=top;x.sano=1;n++;}catch(e){}}
  if(n){try{localStorage.setItem(PT_CLAVE,JSON.stringify(PT));}catch(e){}if(ui.partidas||ui.tab==='inicio')render();}
}
function ptAnotar(){
""")
rep("db.close();if((S.gid||'p1')===g)render();}catch(e){}}","db.close();if((S.gid||'p1')===g){ptAnotar();render();}}catch(e){}ptSana();}")
# si se borra la abierta, sigue la primera que se pueda abrir; una nueva nunca pisa el lugar de otra
a=s.index("  if(id===(S.gid||'p1')){const o=PT.l[0],t=o&&await dbLeer");b=s.index("ui.partidas=!!PT.l.length;}",a)
s=s[:a]+"""  if(id===(S.gid||'p1')){
    let o=null,st=null;for(const q of PT.l){try{const t=await dbLeer('partidas',q.id);if(t){st=normalizar(JSON.parse(t));o=q;break;}}catch(e){}}
    if(st){ptPoner(st);S.gid=o.id;usarMiPais();guardarYa();escCargar().then(escArregla);}
    else{let k=1;while(PT.l.some(p=>p.id==='p'+k))k++;ptPoner(inicial());S.gid='p'+k;armarTemporada();guardarYa();}
    """+s[b:]
open(f,'w').write(s);print('partidas ok')
