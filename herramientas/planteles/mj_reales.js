/* Jugadas de partidos reales, jugadas por nuestros futbolistas: ver mj_reales_vivo.js */
__mj.reales=()=>{
  const J=mjJ,P=J.mira([-50,-54,37],[-18,1,0],1010,748,196);
  return`<div class="ptd jg jgviva jv-elige"><svg class="pr-fo" viewBox="0 0 844 390" aria-hidden="true">${J.cancha(P)}</svg>
<svg class="pr-ge" viewBox="0 0 844 390" role="img" aria-label="La jugada en la cancha"><g id="pr-r">${J.red(P)}</g><g id="pr-d"></g>${J.palos(P)}<g id="pr-g"></g></svg>
<header class="pt-cab"></header>${mjMarca(M.bos,M.nac,'0 - 0',"34'")}
<div class="re-ti" role="status"></div><div class="re-op"><button class="btn re-rep">Repetir</button><button class="btn re-otra">Otra jugada</button></div></div>`;
};
