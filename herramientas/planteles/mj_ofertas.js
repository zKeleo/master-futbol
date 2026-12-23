/* Mi jugador: las ofertas al terminar la temporada. Tres clubes con los mismos datos en el mismo lugar; el elegido va primero, con borde blanco y el único botón lima */
(()=>{
// letra oscura o clara según qué tan claro es el color del club: el nombre siempre va sobre color liso
const lum=c=>{const h=/^#(..)(..)(..)/.exec(c);if(!h)return .3;const f=x=>{x=parseInt(x,16)/255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4;};return .2126*f(h[1])+.7152*f(h[2])+.0722*f(h[3]);};
const OF=()=>[
 {t:M.pen,de:'Uruguay',rol:'Titular',ju:85,jt:'Casi siempre',pl:'25 mil',an:3,co:'Libertadores',si:1},
 {t:M.bos,de:'Tu club',rol:'Figura del equipo',ju:100,jt:'Siempre',pl:'9 mil',an:2,co:'No juega'},
 {t:M.rac,de:'Argentina',rol:'Vas a pelear el puesto',ju:40,jt:'De a ratos',pl:'40 mil',an:4,co:'Sudamericana'}];
const tarjeta=o=>{const[a,b]=colores(S.teams[o.t]),cl=lum(a)>.2;
return`<article class="of-c${o.si?' si':''}" style="--c1:${a};--c2:${b};--cl:${cl?'#0B1530':'#fff'}"><header>${dot(o.t)}<div><h2>${esc(nombre(o.t))}</h2><small>${o.de}</small></div><i class="of-f" aria-hidden="true"></i></header>
<div class="of-r">${camiseta(o.t,M.n,false,96)}<div><b>${o.rol}</b><span>Jugás ${o.jt.toLowerCase()}</span><i role="img" aria-label="${o.ju} de 100"><u style="width:${o.ju}%"></u></i></div></div>
<dl><div><dt>Sueldo</dt><dd>US$ ${o.pl} <small>por mes</small></dd></div><div><dt>Contrato</dt><dd>${o.an} años</dd></div><div><dt>Copas</dt><dd${o.co==='No juega'?' class="no"':''}>${o.co}</dd></div></dl>
<footer>${o.si?`<button class="btn prim">Firmar con ${esc(nombre(o.t))}</button><button class="btn of-mas">Pedir más plata</button>`:'<button class="btn">Ver esta oferta</button>'}</footer></article>`;};
__mj.ofertas=()=>mjTit('Te quieren','Terminó la temporada y se te vence el contrato')+`<main class="of">${OF().map(tarjeta).join('')}</main>`;
})()
