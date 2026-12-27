# Trofeos: funciones para otras pantallas (mitrofeo.js)

Nada de esto gasta números al azar ni cambia la partida.

- **`trDib(idTorneo, {alto=40, k='', apagado=false})`** → html del trofeo del torneo **de la partida abierta** (`''` nunca: siempre hay algo que dibujar).
  Sale `<i class="tr-d k" style="…">`, una caja de `alto` px de alto y el ancho que pida el trofeo (nunca más de 1,2 veces el alto), sin recortar. `apagado:true` = silueta para "por ganar". No recibe toques ni lo lee el lector de pantalla: poné el nombre al lado.
- **`trFoto(idTorneo)`** → copia chica para guardar en un historial que no depende del paquete ni de la partida. Es JSON puro:
  - `{m:1..12, t:'oro'|'plata'|'bronce'}` si es un modelo nuestro (unos 20 bytes), o
  - `{i:'data:image/webp;base64,…'}` si es una imagen propia (miniatura de hasta 6 KB, ya reducida: sirve hasta unos 96 px de alto).
  Es instantánea (no hay que esperar). Si la miniatura todavía no está lista (pasa solo en el primer segundo después de abrir la partida) devuelve el modelo que le toca; con `await trFotoLista(idTorneo)` se espera a la miniatura.
- **`trDibDe(foto, {alto, k, apagado})`** → lo mismo que `trDib`, desde una copia guardada. Revisa la copia antes de usarla: con algo roto o ajeno dibuja la copa de siempre.
- **`trFotoLimpia(x)`** → la copia revisada, o `null`. Usarla al leer un historial que pudo venir de afuera o estar tocado a mano.

Ejemplo: al ganar, `h.tr = trFoto(id)`; al mostrar, `trDibDe(h.tr, {alto:64})`.

Campo del paquete y de `S.comps[]`: `trofeo` = número 1 a 12, o imagen (`data:image/…;base64,`; en la partida queda `'db'` y la imagen en la caja de imágenes con la clave `r~ID`).
