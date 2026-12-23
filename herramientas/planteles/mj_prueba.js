/* La jugada del volante, armada por capas para poder moverla: ver mj_prueba_vivo.js */
__mj.prueba=()=>{
  const J=mjJ,P=J.mira([-46,-52,33],[-16,2,0],1320,741,185),yo={x:-30.8,y:6.9},bo={x:-8.3,y:7.2},[a,b]=colores(S.teams[M.bos]),C3=J.C3;
  return`<div class="ptd jg jgviva jv-elige"><svg class="pr-fo" viewBox="0 0 844 390" aria-hidden="true">${J.cancha(P)}</svg>
<svg class="pr-ge" viewBox="0 0 844 390" role="img" aria-label="La jugada: Pereyra tiene la pelota y Bonfiglio pica entre los centrales"><g id="pr-r">${J.red(P)}</g><g id="pr-d"></g>${J.palos(P)}<g class="pr-tr jv-filtrar">${J.trazo(P,[[-29,7.3],[-18.7,7.5],[-9.3,6.7]],C3.pase,'pase')}</g><g class="pr-tr jv-afuera">${J.trazo(P,J.bez([-29.3,5.7],[-19.5,-9],[-.2,-2.6]),C3.tiro,'tiro')}</g><g class="pr-tr jv-banda">${J.trazo(P,[[-31.2,10.4],[-29.4,14.7],[-25.3,17.9],[-19.9,17.2]],C3.encara,'aire')}</g><g class="pr-le">${J.anillo(P,yo)}</g><g id="pr-g"></g><g class="pr-le">${J.abajo(P,yo,'Pereyra')}${J.arriba(P,bo,'Bonfiglio',3)}</g></svg>
<header class="pt-cab"><span class="pz"><b>Tu jugada</b><i class="num">1 de 4</i></span></header>${mjMarca(M.bos,M.nac,'0 - 0',"34'")}
<div class="jg-op an">${J.boton('filtrar','Filtrarla para Bonfiglio','Difícil','tu pase es 70',C3.pase)+J.boton('banda','Abrirla a la banda','Fácil','tu pase es 70',C3.encara)+J.boton('afuera','Pegarle de afuera','Muy difícil','tu remate es 58',C3.tiro)}</div>
<div class="jg-fr" style="--c1:${a};--c2:${b}" role="status"><div class="jg-fo"><i class="jg-f1"></i><i class="jg-f2"></i></div><div class="jg-tx"></div></div><div class="jg-ga"></div><button class="btn pr-otra">Probar otra</button></div>`;
};
