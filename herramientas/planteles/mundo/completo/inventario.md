# Lo real que queda dentro del juego y tiene que salir de la versión de Google Play

Líneas de `index.html` de la v65 publicada (commit 6e8f822 de `master-futbol`). "Base" quiere decir que no lo pone ningún parche: ya está en el `index.html` del commit 7b5bf26, sobre el que corre `armar_todo.sh`; para sacarlo hace falta un parche nuevo al final (o tocar esa base).

Cómo se buscó: los 1.607 nombres distintos de club de los paquetes, más nombres completos, competiciones, estadios, apodos y jugadores (nombre y apellido), contra `index.html` y los archivos servidos (`escanea.py`). Cómo se probó sacarlo: una copia del juego sin nada de la tabla 1 y sin los archivos de la tabla 2 (`recortado.html`, la arma `t_sacar.py`), abriendo partidas empezadas.

**Total: 1.578 de los 1.607 nombres de club de los paquetes están hoy escritos dentro de `index.html`**, todos en `KIT_T`. En la copia recortada quedan 37 coincidencias, todas palabras sueltas (ciudades, apellidos, "Como", "Internacional"): se listan en la tabla 4.

## 1. Tablas dentro de index.html

| Qué es | Línea | Quién lo pone | Qué lo usa | Si se saca |
|---|---|---|---|---|
| `LIGAS0`: 232 clubes con nivel y colores, 14 ligas con nombre real (Liga Profesional, Série A, LigaPro, Liga FUTVE...) | 1409-1424 | Base | `PACK_BASE` | Ver `PACK_BASE` |
| `CLASICOS0`: 42 clásicos con nombre | 1425-1442 | Base | `PACK_BASE` | Los mismos 42 ya están en el paquete. Solo los pierde una partida de antes de los paquetes |
| `PACK_BASE`: el paquete chico; suma Copa Americana, Copa Uruguay y Reducido | 1443-1458 | Base | `packPorDefecto` 1505, `packInventado` 1479, `normalizar` 1688, `crNombre` 7089, `crPack` 7176 | **Vacío (null) el juego no arranca**: error y pantalla sin botones. Hay que cambiarlo por un esqueleto sin nombres (mismas ligas, ids y niveles). Probado: anda. Lo natural es que ese lugar lo ocupe el mundo inventado |
| `KIT_T`: camiseta de 1.607 clubes | 5734-5861 | `mikit.js` (`parche_kit.py`), datos de `kits.txt` | `kitT` 5864 | No se rompe. Las camisetas quedan lisas con los colores del club. Reemplazo: que la camiseta venga en el paquete (`extra.camisetas`) |
| `COLR`: colores de 128 clubes | 6742 | `parche_colores.py` | `colores` 6743 | No se rompe. **Los paquetes no traen el color de esos 128**: cambian a un color inventado. Reemplazo: `extra.colores_conocidos` o ponerles c1 y c2 en el paquete |
| `FRANJAS`: 27 nombres de clubes a rayas | 5900 | `jugadores.js`, corregido por `parche_kit.py` | `kitT` 5865; las selecciones agregan los suyos en 4584 y 4619 | No se rompe si queda la lista vacía (no borrar la constante) |
| `PREVIAS`: puntos reales de 2025 y 2026 de Uruguay, Argentina, Paraguay y Colombia (por id, sin nombres) | 2119 | `parche_crece.py`, datos de `previas.json` | `promedios` 2122, solo si el paquete se llama Sudamérica o Mundo | No se rompe, pero cambian los descensos por promedio de esas cuatro ligas en las primeras temporadas. Reemplazo: `extra.promedios_previos` |
| `PU_URU`: puestos de jugadores de Uruguay (en clave, sin nombres) | 2629 | `parche_pos.py` | `puCorrige` 2627 | Nada en partidas nuevas: el paquete ya los trae (0 cambios en 44.871 jugadores). Las guardadas de antes de la v57 no recibirían la corrección |
| `PU_COR`: un jugador con nombre y apellido (José Alberti) | 2627 | `parche_pos.py` | `puCorrige` | Nada en partidas nuevas |
| `NOM_TIT`: 25 nombres de copas (Libertadores, Champions League, "Intercontinental de la FIFA"...) | 7694 | Base | `vitrinaClub` 7695 | No se rompe. Las copas que están en la partida toman el nombre del paquete; las que no, dicen "Primera división". Reemplazo: `extra.nombres_titulos` |

## 2. Archivos sueltos junto al juego

| Archivo | Quién lo usa | Qué tiene | Si se saca |
|---|---|---|---|
| `datos26.txt`, `datos26b.txt`, `datos26c.txt` | `DATOS` 2880 y `datosPone` 2881 (`micrece.js`); lista de `sw.js` | Partidos y goles de jugadores reales, en clave, sin nombres | Solo sirven a partidas empezadas con paquetes viejos. Si no están, el juego sigue y vuelve a intentar cada vez que se abre |
| `puestos.txt` | `puPone` 2618 (`mipos.js`); `sw.js` | Puestos, en clave | Igual. En una partida nueva del Mundo cambia 17 puestos de 44.871 |
| **`sw.js`** | El navegador | La lista `ARCHIVOS` nombra esos cuatro | **Hay que sacarlos también de la lista**: `addAll` falla entero si falta un archivo y el juego no queda guardado sin internet. Leído en el código, no probado |
| `packs/sudamerica.json`, `packs/sudamerica-escudos.json` | Nadie (solo un comentario en 1404) | 232 clubes; el segundo, 232 links a escudos | Nada |
| `escudos.html` | Nadie | 227 nombres de club y links a escudos de Wikipedia y FotMob | Nada |
| `bajar-escudos.html`, `bajar-planteles.html`, `armar-paquete.html` | Nadie desde el juego | Leen `para-armar.json` y `para-planteles.json` del repo de paquetes | Nada |
| `docs/`, `herramientas/` | Nadie desde el juego | Nombres, escudos y fuentes de todo (`kits/camisetas.json`, `ids.json`...) | Nada. GitHub Pages los sirve hoy: la app tiene que llevar una lista cerrada de archivos, no la carpeta entera |
| `jugadas.js`, `jugadas.json`, `per/`, `sonidos/`, imágenes, `manifest.webmanifest` | El juego | Sin nombres de clubes ni jugadores. Miré las 47 imágenes de `per/`, el estadio, el logo y el ícono: ropa lisa, sin escudos | Se quedan |

## 3. Enlaces y textos

| Qué es | Línea | Quién lo pone | Si se saca |
|---|---|---|---|
| `PAQUETES`: link al repo público con escudos y jugadores | 7281 | Base | Sin el link quedan "Crear mis torneos" y los clubes al azar. No hay error a la vista en las partidas |
| `PAQUETE`, `PQ`: ofrece "Sudamérica" aunque no haya lista | 7282, 7294 | Base | Hay que cambiar `vBienvenida`: si no, sigue ofreciendo una descarga que falla |
| Lectura de `paquetes.json` y de los paquetes | 7333, 7342 | Base | Junto con `PAQUETES` |
| `ESC_PACK` y `escArregla`: escudos corregidos | 7271-7279 | `miperfil.js` | Nada: si no responde, sigue |
| "Sudamérica, con sus clubes de verdad", "con sus escudos, sus ligas..." | 7305 | Base | Texto nuevo |
| `MURO`: 30 escudos de colores, sin nombre; varios usan combinaciones conocidas | 7284 | Base | Decisión del usuario; se puede cambiar por colores al azar |
| "Los nombres y escudos de los clubes son de sus dueños" | 7246 | `parche_mjug.py` y otros | Revisar el texto |
| Copa América, Eurocopa, Copa África, Copa Asia, Copa Oro (`CI_CC`) y "Mundial" | 4356, 4397 | `mimundial.js` | Son nombres de torneos con dueño. Cambiarlos por genéricos no rompe la cuenta, pero una copa ya empezada guarda su nombre |
| "Lo revisa la UEFA / CBF" | 5278 | `mieconomia.js` | Texto genérico |
| "Estilo Champions", "Un Mundial", "Como un Mundial" | 7149, 7777 | Base | Texto genérico |
| CONMEBOL, UEFA, FIFA y otras en expresiones que recortan nombres | 3455, 4006, 4274, 4303, 5482 | `mipart.js`, `mijug.js`, `miretos.js` | No se ven. Pueden quedar |
| `CU_COL`: color de cada copa por clave interna (champions, libertadores...) | 6753 | `parche_tabla.py` | No se ve. Puede quedar |

Las selecciones (`SEL_COL` 4343, `SEL_KIT` 5862, `SL_NV` 4537) son países con sus colores, sin escudos de federación ni jugadores propios: los futbolistas salen de la partida.

## 4. Coincidencias que no son una marca

- Ciudades, barrios y apellidos de `LUGARES` (1464), `CAN_L` (2813), `NOM_ES` y `NOM_PAIS` (2426-2467): Palermo, Santos, Milan, Everton, Valencia. "Peñarol Viejo" (1465) es el barrio, pero conviene sacarlo.
- **Los clubes al azar pueden salir con un nombre real.** De 3.612 combinaciones, 13 coinciden con un club del Mundo. Hoy `packInventado` filtra 7, porque los conoce por `PACK_BASE`; las otras 6 pasan: Unión Minas, Atlético San Luis, Encarnación FC, San Antonio FC, Real Cartagena y Atlético Barinas. Sin `PACK_BASE` se pierde también el filtro de las 7: Atlético Rafaela, Deportivo Pasto, Deportivo Pereira, Deportivo Moquegua, Ayacucho FC, Real Oruro y Academia Puerto Cabello. Se arregla cambiando los lugares o moldes que las producen, sin guardar una lista de nombres reales.

## 5. Las partidas ya empezadas

La partida guarda adentro sus clubes, ligas, copas, clásicos, planteles y niveles; los escudos quedan aparte, en el mismo aparato. Por eso siguen con sus nombres aunque el juego ya no los tenga.

Se abrieron en la copia recortada y se jugaron hasta dos temporadas más, sin errores y dibujando todas las pestañas principales:

| Partida | Sigue igual | Cambia |
|---|---|---|
| Simulador, Sudamérica (352 clubes) y Mundo (1.634) | Clubes, jugadores y clásicos | Camisetas: 345 de 352 y 1.607 de 1.634. Colores: 128. Descensos por promedio en Uruguay, Argentina, Paraguay y Colombia |
| Mi club, Sudamérica | Lo mismo | Lo mismo |
| Mi jugador, Mundo | Lo mismo | Lo mismo; descensos distintos en Uruguay, Paraguay y Colombia |
| Mi club, Mundo, actualizando la misma instalación | Club, fecha y los 1.559 escudos | Camisetas |
| Partida con el paquete incluido, sin las entregas de datos | Todo | Camisetas, 128 colores; no recibe `datos26*` ni `puestos.txt` |
| Partida de antes de los paquetes (simulada borrándole esos campos) | Abre y sigue | Pierde los 42 clásicos, además de camisetas y colores |

Para que no cambie nada a la vista: antes de sacar las tablas, publicar una versión que copie a cada partida la camiseta y los colores de sus clubes y los promedios previos. Suma unas 90 mil letras a una partida del Mundo de 4,6 millones.

"Guardar una copia" **no lleva los escudos** (0 imágenes en el archivo): quien pase su partida por archivo de la web a la app va a ver escudos de colores. Es así hoy.
