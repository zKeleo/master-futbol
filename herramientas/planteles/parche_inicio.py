# La pantalla de inicio: el nombre con la letra del logo, los modos abajo y tu partida dentro del modo que estás jugando. Se corre último.
import sys
R='/home/claude/'
f=R+'master-futbol/index.html';s=open(f).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
i=s.index("  let dato='';\n  if(se.fin){const h=S.hist[nh-1]");j=s.index("${S.miPais?'':vElegirPais()}</div>`;\n}",i)
s=s[:i]+r"""  // qué club se muestra en la partida: el tuyo, el último campeón o el puntero
  let q=null;const h=nh&&S.hist[nh-1],hl=h&&h.ligas[ui.liga];
  if(S.mc){const p=mcPos(S.mc.club);q=[S.mc.club,nombre(S.mc.club),p?`${p[0]}.º en ${esc(p[2].name)}`:`Dirige ${esc(S.mc.dt.n)}`];}
  else if(se.fin&&hl)q=[hl.tabla[0][0],nombre(hl.tabla[0][0]),`Campeón de ${esc(hl.name)}`];
  else if(L&&se.fecha&&d){const t=posiciones(ui.liga);q=[t[0].id,nombre(t[0].id),`Puntero de ${esc(d.name)}, ${t[0].pts} puntos`];}
  const otra=PT.l.find(p=>S.mc?!p.mc:p.mc),otraTx=otra?`${esc(otra.n||otra.pais||otra.pack)}, temporada ${otra.year}`:'';
  const IC={sim:'<path d="M8 4h8v5a4 4 0 0 1-8 0z"/><path d="M8 6H5c0 3 1.3 4.500 3.200 4.800M16 6h3c0 3-1.300 4.500-3.200 4.800"/><path d="M12 13v4M8.500 20h7M10 17h4v3h-4z"/>',mc:'<path d="M12 3l7 3v5c0 5-3.200 8.300-7 10-3.800-1.700-7-5-7-10V6z"/><path d="M10 5v14M14 5v14"/>',mj:'<path d="M8.500 3L4 6l2 4 2-1v12h8V9l2 1 2-4-4.500-3c-.6 1.600-2 2.600-3.500 2.600S9.100 4.600 8.500 3z"/>'};
  const jugando=S.mc?['mc','Mi club']:['sim','Simulador'],modo=(k,n,tx,act)=>`<${act?'button':'div'} class="in-m${act?'':' no'}"${act?` data-act="${act}"`:''}>${ICO(IC[k],34)}<b>${n}</b><small>${tx}</small></${act?'button':'div'}>`;
  const yo=`<section class="in-yo"><header>${ICO(IC[jugando[0]],22)}<b>${jugando[1]}</b><span>${estado}</span></header>${q?`<div class="in-q">${dot(q[0])}<div><b>${esc(q[1])}</b><small>${q[2]}</small></div></div>`:''}<button class="btn prim" data-act="seguir">${se.fin?'Ver el cierre':se.fecha===0?'Empezar a jugar':'Seguir jugando'}</button></section>`;
  return `<div class="inicio">${escenaEstadio()}
<div class="in-c">
<header class="in-top"><h1><img src="nombre.webp" alt="Master Fútbol" width="1000" height="309"></h1><nav aria-label="Partidas"><button data-act="partidas">Mis partidas</button>${tiHay()?'<button data-act="tiAbrir">Tienda</button>':''}</nav></header>
<div class="in-b">${yo}${S.mc?modo('sim','Simulador',otraTx||'Mirá cómo sale todo','simIr'):modo('mc','Mi club',otraTx||'Dirigí un equipo','mcIr')}${modo('mj','Mi jugador','Pronto')}</div>
</div>
"""+s[j:]
rep('<link rel="preload" as="image" href="carga.webp">\n','<link rel="preload" as="image" href="carga.webp">\n<link rel="preload" as="image" href="nombre.webp">\n')
css="""/* el inicio: el nombre arriba, el estadio en el medio y los modos abajo */
.in-c{position:relative;z-index:1;box-sizing:border-box;height:100vh;height:100dvh;display:flex;flex-direction:column;justify-content:space-between;gap:12px;max-width:1240px;margin:0 auto;padding:max(14px,env(safe-area-inset-top)) max(3vw,22px,env(safe-area-inset-right)) max(16px,env(safe-area-inset-bottom)) max(3vw,22px,env(safe-area-inset-left))}
.in-top{display:flex;align-items:flex-start;justify-content:space-between;gap:16px}.in-top h1{margin:0;line-height:0}.in-top img{display:block;width:auto;height:clamp(84px,27vh,190px)}.in-top nav{display:flex;gap:8px;padding-top:4px}.in-top nav button{min-height:44px;padding:0 18px;border:1px solid var(--marca);border-radius:99px;background:rgba(14,26,54,.9);color:var(--texto);font-size:14px;font-weight:600;cursor:pointer}.in-top nav button:active{background:var(--resalta)}
.in-b{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr) minmax(0,1fr);gap:12px;align-items:stretch}.in-yo,.in-m{border-radius:18px;background:rgba(14,26,54,.94);color:var(--texto)}
.in-yo{display:grid;grid-template-columns:minmax(0,1fr);gap:10px 16px;align-items:center;padding:14px 16px 16px}.in-yo header{grid-column:1/-1;display:flex;align-items:center;gap:8px}.in-yo header svg{color:var(--lima)}.in-yo header b{font:700 18px/1 var(--tit);white-space:nowrap}.in-yo header span{margin-left:auto;font-size:12.5px;color:var(--texto2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.in-yo .btn.prim{grid-column:1/-1;min-height:52px;border-radius:13px;font-size:22px;box-shadow:0 5px 0 #8FB22C}.in-yo .btn.prim:active{box-shadow:0 2px 0 #8FB22C;transform:translateY(3px)}
.in-q{display:flex;align-items:center;gap:12px;min-width:0}.in-q .dot{width:42px;height:48px;margin:0}.in-q div{min-width:0}.in-q b{display:block;font:800 25px/1.05 var(--tit);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.in-q small{display:block;margin-top:2px;font-size:13px;color:var(--texto2);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.in-m{display:flex;flex-direction:column;align-items:flex-start;padding:14px 16px 15px;border:0;text-align:left;cursor:pointer;transition:background-color 120ms ease-out}.in-m:hover{background:var(--panel2)}.in-m:active{background:var(--resalta)}.in-m b{margin-top:auto;padding-top:10px;font:800 23px/1.05 var(--tit)}.in-m small{margin-top:3px;font-size:13px;line-height:1.3;color:var(--texto2)}.in-m.no{color:var(--texto2);cursor:default;background:rgba(14,26,54,.92)}.in-m.no:hover{background:rgba(14,26,54,.92)}
@media(max-width:760px){.in-yo header{flex-wrap:wrap;gap:4px 8px}.in-yo header span{margin-left:0;flex-basis:100%}.in-m{padding:12px 12px 13px}.in-m b{font-size:21px}.in-b{gap:9px;grid-template-columns:minmax(0,1.7fr) minmax(0,1fr) minmax(0,1fr)}}
@media(min-width:1000px) and (min-height:600px){.in-c{padding-top:30px;padding-bottom:34px}.in-yo{padding:22px 24px 26px;gap:16px 20px}.in-q .dot{width:62px;height:70px}.in-q b{font-size:36px}.in-q small,.in-yo header span,.in-m small{font-size:15px}.in-yo .btn.prim{min-height:62px;font-size:26px}.in-m{padding:22px 24px 24px}.in-m b{font-size:28px}}
"""
i=s.index("/* Mi club: los retos */");s=s[:i]+css+s[i:]
open(f,'w').write(s);print('inicio ok')
