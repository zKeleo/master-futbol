/* Mi jugador: la convocatoria a la selección. La lista es una hoja escrita por el técnico */
(()=>{
__mj.seleccion=()=>{
  const v=new Set(),L=Object.entries(S.jug).flatMap(([t,l])=>l.map(j=>[j,t])).filter(([j])=>j[3]==='URU'&&edadJ(j)<35).sort((a,b)=>b[0][5]-a[0][5]).filter(([j])=>{const k=apellidoJ(j[0],j[3]);return k.length<12&&!v.has(k)&&v.add(k);});
  const g=(p,n)=>L.filter(([j])=>j[2]===p).slice(0,n).map(([j])=>`<li>${esc(apellidoJ(j[0],j[3]))}</li>`).join('');
  const yo='<li class="yo">Silvera</li>';
  const pa=(d,r,l)=>`<div class="sl-p"><b>${r}</b><span>${d}, ${l}</span></div>`;
  return`<div class="ptd sl"><div class="sl-y">${mjFig(0,null,19,{vb:'0 14 270 302',col:['#7DB9E8','#7DB9E8','#F7F9FC']})}</div>
<div class="sl-d"><h1>Te convocaron</h1><p>El técnico de Uruguay te vio y te quiere en la próxima doble fecha</p>
<div class="sl-h"><div><h2>Arqueros</h2><ul>${g('P',3)}</ul></div><div><h2>Defensas</h2><ul>${g('D',5)}</ul></div><div><h2>Volantes</h2><ul>${g('M',5)}</ul></div><div><h2>Delanteros</h2><ul>${g('A',4)}${yo}</ul></div></div>
<div class="sl-f">${pa('Jueves','Paraguay','de local')}${pa('Martes','Chile','de visitante')}<button class="btn prim">Ir con la selección</button></div></div></div>`;};
})()
