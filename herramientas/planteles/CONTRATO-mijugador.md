# Mi jugador: cómo se conectan el modo y las jugadas

Dos partes que se programan a la vez:
- **El modo** (`mijug.js`, `mijug.css`, `parche_mjug.py`, pruebas `t_mjug*.py`): estado, pantallas, cuándo aparece una jugada, qué se gana.
- **Las jugadas** (`jugadas.js` y `jugadas.json`, en la raíz del repo del juego, los arma `arma_jugadas.py`): dibujar la jugada, las tres opciones, la animación y el final. Se cargan recién al usar el modo (y van en `ARCHIVOS` de `sw.js`).

## Lo que ofrece `jugadas.js` (window.Jugadas)
```js
await Jugadas.lista()            // baja jugadas.json; se puede llamar antes, al entrar al partido
const J = Jugadas.arma({
  puesto:'DC',                   // uno de los diez: ARQ LD DFC LI MCD MC MCO ED EI DC
  evita:['d01','v03'],           // ids que ya salieron hace poco (el modo guarda los últimos 25 en S.mj.vis)
  tipo:null,                     // opcional: 'ataque' | 'defensa' (si no, lo elige según el puesto)
  yo:{nom:'Silvera',num:19,cara:0,zurdo:false,q:{vel:71,gam:66,rem:62,fis:58,pas:58,def:35, ref:0,sal:0,jue:0}},
  mio:{col:[a,b,c],pat:'rayas'},  // los mismos datos con los que camiseta() dibuja al club
  riv:{col:[a,b,c],pat:'lisa'},
  comp:[{nom:'Ramírez',num:9,pos:'DC',nv:64},...],   // compañeros en cancha (sin vos)
  rivs:[{nom:'Boggio',num:2,pos:'DFC',nv:66},...],   // rivales en cancha
  dif:-3,                        // nivel de tu equipo menos el del rival (con localía)
  piernas:0.8                    // 0 a 1: cuánto te queda
})
J.id, J.op // [{t:'Pegarle al arco', q:'rem', qn:'remate', v:62, p:0.31, dif:'Difícil', ic:'<svg…>', c:'#FF8A80'}, …] siempre 3
Jugadas.monta(elemento, J, {     // dibuja la cancha, los trazos y los tres botones ADENTRO del elemento (que ocupa toda la pantalla, 844x390 y tablet)
  cab:'<html de arriba>',        // el marcador que arma el modo (pvMarca o parecido)
  quieto:false,                  // ajuste "menos movimiento": va directo al final
  elige:(i)=>{},                 // aviso: el usuario eligió (para guardar)
  suerte:(i)=>true|false,        // el modo decide si sale (usa J.op[i].p). Si no se pasa, lo sortea solo
  fin:(r)=>{}                    // terminó la animación y el usuario tocó Seguir
})
Jugadas.saca()                   // desmonta y libera
```
`r = {id, op:i, sale:true|false, gol:0|1|-1, autor:'yo'|{nom,num}|null, asist:'yo'|{nom}|null, tit:'¡Gol de Silvera!', tx:'Encaraste y definiste', ic:'gol'|'bien'|'mal'|'afuera', nota:+1.2, tec:+4, hin:+6, pier:-3, tarjeta:null|'am'|'ro'}`
- `gol`: 1 gol de tu equipo, -1 gol en contra. El modo lo suma al partido (`p.gm`/`p.gr`, `p.go`) y muestra lo suyo; la franja del resultado de la jugada la dibuja `jugadas.js`.
- Nunca se dice cuántas jugadas van a tocar en el partido (pedido del usuario).

Hasta que esté la versión completa hay un `jugadas.js` de prueba con la misma forma: sirve para programar el modo.
