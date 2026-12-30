# Master Fútbol: estado del proyecto y lo que sigue

Hoja de traspaso para retomar el trabajo en un chat nuevo. Actualizada el 22/12/2026.

## Empezar acá (27/12/2026, versión publicada v72)

1. Clonar en `/home/claude` los repos `zKeleo/master-futbol` y `zKeleo/master-futbol-paquetes` y correr `bash master-futbol/herramientas/preparar.sh`.
2. **`index.html` no se edita a mano**: lo arma `scripts/armar_todo.sh`, aplicando los `parche_*.py` en orden sobre el commit `7b5bf26`. Los cambios van en `scripts/mi*.js`, `mi*.css` y `parche_*.py`. Los parches de después buscan textos exactos de los de antes: si se cambia una línea, puede haber que ajustar su `rep` más adelante.
3. Probar: `bash probar.sh t_X.py` (las `t_*.py`). Para un cambio de partido: `t_pv.py 844x390`, `t_cam.py`, `t_todo.py`, `t_marco2.py`.
4. Publicar: anotar acá y `bash pub.sh 68 "mensaje"` (compara que en línea quede igual). Los `lienzo*.py` se copian a mano a `herramientas/planteles/`.
5. El usuario prueba en iPhone, pero el juego sale solo en Android. Respuestas cortas y sin tecnicismos.

### Qué sigue

- **Mi jugador**: programado en la v41 (ver "Mi jugador en el juego", al final). El usuario ya lo juega en su iPhone. La selección está desde la v50; eliminatorias, copa del continente, Mundial y prensa desde la v52. Falta: la tienda y los anuncios (escondidos hasta la app de Android), y pasar Sin anuncios y Editor a "Para todo el juego".
- **Regla del usuario (23/12)**: toda pantalla que no exista se genera primero con Nano Banana (en su Gemini, con su compu prendida) y después se adapta con la skill `ui-con-autor`. No dibujar pantallas nuevas de cero.
- **Sonidos** (v47): hinchada, pito, "uuh", pelota, festejo del título y botones, todos grabaciones reales y libres. Al usuario le gustan; el toque de los botones lo eligió él (v49). **Música: descartada el 23/12** (nada hecho con inteligencia artificial, y las canciones de verdad traen líos de permisos). No volver a proponerla.
- **Meta (24/12, dicho por el usuario)**: con las imágenes que faltan y lo pendiente pronto, el juego pasa a llamarse **versión 1.0** y se sigue con la app de Android.
- **Imágenes pedidas el 24/12** (diez, las genera él en Gemini): 1 la jugada redibujada, 2 futbolistas en acción de frente, 3 de espaldas, 4 el golero, 5 y 6 prensa con futbolista negro y rubio, 7 y 8 oficina con los mismos dos, 9 cuatro técnicos más, 10 el cartel de Google Play. Para adjuntar: `herramientas/personajes/r1.jpg` (prensa), `o.jpg` (oficina), `t.jpg` (técnicos), `f1.jpg` (futbolistas), `docs/pedidos-imagenes/jugada-hoy.jpg` y `docs/marca/carga.jpg`. **Llegaron las diez** y están todas puestas (ver "v60"). De los técnicos mandó dos versiones: se usó la segunda (`t2.jpg`, barbas más marcadas); la otra quedó en `t2b.jpg`.
- **Publicada la v60 el 24/12**: partido de Mi club, jugadas con el estilo de los personajes, prensa, oficina y técnicos. Ver "v60", al final. Falta que el usuario diga cuántos cuadros por segundo le da en el iPhone y en la tablet.
- **App de Android**: trabada en horizontal, compras y anuncios, cuenta de Google Play y prueba cerrada con 12 personas durante 14 días.
- **Planteles**: repetir la recolección después del mercado de enero.
- Tercer lugar de partidas guardadas, segundas divisiones que faltan, y clásicos y colores de los clubes nuevos.

## Dónde está todo

- Juego: https://zkeleo.github.io/master-futbol/ (repo `zKeleo/master-futbol`, rama `main`, GitHub Pages).
- Revisión de escudos: https://zkeleo.github.io/master-futbol/escudos.html
- Armar paquete con imágenes: https://zkeleo.github.io/master-futbol/bajar-escudos.html
- Lienzo de diseño (Claude Design): "Master Fútbol — diseño", https://claude.ai/artifact/SYR2E8NwPtd9YAt4n59c25 (slug `ced753b1-634b-42fc-9be5-2b6581bd480a`). Hojas: Vertical, Horizontal, A elegida, Inicio nuevo, Estadio, Tu país y portal, Escudos.
- El usuario no programa: explicar todo en términos simples, en español rioplatense (voseo).

## Cómo está hecho

- Un solo `index.html` con JS adentro. Las pantallas se arman con `innerHTML`; los toques pasan por un único listener con `data-act` / `data-ch`.
- Estado en `S`, guardado en localStorage con la clave `fechaafecha.v1` (no cambiarla nunca). `normalizar()` migra partidas viejas: todo campo nuevo de `S` se agrega ahí.
- PWA: `manifest.webmanifest` (horizontal) y `sw.js` (caché `master-futbol-vN`: subir el número en cada cambio publicado).
- Estilo "A Transmisión": fondo #0E1A36, panel #172548, panel2 #22345F, lima #C6F04D solo para la acción principal y lo recién pasado, campeón #F2C230. Fuente Saira Condensed (en `fuentes/`) para números y títulos; el resto, la del sistema. Portal de la fecha en celeste #3A6690 (tono elegido); tono de repuesto #2D5884.
- Inicio: estadio en perspectiva 3D real (`escenaEstadio()`, todo en metros, una sola cámara).
- Paquetes: formato `master-futbol-pack` v1 (`validarPack`, `aplicarPack`, `exportarPack`, `PACK_BASE` entre las marcas "PAQUETE INCLUIDO … FIN"). Archivos en `packs/`: `sudamerica.json` (sin escudos) y `sudamerica-escudos.json` (con links a los 232 escudos).
- Escudos: `dot(id)` muestra la imagen si el equipo tiene `escudo`; si es una imagen embebida (data URL) se guarda en IndexedDB (`master-futbol-escudos`), no en la partida; si no carga, vuelve al escudito de colores.
- Simulación: evolución "Como en la realidad" (`evolucionarReal`), localía por club (`factorLocal`), goleadores y goles por partido calculados con su propio generador (no cambian resultados), rachas, récords, clásicos (`clasicoNombre`, 42 cargados) e historial entre clubes (`historial`), portal (`portalFecha`, `portalTemporada`), tu país (`S.miPais`, `vElegirPais`, `chipsPais`).
- Commits: `git -c user.name="zKeleo" -c user.email="zKeleo@users.noreply.github.com" commit`; push con `git -c push.negotiate=true push origin main`.
- Pruebas: Playwright contra `python3 -m http.server` levantado en el mismo comando. Tamaños 844×390 (celular acostado) y 1180×820 (tablet).

## Cómo trabaja el usuario

- Los cambios de diseño se dibujan primero en el lienzo y se pasan al juego cuando él da el ok. Usar la skill `ui-con-autor`.
- Tareas separables, a agentes en segundo plano. Arreglos chicos: sin pruebas de más, alcanza con verificar que la simulación no cambie.
- Animaciones chicas y consistentes; nada visualmente pesado.

## Limitaciones conocidas

- El servidor de trabajo de Claude no puede bajar imágenes de Wikimedia (bloqueo por robots / 429). Desde un navegador normal sí: por eso existe `bajar-escudos.html`.
- El lienzo no carga imágenes de otros sitios; para ver escudos usar páginas en GitHub Pages.
- Google Play pone los escudos de equipos como ejemplo de contenido que infringe: la versión de la tienda va con escudos de colores y el paquete con escudos reales vive aparte (como los datapacks de comunidad de World Soccer Champs).

## Paquetes y etapas (21/12/2026, segunda parte)

- Paquetes en un repo aparte: `zKeleo/master-futbol-paquetes` (público). `sudamerica.json` es el que baja el juego; `paquetes.json` es la lista que lee la pantalla (peso, clubes, países); `para-armar.json` tiene links a los escudos que faltan y lo usa `bajar-escudos.html`.
- Sudamérica completo: 352 clubes (primera y segunda de los diez países), copas nacionales, supercopas, Libertadores, Sudamericana, Recopa, ciudad, estadio, fundación, apodo, títulos reales y listas de campeones. 337 con escudo; faltan 15 (casi todos de la Copa Simón Bolívar) que no aparecieron en Wikipedia ni en FotMob.
- Publicado: pantalla para elegir paquete (`vBienvenida`, `bvBajar`, `S.sinElegir`, `ui.cambiaPack`), clubes inventados (`packInventado`), ligas por etapas (`c.etapas`, `c.campeon`, `c.descenso`; explicado en el comentario del motor), editor con modelos y ficha del club. Los formatos reales están en `docs/formatos-2026.md`.
- Crear torneos propios (aprobado y publicado): sin paquete se entra a crear los torneos propios (`ui.cr`, `vCrear`, `crPack`), con dibujo de cada formato (`dibujoTorneo`). El motor suma: eliminación directa sola, mejores terceros, tercer puesto, series al mejor de 3/5/7, gol de visitante, fase liga con pocos partidos, rondas sueltas (repechajes), hasta cuatro ruedas, tabla partida con arrastre entero, a la mitad o en cero, puntos por ganar y desempates.

## Europa, varias partidas y copas por etapas (aprobado y publicado el 21/12/2026, v15)

- Varias partidas guardadas y lista de paquetes (`PT`, `PQ`, `vPartidas`).
- Copas por etapas: una copa con `c.etapas` usa el motor de las ligas (`cup.L`). Con eso la Champions es fase de liga de 36, repechaje y llaves.
- Cupos nuevos en `fuentes`: `{copa,sino}`, `{lista,cuantos,sino}`; `c.sin`, `c.inicio`; origen de etapa `entrada`; `equipo.filial` (no sube ni juega copas). Goleadores con nombres de cada país (`NOM_PAIS`).
- Paquete Europa armado y simulado 12 temporadas sin fallas: 14 países, 368 clubes, 55 competiciones; segunda división solo en ENG, ESP, ITA, GER y FRA (en los otros nueve nadie desciende). Escudos: los 368 están (con contorno blanco los muy oscuros). Publicado en `europa.json`.

## Mundo y paquetes nuevos (aprobado y publicado el 22/12/2026, v16)

- Paquetes nuevos armados y simulados 12 temporadas: Norteamérica (187 clubes, 10 países), Asia y Oceanía (289, 12), África (196, 10) y Europa ampliada (610, 22 países, catorce con segunda). Mundo junta los cinco (1.634 clubes, 64 países con liga, 227 competiciones).
- `mundo.json` no trae clubes: `une:[…]` nombra los paquetes que junta (`pqTraer`, `pqUnir`) y suma la Intercontinental y el Mundial de Clubes (`cada:{n:4,desde:2029}`). Los cupos del Mundial 2029 son los de 2025: la FIFA no publicó los nuevos.
- Medido en un navegador 6 veces más lento: 17 ms por fecha, 0,1 s para guardar; 2 MB más 0,1 MB por temporada. Las partidas de más de 4,3 millones de letras van a IndexedDB (`guardarGrande`).
- Motor: grupos fijos (`fijos`, `regiones`), cruces por conferencia (`cruces:'zona'`), `parejas`, `soloExtra`, cupos `{copa,ultimas}` y `{paises,cuantos,tope}`.
- Sin segunda división (nadie desciende): los ocho países nuevos de Europa, Centroamérica, África y Asia salvo Arabia, Japón y Corea. En México, MLS y Canadá no hay descensos en la vida real.
- Armadores en `herramientas/` (`p_eu.py`, `p_na.py`, `p_as.py`, `p_af.py`, `p_mundo.py`, `listas.py`); los ids de cada club quedan fijos en `ids.json`.
- Escudos: los 854 están (repartidos con `herramientas/repartir.py`). Hay unos 55 clubes sin escudo encontrado (Congo, Costa de Marfil, Honduras, Panamá).
- En `paquetes.json` los paquetes nuevos van en `nuevos` (la v15 solo lee `paquetes`).

## Plata: ideas anotadas (pedido del usuario, sin decidir)

Tener en mente que parte de esto deje plata, sin anuncios en medio de una fecha y sin que el juego gratis se sienta trabado.

- Varias partidas guardadas: una gratis y más lugares con un pago único (hoy hay una sola; se puede guardar en archivo desde Armado).
- Crear torneos: libre siempre, porque es la gracia del juego. Lo pago podría ser guardar muchos diseños propios y compartirlos como paquete.
- Personalizar: escudos dibujados, colores del juego.
- Sacar los anuncios con un pago único.
- Los paquetes con escudos y nombres reales no se venden: no son nuestros y es lo que más riesgo trae en Google Play.

## Lista vieja de lo que seguía (21/12; manda "Qué sigue", arriba)

1. Segundas divisiones de los países que no la tienen.
3. Los clásicos de los clubes nuevos y sus colores (varios sin color cargado).
4. Jugadores reales: esperar al mercado de pases de enero. Antes hay que darle al juego planteles de verdad (edad, retiro, pases).
5. La partida crece unos 35 KB por temporada con el paquete completo; el navegador permite unos 5 MB (alrededor de 140 temporadas). Achicar el historial antes de eso y avisar si no se pudo guardar (hoy `guardarYa` falla en silencio).
6. Copas: siguen con grupos y llaves; falta la fase previa de la Libertadores y que los terceros pasen a la Sudamericana.
7. Después: app Android con Capacitor (APK con GitHub Actions), cuenta de Play Console (US$25), política de privacidad, prueba cerrada con 12 testers durante 14 días. Más adelante: Mi club, monetización (nunca anuncios en medio de una fecha, nada de sobres al azar pagos) y Mi jugador.

## Planteles reales (22-12-2026)
- `bajar-planteles.html` junta de Wikipedia el plantel de cada club de `para-planteles.json` (repo de paquetes) y la ficha de cada jugador. Se corre en el navegador del usuario (unos 20 minutos) y deja `planteles.json`. Guarda el progreso y retoma. Probada con 11 países: 312 de 365 clubes con plantel, ninguno repetido. Los que faltan son casi todos de Congo, Costa de Marfil y Bolivia.
- Valores: no se copian de Transfermarkt. Los calcula el juego con nivel y edad.
- Cerca de la mitad de los jugadores no tiene fecha de nacimiento: hay que estimarles la edad. Si un club no tiene plantel, se inventa.
- Pantallas dibujadas, esperan el ok: lienzo, página "Planteles y Mi club" (`herramientas/maq.py`, `maq_p.py`, `lienzo6.py`).

## v17 (22-12-2026)
- El usuario aprobó las pantallas de planteles y Mi club ("perfectas así como están"). Falta que mande `planteles.json` para empezar por los planteles en el simulador.
- Barras deslizables: `filasDe`/`acomodarFilas` guardan la posición en cada `render`. Nunca vuelven al principio al tocar una opción.
- Copas: las del país y las internacionales a la vista; el resto en `cajon()` (continente, país, copas), con el botón «Otras copas».
- Portal: unas 230 frases de hinchas en 18 situaciones, con algunas propias de cada región (`segunPais`), titulares con variantes (`vari`) y noticias nuevas. `turnoDe` reparte por liga y fecha para que no se repitan.
- Palmarés (v18, aprobado): botón para elegir competición con el mismo cajón que Copas (`selectorComps`, `ui.cajaPal`).
- Edades: el registro abierto Reep (github.com/withqwerty/reep, CC0) trae nacimiento, puesto y altura de unos 210.000 jugadores nacidos desde 1984. En una prueba con 45 uruguayos y argentinos sin ficha, resolvió 22 sin dudas. Se cruza por nombre y país después de tener los planteles.
- Planteles juntados (22-12-2026, autorizado): tarea de GitHub en la rama `planteles-datos` del repo de paquetes. Corre al cambiar `planteles/pedir.txt` (TODOS, países, o TITULOS para los nombres puestos a mano en `titulos.json`) y deja `planteles/planteles.json`: 1.494 de 1.634 clubes, unos 43.000 jugadores. Volver a correrla cuando cierre el mercado de enero.
- `herramientas/niveles.py` le pone a cada jugador edad (completa con Reep), nivel (según el club, minutos, goles y selección), techo y valor propio. No se copian valores de Transfermarkt.
- Lo que sigue: pasar los planteles al simulador (pantallas ya aprobadas): ficha con plantel, ficha del jugador, goleadores reales, edad, retiro, juveniles y pases entre temporadas.

## Con jugadores (publicado en v19, 22-12-2026)
- El juego con planteles se arma con `herramientas/planteles/parche_jug.py` (toma `main:index.html` y le agrega `jugadores.js` y `valor.js`). No editar `index.html` de esta rama a mano.
- **El nivel del club sale de sus jugadores** (`fuerzaJ`: 1 arquero, 4, 3 y 3 mejores). `evolucionar` ya no cambia el nivel: deja un objetivo (`t.ob`), y con su caja (`t.cj`) el club sale a comprar. El nivel es lo que consiguió. Cambiar el nivel a mano mueve a todo el plantel (`moverPlantel`).
- Medido en 40 temporadas de Sudamérica y 25 de Europa (`compara.py`): sin deriva (58 a 58,3 y 64,1 a 64,6), ligas menos desparejas que con el modelo viejo, los grandes ganan la mayoría.
- Tomado de Trazado: algunos duran más años (`dura`), la buena temporada de un joven lo hace crecer más y le sube el techo, y cada club gasta de su propia caja. Para Mi club quedan por tomar: ánimo del jugador, cláusula y años de contrato, y retiros anunciados.
- Valores propios (`niveles.py`, `valor.js`): partidos por año en el club, goles, selección, popularidad en Wikipedia, edad y mercado del país. `valida.py` los compara con cifras de prensa. No se copian valores de otros sitios.
- **Con jugadores o solo clubes**: se elige en la pantalla del país (lienzo, página "Con o sin jugadores"). Espera el ok del usuario. Solo clubes borra `S.jug` y usa el modelo viejo.
- Para publicar: datos nuevos de `planteles-datos`, `niveles.py`, `empaca.py`, actualizar `bytes` en `paquetes.json`, unir la rama y pasar a v19.
- El usuario aprobó la pantalla "Con o sin jugadores" (22-12). Se publica con los planteles cuando estén los datos nuevos.
- **Cantera en el simulador**: `juvenil` pone los que hacen falta; las joyas (`TALENTO` por país) salen de cualquier club. Medido con `cantera.py` en 30 temporadas: a los 25 años no queda ningún jugador real, el total sigue en unos 44.500 y los de nivel 90 o más oscilan entre 14 y 57 (al empezar, 48).
- **Mi club, dibujado y esperando ok** (lienzo, página "Técnico, club propio y cantera"): crear director técnico, fundar un club, ofertas de otros clubes al terminar la temporada y manejar la cantera. En el simulador, una pestaña "Retiros y cantera" en el libro de pases. De Trazado se toman las funciones, nunca sus pantallas (pedido del usuario).

## Mi club (publicado en v19, 22-12-2026)
- Se arma con `parche_jug.py` y después `parche_mc.py` (mete `miclub.js` y `micantera.js`). Anda de punta a punta: técnico, elegir o fundar club, contrato con cláusula, semana, equipo, tabla, ofertas de otros clubes al terminar el año y cantera (juveniles, ojeadores, los que salieron).
- Los partidos del club salen de los once elegidos (`mcFuerza`), con cansancio, lesiones e idea de juego (`IDEAS`: toque, presión, contragolpe, directo, cerrojo, equilibrado).
- Dibujado y falta programar: ajustes finos de estrategia, roles y pelota quieta (página "Estrategia").
- Tienda (página "Tienda y ayudas"): se programa recién con la app de Android. Reglas del usuario: que se pueda ganar sin pagar; el anuncio siempre opcional; la atención médica especial va por cupos al año, no por plata, y el anuncio resta una fecha más con cualquier plan. Precios a revisar.
- Todavía "Guardar" y publicar esperan los datos nuevos de `planteles-datos`.

## Mi club: economía, estadio y control económico (publicado en v19, 22-12-2026)
- **Economía** (`mieconomia.js`): todo movimiento de plata pasa por `mcMover(rubro, monto, texto)`; `S.mcEco[club]` guarda instalaciones, hinchada y las cuentas del año.
- **Estadio**: 4 escalones de 5 niveles (2.000 a 100.000 lugares, `EC_CAP`). Arranca según la capacidad real. Pasar de escalón tarda 20 fechas y cuesta 1,5 veces más. Las otras instalaciones siguen en 5.
- **Deudas**: si el club arranca el año debiendo, la directiva vende (`ecDeuda`, hasta 4 jugadores) y lo cuenta en La semana. Sin esto, un club sin ventas terminaba debiendo cientos de millones.
- **Control económico** (`micontrol.js`, aprobado por el usuario): solo primera división de Europa y Brasil. Límite 70 %. Cuenta el 78 % de los sueldos del club (jugadores y técnico) más lo gastado en pases repartido en 3 años. Año 1 multa (3 % de lo que entra), año 2 no ficha hasta volver al límite, año 3 un año sin copas internacionales (lo aplica `clasificados`). Los clubes arrancan entre 30 y 66 %. La plata de un inversor de la tienda no tiene que entrar en `fpCuenta`.
- **Sin probar**: Brasil con el control, celular real, partidas largas comprando a mano.
- **Paquetes y juego**: el juego trae el motor; el paquete trae clubes, escudos, torneos y planteles (`pl`). Las partidas viejas siguen sin jugadores. Sin planteles, `armarPlanteles` los inventa (torneos propios).

## Tienda, segunda vuelta (22-12-2026)
- El usuario mantiene la tienda ya dibujada (sin anuncios, técnico intocable, editor, inversor, todos sanos, ojeador) y los anuncios opcionales. **Descartado por él**: "versión completa" con personalización del club, modo dios y "qué hubiera pasado si" en el Simulador.
- **Aprobado**: 8 retos gratis en Mi club y 2 extra que se abren con cualquier compra (no se venden aparte; van con fondo verde). Inversor y ojeador, una vez por temporada como mucho.
- **Aprobado**: anuncios opcionales para restar una fecha de lesión y para repetir un partido. Repetir: dos veces por partido y cinco por temporada, vale el resultado nuevo, y nunca dentro de un reto. Van con la app de Android.

## v19 (22-12-2026): jugadores reales y Mi club
- Publicado: planteles dentro de los paquetes (42.111 jugadores de 1.507 clubes; a unos 8.000 no se les encontró la fecha de nacimiento y la edad es estimada), niveles desde los jugadores, mercado, cantera, estrategia, economía, estadio y control económico.
- `herramientas/planteles/parche_jug.py` arma siempre desde el commit 7b5bf26 (la v18). **No editar index.html a mano**: se cambia en `herramientas/planteles/` y se arma con `armar_todo.sh`.
- Los datos se juntan en la rama `planteles-datos` del repo de paquetes: `pedir.txt` = TODOS (una hora y media) o COMPLETAR (2 minutos, fichas en inglés de los clubes sacados del artículo en español). `mezcla.py` suma las bajadas, después `niveles.py`, `valida.py`, `empaca.py`.
- En los paquetes hay que cambiar `actualizado` en `paquetes.json` para que los que ya lo bajaron lo vuelvan a bajar.
- Medido: 3 temporadas con el paquete Mundo, menos de 1 segundo cada una en la computadora de pruebas; la partida pesa unos 5 MB.

## v20 (22-12-2026): retos en Mi club
- 8 retos gratis (`miretos.js`, `parche_retos.py`). Las medallas van en `localStorage` `master-futbol.medallas`, aparte de la partida. Los 2 extra con cualquier compra no se muestran hasta que exista la tienda; en el dibujo van con fondo verde (verde #90DA8E, elegido por el usuario).
- Dos reglas se aflojaron porque casi no se podían ganar: Invicto es sin perder **en casa** y en Dueño del clásico empatar vale. En Ocho fechas la liga no usa promedios ese año.
- Ganados por el ayudante solo: cantera con un grande 11/12, ocho fechas 13/30, club fundido 7/20, clásico con empates 8/40, invicto 2/16, el más chico 1/10, de abajo a la copa 1/12.
- Sin probar: celular real, y los retos con África, Asia y Norteamérica.

## v21 (22-12-2026): lesiones, ayudas y tienda
- `miayudas.js` y `parche_ayudas.py` (se corre último). **Para todos**: tratamiento de las lesiones (tranquilo, atención especial con cupos según el cuerpo médico, infiltrado con riesgo).
- **Escondido hasta la app de Android**: tienda, anuncios opcionales, repetir partido (2 por partido, 5 por temporada, los otros resultados de la fecha no cambian), una fecha menos de obra o de lesión, una oferta más, un juvenil por año, y los 2 retos extra. Se ven con `?tienda=prueba` en la dirección (queda activado en ese navegador; `?tienda=no` lo saca). No cobra nada.
- **Puente con la app**: `window.MFApp={comprar(id), anuncio(), precios}`; las dos funciones devuelven una promesa con true o false. Ids: sin, jefe, edi, inv, san, ojo. Falta restaurar compras al reinstalar.
- "Sin anuncios" da las ayudas directo y 4 lugares para partidas. En un reto no hay ayudas ni compras.
- **Falta**: la app de Android (Google Play Billing y los anuncios), y el celular real.
- Google Play, cuentas personales nuevas: prueba cerrada con 12 personas durante 14 días seguidos antes de publicar. El registro cuesta US$ 25, una vez. La cuenta la tiene que crear el usuario.

## v22 (22-12-2026): editor
- El editor (aprobado) está en `miayudas.js`: nivel, techo y edad de cualquier jugador, y la plata de cualquier club. `S.edi` guarda cómo estaba cada uno. Cambiar la edad cambia la clave del jugador (`nombre|año`), por eso `edPone` la reemplaza en todo `S.mc`. Se abre desde la tienda y desde la ficha del club, pestaña Plantel. No anda en los retos. Escondido como el resto de la tienda.
- Francia, revisado: el Lens campeón 11 de 25 fue una racha de una sola prueba. En las repeticiones PSG ganó 13 y 18 de 25.

## v23 (22-12-2026): tablas y resultados en el celular
- `parche_celu.py` (se corre último). En pantallas de menos de 900 de ancho la tabla entra justa desde el puesto hasta los puntos, sin correrse, y los nombres largos de la fecha van en dos renglones. Las llaves de las copas se siguen corriendo para el costado. `t_liga.py` revisa 10 tamaños y todas las ligas.

## v24 (22-12-2026): valores corregidos, ícono y pantalla de carga
- **Valores**: `ajusta.py` busca los pesos de `niveles.py` y la escala de `valor.js` comparando con cifras de prensa de unos 100 jugadores, y los deja en `pesos.json`. `valida100.py` mide. Con jugadores que la búsqueda no vio, el error típico pasó de x1,6-1,7 a x1,4-1,5. `retoques.json` (28 jugadores, a mano) corrige lo que la fórmula no ve, como la lesión de Musiala. Si se cambia `pesos.json`, hay que pasar la escala a `valor.js`.
- Las cifras de prensa se usan solo para medir: no están en el juego ni en el repo.
- **Marca**: imágenes del usuario, hechas con IA, en `docs/marca/`. Ícono: la pelota. Pantalla de carga: `carga.webp` con la barra del juego encima (`parche_carga.py`); se ve una vez al abrir y se va cuando la partida está lista. El escudo queda para la portada de Google Play.
- Simulación, cinco corridas de 25 temporadas en Europa: Francia es la más pareja (PSG 7 a 14, Lens hasta 10).

## v25 (22-12-2026): jugadores inventados e inicio sin atajos
- **Jugadores inventados** (`plantelInventado`, para clubes sin planteles en el paquete y torneos propios): los titulares promediaban 24 años y los reales 27 a 29, por eso los clubes grandes salían caros. Ahora las edades siguen a las reales (en Sudamérica, más veteranos cuanto mejor es el club). Flamengo pasa de US$ 670 a 411 millones (354 con los reales) y el promedio por nivel queda a menos de un 15% de lo real, salvo en alguna franja con pocos clubes. `t_inv_*.py` y `ver_inv.py` lo miden.
- En 12 temporadas el valor de los clubes más grandes de Sudamérica casi se duplica, con jugadores reales y con inventados. No se tocó.
- **Inicio**: salieron los atajos Tablas, Copas, Palmarés y Armar torneos (`parche_atajos.py`). En el Simulador ya eran pestañas; en Mi club, Palmarés y Armar torneos se abren desde la pestaña Copas.
- **Propuesta, falta el ok del usuario**: inicio centrado, con el nombre de su logo entre las dos luces y tres botones (Continuar mi partida, Mis partidas, Tienda). El modo se elige al crear una partida nueva (`vModo`). Está en `parche_inicio.py`: se arma con `INICIO=1 bash armar_todo.sh` y necesita `nombre.webp` (en `docs/marca/`) copiada a la raíz y sumada a `ARCHIVOS` de `sw.js`. Las pruebas ya usan ese recorrido (`nueva()` en `v17.py`), así que sin `INICIO=1` no corren.
- **Propuesta, segunda vuelta (falta el ok)**, hoja "Inicio con el logo" del lienzo. Los botones del inicio ya están hechos en `parche_inicio.py` (`.ib`): inclinación, dos tonos y borde fino como las letras del logo, un color por botón. Solo dibujado (`maq_ini.py`), falta programar: pantalla de carga con nuestro estadio (`estadio.webp`) y el escudo recortado (`escudo.webp`), porque la imagen anterior mezcla una cancha de costado y otra de frente; botones de configuración y perfil; pantallas Mi perfil y Configuración. El perfil sale de `S.mc.his` (temporadas, balance, copas) y de las medallas de retos, pero hay que ir sumándolo aparte para que no se pierda al borrar una partida. Entrar con Google Play y recuperar compras, recién en la app.
- Mi jugador: el usuario pidió esperar con el dibujo.

## v26 (22-12-2026): nombres pisados en Equipo
- Los jugadores cansados usaban la clase `.can`, que es la pantalla Cantera, y el nombre y el nivel se pisaban en la canchita. Ahora es `.cans` (`parche_celu.py`).
- **Propuesta grande, falta el ok del usuario**: el estilo del logo en todo el juego (`parche_estilo.py`). Sale de pantallas que hizo Nano Banana (Gemini, en el Chrome del usuario) a partir de capturas del juego. Lienzo: hojas "Estilo nuevo en el juego" e "Inicio con el logo". Para armarlo: `INICIO=1 ESTILO=1 bash armar_todo.sh`, con `nombre.webp` y `estadio.webp` (en `docs/marca/`) copiadas a la raíz y sumadas a `ARCHIVOS` de `sw.js`. Las pruebas pasaron con ese armado; las de Mi club y retos ya no corren sin él.
- Regla del pedido: tomar ideas de Nano Banana pero sin rayos, brillos ni cosas inventadas.
- **Mi perfil es la cuenta del juego, no la del técnico**: suma lo jugado en todos los modos y guarda logros. Solo dibujado, igual que Configuración y la carga nueva (`maq_ini.py`).

## v27 (22-12-2026): el estilo del logo en todo el juego, perfil y configuración
- **Aprobado y publicado**: inicio centrado con tres botones, elección del modo al crear partida, carga nueva, estilo en todas las pantallas. Se arma con `bash armar_todo.sh` (ya sin variables). En la raíz van `nombre.webp`, `estadio.webp` y `escudo.webp`; están en `ARCHIVOS` de `sw.js`.
- **Mi perfil y Configuración**: `miperfil.js` + `parche_perfil.py`. El perfil (`master-futbol.perfil`) es la cuenta del juego, no la del técnico. Suma en `pfCierre` al terminar cada temporada y no se pierde al borrar partidas. La primera vez suma lo que ya estaba jugado. 12 logros en `LOGROS`. Ajustes en `master-futbol.ajustes` (`ritmo`, `quieto`).
- **Escudos**: los paquetes tenían un contorno blanco agregado por nosotros a los escudos oscuros. Se sacó en 113 y quedó uno fino en unos 50 que sin él no se ven sobre el azul (`sin_contorno2.py`). Las partidas viejas se corrigen solas una vez con `escudos-<paquete>.json` del repo de paquetes (`escArregla`, marca `S.escV`), y solo si el escudo guardado es el que tenía el contorno.
- **Canchita**: camisetas sin borde grueso, nombre sin placa y lugares puestos a mano para cada formación (`LUG`). Si se agrega una formación, va en `FORMAS` y en `LUG`.
- **Falta**: Mi jugador (dibujar primero, cuando el usuario diga), la app de Android (cuenta de Google Play, compras, anuncios), probar en un celular real. Las llaves de las copas se siguen corriendo para el costado.

## v28 (22-12-2026): nombres largos en la canchita
- El nivel pasó al lado de la camiseta y el nombre va solo abajo, más chico cuanto más largo (`jugNom`, `jugNv`). `mide_can.py` revisa 99 clubes, cinco formaciones y cinco tamaños: nada se sale ni se toca. Correrlo siempre que se cambie la canchita.

## v29: el partido en vivo, los colores por puesto y la tabla
- **Partido en vivo en Mi club** (`mipart.js`, `mipart.css`, `parche_part.py`). "Jugar la fecha" abre la previa; después el partido, los cambios y el final. Si ese día hay dos partidos, van uno atrás del otro. "Solo el resultado" e "Ir al final" lo juegan de una.
- **Un solo motor** (`pvMin`, un minuto por vez) para mirarlo, saltearlo y para las fechas simuladas. Reemplaza a `mcGoles`, `mcJugar` y `mcPartido`. Los goles esperados son los de antes repartidos por minuto. El cansancio se compara con el de los once que empezaron: sin tocar nada da igual que antes (`t_pv_bal.py` lo compara con el motor de v28).
- Partido guardado: `S.mc.pv` (el que se juega) y `S.mc.pvH` (los ya jugados de esa fecha). `ui.pvf` es la pantalla del final y `ui.pvc` la de cambios. No usar `ui.pf`: es del perfil.
- El rival tiene idea de juego propia (`pvEstilo`) y un cruce chico de ideas (`PV_CR`, 5 %): presión le gana a toque, toque a cerrojo, cerrojo a contra y contra a presión.
- **Tarjetas**: unas 2 amarillas por equipo y una roja cada 8 partidos. `S.mc.am` cuenta amarillas (a la quinta, un partido afuera) y `S.mc.sus` los partidos que faltan. Las tarjetas son solo de los partidos de tu club. Con uno menos: 30 % menos de goles a favor y 30 % más en contra.
- `S.mc.gl` guarda quién hizo cada gol y en qué minuto. Las llaves de copa de la fecha que viene se sortean antes (`pvLlaves`), para saber contra quién jugás.
- Velocidades: x1 un minuto por tiempo, x2 un minuto el partido (la de siempre), x4 medio minuto. Se guarda en los ajustes (`AJ.vel`).
- **Colores por puesto** (`parche_puestos.py`): ya activos.
- **Tabla** (`parche_tabla.py`): una copa a la que va el 70 % o más de la liga no pinta nada; el descenso se ve siempre; cada copa con un color distinto; el renglón marcado llega hasta la diagonal.
- Pruebas: `t_pv.py ANCHOxALTO` (con toques), `t_pv2.py` (cuatro temporadas mezclando en vivo y simulado), `t_pvrep.py` (repetir con anuncio), `t_tab.py PAIS PAQUETE`.
- v30: el color del puesto pasó a una pieza de atrás (`td.pos::before`). Recortar la celda dejaba una línea oscura entre el puesto y el renglón marcado. `t_tab.py` lo mide píxel por píxel en seis pantallas.

## v31: primero la liga y después la copa, y colores de cada torneo
- **La fecha por partes**: `jugarFecha(true)` juega la liga y deja en `se.cop` las copas que faltan; el próximo toque juega la copa. Sin `true` juega la fecha entera (reto, simular, "Hasta el final"). En Mi club se separan solo las copas donde jugás vos, una por toque. En el Simulador, las de tu país y las internacionales con equipos de tu país, todas en un toque ("Jugar las copas"). `fePen()` dice si falta copa, `pvFe()` en qué fecha se juega lo próximo y `cuPend(id,f)` si esa fecha de copa todavía no se jugó. El descanso, la economía y el mercado de la semana corren al terminar la última parte.
- Ya no existe `S.mc.pvH` (dos partidos seguidos el mismo toque).
- **Tarjetas por torneo**: las claves de `S.mc.am` y `S.mc.sus` son `torneo~jugador`. Un suspendido en la liga puede jugar la copa.
- **Colores** (`CU_COL`): Champions azul, Europa naranja, Conference verde, Libertadores dorado (más oscuro que el amarillo de campeón), Sudamericana azul. En los otros continentes, primera azul, segunda naranja, tercera verde. Las demás copas usan `CU_OT`.
- Pruebas nuevas: `t_lc.py` (liga y copa con toques) y `t_sim.py PAIS PAQUETE` (el Simulador).

## v32: el juego se ve siempre acostado
- Se sacó el cartel de "girá el celular". En un celular táctil, `index.html` se vuelve un marco (`parche_marco.py`) y el juego va adentro, en un iframe de la misma página que se llama `juego`. Si el celular está parado, el iframe se gira 90°; al girar el celular no se recarga nada. En computadora, tablet y en la app (`window.MFApp`) no hay marco.
- El resto de la página queda como texto sin usar (`<plaintext>`), así el juego carga una sola vez.
- Adentro del marco el juego se desplaza en `#rueda` y no en la página: con el iframe girado, Chrome no mueve la página entera. Tampoco mueve un bloque con `overflow:hidden auto`; por eso se escribe `overflow:var(--ox,hidden) auto`. **Usar siempre eso** en bloques nuevos que se desplacen.
- Los bordes del celular (`env(safe-area-inset-*)`) llegan al iframe como `--sat --sar --sab --sal`.
- Pruebas: `t_marco.py`, `t_marco2.py` (toques y dedo con el celular parado). `pub.sh NUMERO "mensaje"` publica y comprueba.

## v33: trabado en horizontal y titulares que vuelven
- **Trabado**: en el navegador del celular, el primer toque pone pantalla completa y traba la pantalla en horizontal (`trabar()` en `parche_marco.py`). Instalado, lo hace el manifest (`display: fullscreen`, `orientation: landscape`). El iPhone no permite trabarlo desde el navegador: ahí queda el juego girado por el marco. En la app de Android va a ir fijo en horizontal. Prueba: `t_traba.py`.
- **Titulares que vuelven** (`mcFalta`, `mcVuelven`): `S.mc.fal` anota quién faltó, en qué lugar y quién lo reemplaza. Vuelve cuando puede jugar y tiene 70 o más de energía, siempre que nadie haya cambiado ese lugar. Prueba: `t_vuel.py`.

## v34: arreglos del primer partido del usuario (prueba en iPhone)
- **Una sola velocidad** en el partido (medio minuto, `PV_MS`); se sacó el selector.
- **El local va a la izquierda** en el marcador, la previa, los números y los cambios (`p.loc`, `pvRes`, `pvBar`). Lo tuyo siempre en celeste.
- **La cámara del iPhone**: el marco (`mide()` en `parche_marco.py`) le da al juego solo el ancho libre; atrás va el estadio fuera de foco. Adentro, `--sal` y `--sar` valen 0.
- **Portal de la fecha en el celular**: en Safari la hoja medía más que la pantalla y no se movía (`align-self:start` con `top` y `bottom`). Con la hoja abierta, lo de atrás queda quieto y los resultados de a uno esperan.
- El motor de Safari se puede usar para probar: `python3 -m playwright install webkit`. Pruebas: `t_iph.py` (el marco con la cámara) y `t_iph2.py` (partido y portal).
- El usuario prueba en iPhone, pero el juego sale solo en Android.

## v35: el puesto exacto de cada jugador
- Diez puestos (`PUS` en `mipos.js`): ARQ, LD, DFC, LI, MCD, MC, MCO, ED, EI, DC. Van en `j[12]`, una o dos cifras (principal y segundo). La línea (`j[2]`: P, D, M, A) sigue para los pases, los niveles y los goles.
- **Datos** (`puestos.py`): ficha de Wikipedia y registro Reep (CC0). Unos 21.600 jugadores tienen el puesto real; al resto se le da el que le falta a su plantel. En el paquete va en el lugar 10 de cada jugador. `puestos.txt` (en el repo del juego) lo completa en las partidas viejas (`puPone`, marca `S.puV`).
- Cada lugar de la cancha pide un puesto (`puLugar`) y `PU_X` dice cuánto baja el que juega en otro: de 2 (medio centro por medio centro defensivo) a 14 (delantero de defensa). Si baja más de 3, en la cancha aparece qué puesto pide ese lugar.
- `puArma` arma los mejores once (el tuyo y el del rival) y los mejora de a cambios. El nivel promedio de los equipos bajó 0,3 con respecto a antes. Prueba: `t_pos.py`.
- El Mercado busca por línea o por puesto exacto.

## v36: entretiempo, minutos agregados, pausa del gol y sonidos
- El entretiempo siempre frena (`p.ent`). Los minutos agregados salen de lo que pasó en ese tiempo (`pvAgrega`: goles, cambios, tarjetas, lesiones): de 1 a 5 en el primero y de 3 a 9 en el segundo. El minuto se guarda como 45.02 = 45+2 (`mTx`). Un partido termina cuando `p.st==='fin'`, ya no en el minuto 90. Los goles esperados se achicaron un 9 % por minuto para que el total dé igual (`t_pv_bal.py`).
- Con un gol tuyo el partido se frena 2,8 segundos, y con uno en contra, 2.
- **Sonidos** (`sonidos/`, hechos por `sonidos.py`, sin grabaciones de nadie): gol, gol en contra, "uuh", tribuna de fondo y pito. `son(nombre)` y `sonFondo(si)`; se apagan en Configuración (`AJ.mudo`). Falta que el usuario los escuche. Pidió también música: hay que proponerle opciones.

## v37: el festejo del gol y las piezas de arriba (aprobados por el usuario)
- `pvFesteja(p,mio)`: franja con los colores del club, el que lo hizo, el minuto y el resultado. La tuya dura 2,6 segundos; la del rival es más chica y dura 1,9.
- La fecha con local o visitante (`.pz`) y los botones de arriba (`pvBt`, `.pzb`) tienen la forma inclinada del resto.
- **Sonidos apagados** (`SON_SI=false` en `mipart.js`): los que hice no convencieron. El usuario va a ver qué usar. El interruptor de Configuración está comentado en `parche_part.py` y los archivos no se guardan sin internet (`sw.js`).
- **Llaves**: le gustaron, pero las siente distintas al resto del estilo. Pidió probar con Nano Banana y reacomodarlas.

## v38: las llaves enteras en la pantalla
- `millav.js`, `millav.css`, `parche_llav.py`. La final en el medio y media copa a cada lado; entra desde octavos sin correr nada. Las rondas anteriores van en lista. Tocando un cruce salen sus partidos. Sirve para las copas y para las llaves de adentro de una liga (`vCuadro`).
- El estilo salió de una idea de Nano Banana que pidió el usuario: cada equipo en su placa inclinada, la del que pasó en azul claro, la de tu club en blanco y las líneas claras siguiendo al que avanza. Se le sacaron las estrellas y los textos repetidos.
- `llSiglas`: tres letras por club, sin repetir en la misma copa.
- Pruebas: `t_llav.py`, `mide_llav.py PAIS PAQUETE` (nada cortado en cinco tamaños) y `t_llnom.py` (los nombres más largos).

## v39: el grito de gol del usuario
- `sonidos/gol.mp3` sale de un audio que mandó el usuario: arranca en el segundo 3,1 (donde explota la tribuna), dura 3 segundos y se apaga junto con la pausa del gol. Suena solo con los goles tuyos. `SON_HAY` en `mipart.js` lista los sonidos que hay; los demás esperan archivos. El interruptor de Configuración volvió.
- El audio decía en sus datos que salía del Instagram de la Conmebol. El usuario aclaró (22/12) que esos datos son falsos y que no tiene copyright. Se queda. Antes de Google Play conviene que guarde el original por si hay un reclamo.
- Prueba: `t_son.py` (y `t_son.py webkit` para Safari).

## v40: los cambios son un borrador y el segundo toque se nota
- La pantalla de cambios trabaja sobre `ui.pvc.on` (`pvBorra`, `pvPone`, `pvConfirma`). Nada vale hasta "Volver al partido"; "Deshacer" vuelve todo atrás, y el que salía aparece en el banco marcado con "Sale" para poder volver a ponerlo. Prueba: `t_cam.py` (mezcla de toques al azar).
- `puNota`: al tocar a uno que juega fuera de su puesto, dice cuál es el suyo y cuánto menos rinde (en Equipo y en los cambios).
- Los botones que piden "Tocá de nuevo" pasan a amarillo anaranjado (`.otra`, se pone solo en `render`) y esperan 5 segundos. Prueba: `t_otra.py`.

## Mi jugador, primera vuelta (dibujado y aprobado el 22/12/2026)
- Lienzo, hoja "Mi jugador": crear, la semana, la jugada, el gol, después del partido, la ficha, las ofertas, la selección y la carrera. Los números son de ejemplo.
- **Cómo se arma**: `bash srv.sh; python3 t_mj.py [ANCHOxALTO] pantallas` saca las capturas (en `ref/`) y `python3 lienzo20.py` arma las hojas. Para el lienzo, antes bajar `project/canvas.json` a `lienzo/project/`. Las piezas comunes están en `mj_base.js` (`mjFig` dibuja al futbolista: ocho caras y la camiseta de cualquier club). `mj_jugada.js` tiene una cámara con medidas reales de cancha: para mover a alguien se cambian sus metros.
- Las ideas de Nano Banana están en `docs/ideas-mi-jugador/`. Gemini tiene un límite de imágenes por día y solo se puede usar con la compu del usuario prendida.
- **Propuesto por Claude, sin decidir**: una sola cosa por semana; el partido se mira como en Mi club y se frena unas pocas veces para elegir entre tres opciones; tres medidores (piernas, técnico, hinchada) que deciden la titularidad y las ofertas; seis cualidades.
- **Faltan dibujar**: el primer club al empezar, la pestaña Equipo, la prensa, la lesión y el retiro.
- **Al programar**: la semana, la ficha y crear se enciman en 740x360 (en 844x390 entran); la jugada necesita otro encuadre en tablet; la carrera está pensada para tres clubes en nueve años.

## Mi jugador, segunda vuelta (22/12/2026, falta el ok)
- El usuario aprobó la primera vuelta y que las jugadas se decidan en el partido. **Pedido por él**: que las jugadas cambien según el puesto, y que al defensa le toque cerrar y defender. Lo de entre partidos queda así por ahora; más adelante se suma.
- Dibujado (`lienzo21.py`): jugadas de defensa, arquero y volante; tienda, vestuario y repetir con anuncio. Al atacar, el arco rival va a la derecha; al defender, el propio a la izquierda. Las cualidades cambian con el puesto (quite, marca, reflejos, salida): la ficha tiene que mostrar las del puesto.
- **Futbolistas de la cancha** (`mj_fig3d.js`, `window.mj3d`): el usuario marcó tres veces que estaban mal: primero la anatomía, después la posición de piernas y brazos, y al final la **perspectiva** (el golero miraba siempre a la cámara, los brazos no correspondían a hacia dónde corría cada uno). Por eso ya no son dibujos planos: cada uno es un esqueleto en 3D parado en la cancha y lo dibuja la misma cámara (`cam`) que las líneas. En las escenas, `m:[x,y]` es el punto hacia el que corre o mira y `mi:[x,y]` hacia dónde gira la cabeza; el golero siempre mira a la pelota. Las poses (`PO`) salen de fotos reales: zancada larga, codos despegados, golero con rodillas y brazos abiertos. Para una pose nueva: buscar una foto y sumar una línea a `PO`. **Revisar siempre de cerca** con `python3 t_mj.py poses` y `python3 zoom.py`. Al usuario ya le gustan (22/12); marcó que en Pereyra no se entendía qué pierna era cuál: se pintaba como lejana la pierna que quedaba más atrás y no la del otro lado del cuerpo. Ahora decide el costado del cuerpo (`deC` en `fig`): el lado de la cámara va claro y el otro oscuro.
- **La pelota** (`mj3d.pelota`): en 3D, con 12 gajos negros y 20 blancos de verdad y las costuras; gira al rodar. La anterior al usuario le pareció horrible.
- **Las jugadas se animan**: al elegir, los botones se van, queda un momento el trazo elegido, la cámara se acerca y los futbolistas la juegan; al final, la franja con el resultado y lo que ganaste. La prueba que se toca, con las tres opciones del volante, está en `mj_prueba.js`, `mj_prueba.css` y `mj_prueba_vivo.js` (se arma con `t_mj.py prueba` y `pagina_prueba.py`; se revisa con `filma.py`, `cuadritos.py`, `patina.py`, `bocha.py` y `toca.py`). En la prueba el final de cada opción es fijo; en el juego depende de los números y del azar, y cada jugada necesita un final bueno y uno malo por opción.
- **Los movimientos son grabaciones de personas reales** (idea del usuario: calcarlos de videos; los hechos a mano le parecieron "muy malos", y con estos dijo "muchísimo mejor"). Salen de la base de captura de Carnegie Mellon (mocap.cs.cmu.edu), libre también para uso comercial; en la pantalla de créditos hay que poner: "The data used in this project was obtained from mocap.cs.cmu.edu. The database was created with funding from NSF EIA-0196217." Se bajan de github.com/una-dinosauria/cmu-mocap (4 GB, no se guardan acá). `mocap/saca.py` elige las tomas y las pasa a nuestro cuerpo -> `mj_captura.js` (22 KB): caminar, trotar, correr, picar, paso lateral, quieto, tres patadas con su carrerita, salto y frenada. `mocap/palitos.py` las dibuja para elegir otras. La volada del golero no está grabada: son cinco poses en `VU` (`mj_mueve.js`).
- **El motor** (`mj_mueve.js`): la pose es una lista de direcciones de huesos (`mj3d.aV` pasa las viejas a esa forma). El paso avanza con los metros recorridos y el pie apoyado queda clavado (`clava`); la corrida se acomoda para llegar bien parado a la patada, y durante la patada manda la grabación. **La pelota** (el usuario pidió revisarla): rueda acumulando el giro, los pases frenan de a poco, por el aire cae con la gravedad y pica, y se encuentra con el pie en el cuadro del golpe.
- **Sin "Tu jugada 1 de 4"** (pedido del usuario): las jugadas aparecen de golpe y nunca se dice cuántas van a tocar en el partido; la cantidad tiene que variar.
- **Jugadas variadas** (pedido del usuario: que no sean siempre las mismas): 60 jugadas de partidos reales de la liga australiana en `herramientas/planteles/jugadas/reales.json` (16 de delantero, 15 de volante, 15 de defensa, 14 de golero), con el recorrido de cada jugador y de la pelota. Las saca `saca_jugadas.py` de SkillCorner Open Data, licencia MIT: hay que incluir `LICENCIA-SkillCorner.txt` en las licencias del juego y nombrarlos en los créditos. Coordenadas en metros como en `mj_jugada.js`, 10 cuadros por segundo, se congela en `t0`. El final de los remates es lo menos confiable del dato: usar el recorrido hasta `rem` y dibujar el final según `final`. Dándolas vuelta de costado se duplican.
- **Las jugadas limpias**: `herramientas/planteles/jugadas/guiones.json` (60, de 9 o 10 futbolistas cada una): recorridos suaves, nadie pisa a nadie, quién la lleva, cuándo y a dónde le pega, qué hace el golero y cómo termina. Se rehacen con `arma_guiones.py` y se controlan con `verifica.py`; las decisiones a mano están en `tabla.py`. d16 (falta) queda afuera hasta tener una caída. Falta, al programar: las tres opciones y sus finales a partir de la foto en `t0`.
- **El dibujo de las jugadas va en un lienzo (canvas)**, no en SVG (el usuario las veía trancadas en la tablet y pidió que vayan fluidas): `mj_2d.js` pinta futbolistas, sombras con la forma del cuerpo, borde fino, pelota y cancha; `mj_lienzo.js` arma el cuadro y baja la nitidez solo si el aparato no llega; `mj_guion.js` pasa un guion al motor y calcula la cámara. `mj_fig3d.js` en SVG queda para las pantallas fijas del lienzo de diseño. `mj_mueve.js` deja todas las poses calculadas antes de empezar (`hornea`, unos 150 ms por jugada: en el juego, prepararla mientras corre el partido).
- **Reglas de calidad de las animaciones** (pedidos del usuario): ningún brazo puede tapar una cara (lo marcó en Bonfiglio), los pies no patinan ni se hunden, nada pega saltos. Correr siempre `audita.py` (y `audita.py prueba`) antes de mostrar: revisa todos los cuadros de todas las jugadas, también que la pelota no entre al arco si no fue gol. Después mirar de cerca con `filma3.py`. Velocidad: `rapido.py`.
- **Páginas de prueba**: "Prueba de una jugada" (decidir) y "Jugadas de partidos reales" (59 numeradas, para que el usuario diga cuál corregir): `elige_guiones.py`, `t_mj.py reales`, `pagina_prueba.py reales`.
- **Blender**: el usuario preguntó si convenía. Se le explicó que no corre adentro del juego y que la perspectiva ya está resuelta; puede servir para el video de presentación en Google Play.
- **Anuncios** (siempre optativos, nunca en medio de un partido), con lo que decidió el usuario: repetir la última jugada al terminar; recuperación completa de una lesión (antes era una compra); desde los 33, en el fin de temporada, que la bajada por edad sea la mitad, hasta cierta edad (antes era la compra "Un año más"; los 37 son propuesta). También una cosa más en la semana y una oferta más. Los topes por año son propuesta.
- **Compras de Mi jugador**: botines y festejos sueltos a US$ 0,99, representante estrella y entrenador personal (este último es nuevo, sin ok) a US$ 1,99. No hay pack de vestuario.
- **Sin anuncios y Editor son de todo el juego**, no de un modo (decidido por el usuario): la tienda pasa a tener tres partes, "Para todo el juego", "Mi club" y "Mi jugador". Al programar, mover también los de la tienda de Mi club.
- No se propone vender goles ni jugadas aseguradas.

## Mi jugador en el juego (v41, 23/12/2026)

El usuario dio el ok a las animaciones ("las veo mejores, arrancá a programar"). Son dos partes que se hablan por `CONTRATO-mijugador.md`:

**1. El modo** (`mijug.js`, `mijug.css`, `parche_mjug.py`, el último de `armar_todo.sh`): crear futbolista, primeras ofertas, la semana, la ficha, el equipo, la carrera, las lesiones, el fin de temporada, las ofertas y el retiro. Usa el mundo y el partido de Mi club, con el usuario adentro del plantel.

**2. Las jugadas** (`jugadas.js` y `jugadas.json` en la raíz; no se editan a mano: los arma `arma_jugadas.py`). Se bajan recién al jugar en este modo. Piezas:
- `mj_decide.js`: de la foto en que se congela una jugada real saca tres opciones con su dificultad y, para cada una, cómo sigue si sale y si no. A los que hacen algo se les marca a dónde van y cuándo; los demás acompañan, marcan o vuelven. `aparta` (y un último control en `mj_mueve.js`) evita que alguien atraviese a otro.
- Opciones con la pelota: pegarle (de afuera, de primera, cruzado, de cabeza), pase, filtrarla, cambiarla, centro, encarar, irse con la pelota, pararla, aguantarla. Defendiendo: trabar, tapar el pase, tirarse al piso (falta y amarilla si sale mal) o aguantarlo. En el arco: achicar, aguantar en la línea, jugársela a un palo; en los centros, descolgarla, puños o quedarse.
- **Chances**: `p` depende de tu cualidad menos el nivel de los rivales, la jugada, la diferencia de los equipos y las piernas. Parejo, la mejor opción termina en gol cerca de 0,25 (delantero) y 0,11 (volante); una estrella, 0,33 y 0,15. Defendiendo, gol en contra cerca de 0,13, y en el arco 0,17.
- `mj_ui.js` y `mj_ui.css`: la pantalla. Los trazos se pintan en el pasto, por debajo de los futbolistas; los nombres van siempre del mismo tamaño; la cámara de decidir entra todo entre el marcador y los botones. Mientras el usuario piensa se preparan las seis continuaciones, así arranca enseguida al tocar.
- Dos movimientos nuevos, también grabados: la barrida y la caída, con la forma de levantarse (`barre` y `cae` en `mj_mueve.js`).

**Revisar**: `aud_jug.py [suertes] [ids]` mira todas las jugadas, opciones y finales (2.124 con seis suertes: solo quedan los roces de las barridas); `ve_jug.py` saca cuadros (con zoom a un futbolista), `cap_jug.py` la pantalla de decidir y el final, `vivo_jug.py` la corre de verdad con toques. El modo: `t_mjug*.py`.
- `t_igual.py`: misma suerte, mismo resultado contra la versión publicada (Simulador y Mi club dieron igual en la v41).
- **Colores de los clubes** (`parche_colores.py`): 128 clubes sudamericanos no tenían colores y salían inventados; ahora llevan los suyos (puestos de memoria: si el usuario ve uno mal, se corrige ahí). Faltan los de otros continentes.

## v42 (23/12/2026): jugadas encadenadas

El usuario probó la v41 en el iPhone ("está muy bien, va bárbaro") y pidió tres cosas:
- **Encadenar**: si te sale el amague, te tiene que dar otra decisión. Ahora, al pasar a uno, al irte con la pelota o cuando te devuelven la pared, la misma jugada se vuelve a frenar con tres opciones nuevas (hasta tres decisiones). Solo contra el arquero: definir a un palo, picarla, gambetearlo o dársela a uno mejor parado. Defendiendo, si lo frenás sin entrar, volvés a elegir. En `mj_decide.js`, `sigue(F,i,sale,1)` devuelve `cad` (la foto que sigue); en `mj_ui.js`, `J.h` guarda lo elegido, así que si se cierra el juego en el medio vuelve a esa misma decisión, y `Jugadas.queda(J)` dice cómo terminó. `resuelve` (partidos simulados) no encadena.
- **El grito en tus goles**: ya se disparaba, pero el iPhone deja el sonido dormido al salir del juego. Ahora se despierta con cada toque (`mipart.js`). **Falta que el usuario confirme que lo oye.**
- **Que no se repitan**: cuando ya habías visto todas las de tu puesto, elegía siempre la misma. Arreglado, y cada jugada real se puede jugar también desde el otro lado (`gira`): el que la lleva ataca, el que marca defiende y el arquero ataja. Quedan 40 de delantero, 19 de volante, 34 de defensa y 42 de arquero; las de un 10 no se repiten hasta unas 24 después.
- También se corrigió que la jugada se dibujara dos veces por cuadro.
- Chances con las cadenas (parejo / estrella, eligiendo siempre lo mejor): delantero 0,26 / 0,42; volante 0,15 / 0,25. Pruebas: `t_mjug_cad.py`, `t_mjug_son.py`, y `aud_jug.py 1 orig` y `aud_jug.py 1 giro` siguen todas las cadenas.

## v43 (23/12/2026): el año que se cortaba

El usuario jugaba en Danubio y, en la semana de la final del Intermedio, el botón decía "Terminar la temporada": el Clausura no se sortea hasta que esa final termina, así que su club no tenía partidos fijados y el juego lo tomaba como fin de año. Tocarlo simulaba todo lo que faltaba. Ahora `mcQueda()` (`mijug.js`) mira si queda una etapa sin sortear, una llave, una copa o un repechaje; en ese caso el botón dice "Ir al próximo partido". Además el botón se frena solo si a tu club le aparece un partido. Vale también para el texto de la semana en Mi club. `t_mjug_anio.py [paquete] [años]` lo revisa club por club (352 de Sudamérica, dos años; 591 de Europa, uno); `t_mjug_inter.py` repite el caso del usuario.

## v44 (23/12/2026): el festejo que se cortaba

El usuario confirmó que oye el grito, pero si en el minuto del gol había un cambio (entraba él), la pantalla se redibujaba y borraba el festejo. Ahora primero se ve entero y después entra el cambio. Lo mismo si en ese minuto hay una roja o una lesión, también en Mi club, donde además no sonaba. Pruebas: `t_mjug_golcam.py` y `t_pv_golroja.py`.

## v45 (23/12/2026): el cartel de la copa tapado

Captura del usuario (iPhone, 852x393 con 59 px de cámara a cada lado): "Sudamericana, visitante" quedaba debajo del marcador. El cartel (`pvTit` en `mipart.js`) achica la letra si el nombre es largo y usa dos renglones si es muy largo. `t_pv_cartel.py [paquete]` lo mide con todas las copas en seis tamaños. Ojo: la clase `.x` ya la usa el botón de cerrar.

## v46 (23/12/2026): actualizar, el perfil y la música preparada

- **Actualizar** (`parche_version.py`, `sw.js`): el usuario seguía viendo la v44 después de publicada la v45. El navegador podía darle al juego una copia vieja guardada hasta 10 minutos (GitHub Pages). Ahora baja siempre la de verdad, busca versiones al abrir, al volver al juego y cada 10 minutos; recién abierto se cambia solo y, si ya estás jugando, avisa con un botón "Actualizar" (nunca encima de un partido). El número de versión se ve en Configuración y lo pone `pub.sh`. Prueba: `t_version.py`.
- **El editor del escudo se trancaba**: cada toque volvía a dibujar el estadio de fondo (más de 5.000 piezas). `parche_vista.py` lo deja quieto; pasó de 213 a 49 ms por toque con el procesador seis veces más lento (`t_perfil_vel.py`).
- **Música**: el reproductor está armado y probado con un tono (`t_musica.py`), pero escondido: `MUS_HAY` está vacío. Arranca con el primer toque, baja en el partido, calla en el grito de gol y tiene su propio botón en Configuración. Falta la canción, que la elige el usuario.
- El cartel de la copa (v45) está medido también en la previa.
- Opinión del usuario sobre las cadenas: aparecen bien; en el pase al costado o atrás la jugada termina ahí y le parece bien. Probó solo de enganche.

## v47 (23/12/2026): los sonidos

El usuario descartó la música y pidió más sonidos, como Soccer Champs: algunos botones y el murmullo de la gente en el partido ("el juego se siente muy vacío"). El reproductor de música se sacó del juego (queda en el historial, v46).

- **Los archivos** los arma `arma_sonidos.py` con grabaciones CC0: la hinchada de godot-crowd-sound (joepio, partidos de verdad del estadio Millerntor), el pito de SpliceSound (freesound 218318), la pelota de Unmatch y el toque de botón de Kenney (`select_002`). Están nombrados en Créditos.
- **La tribuna** (`sonFondo`, `sonNivel`, `sonOla` en `mipart.js`): da vueltas exactas de 31,1 s sin salto (sobra medio segundo de cada lado, porque el mp3 agrega silencio en las puntas). Bajita en la previa, el entretiempo y el final; normal en juego; más fuerte cuando te toca una jugada. Sube con el gol y el "uh", y baja si te hacen un gol de local.
- **El partido** (`sonPasa`, `sonMinuto`, `sonFinal`): "uh" en tus llegadas, pito al empezar, en el entretiempo, al final, en las rojas y en las faltas de las jugadas, y el grito de la otra hinchada en el gol rival (más lejos si jugás de local). En las jugadas suena cada toque a la pelota (`oye` en `mj_ui.js`).
- **El título** (`sonTitulo`): el festejo suena una vez, en el fin de temporada o al ganar la copa.
- **Los botones** (`SB_DALE`, `SB_VUELVE`, `SB_ABRE`): suenan los que abren una pantalla, los que vuelven y los que ponen algo en marcha. Los de elegir, sumar, restar o filtrar no suenan. Un botón nuevo hay que sumarlo a su lista.
- Todo se apaga con "Sonido" en Configuración. Pruebas: `t_sonidos.py` (un partido entero, anota qué suena) y `t_son_titulo.py`. Claude no puede escuchar: los volúmenes (`SON_V`) se pusieron midiendo.

## v48 (23/12/2026): quién grita el gol

- **Grita el estadio, no tu equipo** (pedido del usuario): de local se grita tu gol; de visitante no lo grita nadie y la tribuna se queda casi muda. Por la misma lógica, el gol de ellos se grita solo en su cancha y el "uh" es para las llegadas del dueño de casa. En cancha neutral valen los dos. Vale también en las jugadas (`sonPasa`, usa `p.loc` y `p.n`).
- **Durante el grito no hay murmullo** (`sonCalla`): se corta enseguida y vuelve de a poco, aunque cambie la pantalla en el medio. Prueba: `t_son_cancha.py`.
- **El toque de los botones** que abren (el de Configuración) no lo convencía. Quedó un toque suave de pelota (`toca`, más agudo para abrir y más grave para volver) hasta que elija: `elige_toque.py` arma una página con ocho para escuchar.

## v49 (23/12/2026): el toque de los botones

De los ocho de `elige_toque.py`, el usuario eligió el 7: `click1` del paquete UI Audio de Kenney (CC0). Es `sonidos/abre.mp3`; para volver suena el mismo más grave.

## v50 (23/12/2026): la selección en Mi jugador

- **Cómo es**: cuatro doble fechas por año (`slFechas`). Si estás entre los 23 mejores de tu país, el botón de arriba dice "Te convocaron", se abre la lista (dibujo aprobado el 22/12) y se juegan dos amistosos con el mismo partido, jugadas y pantalla final que en el club. Si se pasa la fecha sin jugarlos, se resuelven solos.
- **Archivos**: `misel.js`, `misel.css`, `misel_col.js` (camiseta y continente de 172 países, de memoria) y `parche_sel.py`, que va después de `parche_mjug.py`.
- **El truco**: mientras dura, `S.mc` es la selección y `S.mj.sl.c` guarda lo del club (con tu técnico, hinchada y números del año). `slSale` lo devuelve. Las selecciones existen en `S.teams` y `S.jug` solo ese rato (`sel:URU`). Lo acumulado queda en `S.mj.se`.
- **Quién va** (`slMeVen`): tu nivel, cómo venís jugando, si sos titular en tu club y lo que piensa el seleccionador. De cada puesto van dos o tres (`SL_Q`). Si en la partida hay menos de 40 jugadores de un país, se completa con inventados al nivel de `SL_NV` (medido con el paquete Mundo con `t_sel_niv.py`), corregido según lo que le falta al paquete (`SL_DE`).
- **Lo que deja**: cansancio, lesiones y algo de hinchada en tu club. En Mi carrera, la franja de abajo muestra la camiseta de tu país con partidos y goles.
- **Medido** (`t_mjug_sim.py`): una gran carrera uruguaya debuta a los 20 a 22 y termina con 84 a 110 partidos; una del montón, de 0 a 21; una floja, casi nunca.
- **Pruebas**: `t_sel.py [ANCHOxALTO] [PAIS] [paquete] [puesto]` (todo con toques, cerrando el juego en el medio) y `t_sel_car.py`.

## v51 (23/12/2026): volver a tu liga, escudos de las partidas y Mi club en cuatro botones

- **Volver a lo tuyo** (`parche_vuelta.py`, `volverALoMio`): en Mi club y Mi jugador, al terminar tu partido se muestra tu liga, o la copa que jugaste, aunque antes estuvieras mirando otro país. En el Simulador no cambia nada. Prueba: `t_vuelta.py`.
- **Mis partidas** (`parche_partidas.py`): al borrar la partida abierta, la tarjeta de la otra quedaba sin escudos porque se anotaba antes de cargar las imágenes. Los escudos nunca se borraban: cada partida guarda los suyos. Las tarjetas ya rotas se completan solas al abrir (`ptSana`). Una partida nueva nunca pisa el lugar de otra. Prueba: `t_partidas.py`.
- **Mi club**: Mi plantel, Instalaciones, Las cuentas, Control económico (solo donde existe; en el celular dice Control) y Mi carrera (`vMcCarrera`: la ficha del técnico, el contrato y su historial). Pedido del usuario.

## v52 (23/12/2026): cantera, convocados, energía, personajes, eliminatorias, Mundial, prensa y mercado

- **Cantera**: los pibes crecen por minutos en Primera (`canJugo`), el techo de los ajenos es una estimación (`teRango`), una vez por año alguno pega el estirón o se estanca (`canSorpresa`) y el ayudante mete pibes cuando no mirás (`canAyuda`). Medición: `t_can3.py`.
- **La reserva** (`micantera.js`: `canReserva`, `canRival`; `mireserva.css`, `parche_rsv.py`): juega sola una vez por fecha; `S.mc.rsv` guarda el último partido y la racha, `c.nt` las últimas 5 notas. Jugar y la nota influyen en lo que crecen. Prueba: `t_rsv.py ANCHOxALTO`.
- **Personajes de Nano Banana** (`per/*.webp`, `mifig.js`, `mifig_let.js`, `parche_fig.py`): 16 futbolistas y 4 técnicos en capas; la ropa blanca es sombra transparente y abajo va el color del club. Se recortan con `herramientas/personajes/recorta.py` (en `/home/claude/per`; escribe `trazos.json`).
- **Letras en perspectiva** (`figLetras`, `figPlano`, `FIG_ESP`): todo número o texto que vaya sobre un objeto dibujado se proyecta punto por punto sobre su superficie. Nunca pegarlo de frente ni solo girado (pedido del usuario, 23/12). Los trazos los saca `arma_letras.py`.
- **La prueba, el debut y la decisión** (`mipibes.js/.css`, `parche_pib.py`, prueba `t_pib.py`): programadas. `S.mc.prb` la prueba pendiente (se cierra sola en la fecha 6), `S.mc.dec` el pedido de un pibe, `S.mc.ani` su ánimo, `c.pl` prestado desde Primera (vuelve al año). Los ocho de la prueba vienen con el techo corrido para que elegir rinda apenas más que antes.
- **La espalda del debut y la campera de La decisión** copian las medidas de `docs/ideas-mi-club/idea-debut.jpg` e `idea-decision.jpg` (misma pose que los dibujos limpios): `FIG_EY`, `FIG_MAN`, `FIG_LED`, `figOficina`. Si una escena nueva trae una versión con camiseta y escudo, medir siempre sobre esa y no estimar. Los futbolistas no llevan número adelante, solo en la espalda (pedido del usuario).
- **Eliminatorias, copa del continente y Mundial** (`mimundial.js/.css`, `miban.js`, `parche_mun.py`; se juegan con `misel.js`): ciclos de 4 años en `S.mj.ci`. Ventanas: 4 por año (`slFechas`); la copa del continente cae a mitad del año w-2 y el Mundial a mitad del año w. Sudamérica: 18 fechas, 6 al Mundial y el siguiente al repechaje; los anfitriones ya están, pero juegan igual (pedido del usuario). El resto: grupos de 6, el primero va y el segundo al repechaje. Mundial de 48, con dieciseisavos. Desde Copas y Mi carrera se puede mirar. Prueba y cuentas: `t_mun.py ANCHOxALTO [país] [cuentas]`.
- **La prensa** (`miprensa.js`): 15 preguntas que salen de lo que pasó en el partido; mueven al técnico y a la hinchada. La cara 0 usa la escena sentada (`per/prensa.webp`); las otras 15 van de frente detrás de la mesa (`per/mesa.webp`). Cuando lleguen las escenas de los pedidos en espera, sumarlas en `figPrensa`.
- Banderas: `per/banderas.webp` + `miban.js` (`bandera('URU')`), las arma `herramientas/personajes/arma_bandera.py` con flag-icons (MIT).
- **Convocados, banco y energía** (`miconv.js/.css`, `parche_conv.py`; pruebas `t_conv.py`, `mide_energia.py`): banco de 12 en `S.mc.bco`, solo entran ellos; barra de energía en cancha, banco, afuera, previa, en vivo y cambios. 90 minutos gastan unos 30 puntos. Solo Mi club: Mi jugador no cambia. Pantalla aprobada por el usuario el 23/12.
- Los números y escudos de camisetas van solo en la espalda y en el pecho; las tarjetas amarillas, a la izquierda del cartel de puesto.
- Las imágenes que estaban en espera llegaron el 24/12 (v60).

Energía de Mi club, antes y ahora: 90 minutos gastan 12 → 29 (mayores de 31, 33; arquero 16); se recupera por fecha 11 → 6 + 45 % de lo que falta; con 40 de energía se pierden 13 de nivel (antes 6). Puntos por partido: apretando siempre "Jugar" 1,42 → 1,42; siempre los mismos once 1,41 → 1,39 (en copas 1,20); rotando 1,43 → 1,43 (en copas 1,41). La barra aparece también en Mi plantel y Roles (`parche_pib.py`).
- **Mercado, segunda vuelta** (`mimerc2.js/.css`, `parche_merc2.py`; pruebas `t_merc2.py`, `mide_merc2.py`): filtro "Mi división", país y división, "Quieren venir"; ofertas libres hasta toda la plata; los suplentes y los de 31 o más bajan de división con más ganas. "Solo el resultado" muestra la pantalla final antes de la tabla (también en Mi jugador).
- **Partidas guardadas**: `t_guardadas.py [ref]` guarda con la versión publicada y abre con la nueva. Correrla antes de cada publicación que toque `S`.
- **Lo que sigue**: acercar el dibujo 3D de las jugadas al estilo de los personajes; sumar las imágenes en espera; probar en teléfono real la regla de la oferta y los desplegables del mercado. `t_pvrep.py` quedó vieja (busca los botones de formación de antes).

## v53 (23/12/2026): el puesto siempre a la vista
- **Los convocados** (`miconv.js/.css`): cada jugador muestra su puesto en la cancha, el banco y "Se quedan afuera". `puFuera(j,c)` (`parche_pos.py`) ahora dice siempre el puesto **del jugador**, del color de su línea, y en rojo cuando está lejos de lo suyo (antes solo salía en rojo y decía el puesto del lugar). También se ve en los cambios. En pantallas de menos de 790 px de ancho, el banco va sin camiseta porque no entra.
- **Puestos corregidos a mano**: `PU_COR` en `parche_pos.py` (nombre, año, lo que traía el paquete, puesto nuevo y línea). Se aplica al crear, al abrir y en las partidas ya empezadas. Primero: José Alberti (Wanderers), de extremo a lateral derecho, con extremo de segundo puesto; lo avisó el usuario (las páginas consultadas solo dicen "mediocampista").

## v54 (23/12/2026): el techo se gana en la cancha, más datos y promedios de verdad
- **Crecer** (`micrece.js`, `parche_crece.py`): hasta los 28 el techo sube jugando seguido y con nota mayor a 6,2 (`creceNota`, `m.nt` y `m.tc`); una vez por año, estirón, estancamiento o explosión de grande (`canSorpresa`, de 29 a 31); lo mismo en los demás clubes sin mirar partidos (`creceOtro`). `creceAbre` abre el abanico de los techos una vez por partida (`S.cre`). Medido con `mide_crece.py` (6 temporadas sin fichar): Wanderers +3,5 (antes +0,6), Nacional +2,5, Flamengo +0,3; el mundo y los 50 mejores quedan igual.
- **Datos** (`arma_datos26.py`): dos bases abiertas de Transfermarkt en GitHub (`cruza.py`, `cruza2.py`; se bajan a `/home/claude/fd`) y FBref para Wanderers, Peñarol, Nacional y Defensor (`uru_fb.txt`). 21.417 de 41.398 jugadores encontrados; 2.716 que estaban en cero ya tienen carrera y nivel recalculado; 3.417 puestos corregidos. Las partidas empezadas lo reciben con `datos26.txt` (`datosPone`, `S.d26`), una sola vez.
- **Falta**: siguen en cero unos 16.600. Lo que menos cubren las bases: Uruguay (los otros 12 de Primera y la B), Chile, Perú, Ecuador, Venezuela, Bolivia, Colombia y casi toda África. FBref tiene una página por plantel con las carreras (`/squads/<id>/2025/roster/...`), algunas dan error.
- **Promedios** (`PREVIAS`, `arma_previas.py`): Uruguay, Argentina, Paraguay y Colombia arrancan con los puntos reales de 2025 y 2026. Colombia, a una fecha del cierre del descenso.

## v55 (24/12/2026): segunda tanda de datos
- **Tercera base** (`cruza3.py`, `arma_datos27.py`): eatpizzanot/soccer-dataset en Hugging Face (API-Football, CC-BY 4.0), 271 ligas hasta febrero de 2026; se baja a `/home/claude/fd/af`. No trae nacimiento: se empareja por club y nombre. Sumó 3.541 jugadores que estaban en cero, sobre todo Colombia, Perú, Bolivia, Paraguay, Ecuador, Venezuela, Uruguay, Egipto y Sudáfrica. En las ligas donde no trae los goles (Uruguay, Venezuela, Paraguay, Honduras, Costa Rica, Argelia, Túnez, Irán y otras) los goles de los nuevos son **estimados por puesto** (1.241 jugadores).
- **Entregas** (`DATOS` en `micrece.js`): `datos26.txt` y `datos26b.txt`; `S.d26` cuenta cuántas lleva la partida. Para una nueva, agregar el archivo a `DATOS` y a `ARCHIVOS` de `sw.js`; no tocar los anteriores.
- **Falta**: quedan 13.101 en cero (casi la mitad, menores de 22 años). Sobre todo segundas divisiones, Nigeria, El Salvador, Panamá, Jamaica, Nicaragua y Guatemala. De Primera de Uruguay, unos 100 de 435.

## v56 (24/12/2026): Uruguay, la B con planteles de verdad
- **Segunda División** (`arma_datos28.py`, `uru_b26.txt`): doce clubes con su plantel de 2026 (edad, país, altura, partidos y goles), sacado de BeSoccer (`es.besoccer.com/equipo/plantilla/<club>/2026`) y Rentistas de zerozero. Colón, Uruguay Montevideo, Huracán y Oriental no tenían plantel (los inventaba el juego); los otros ocho estaban viejos. Tacuarembó y Paysandú ya estaban bien: se les sumaron los partidos (`cruza4.py`). Los puestos exactos de los nuevos los reparte `puReparte`; varios nombres vienen con inicial.
- **Partidas empezadas**: reciben `datos26c.txt` (71 jugadores), pero no cambian de plantel: los planteles nuevos salen en las partidas nuevas.
- Uruguay queda con 136 en cero de 810. BeSoccer no abrió para Cerro, Albion, Progreso y Central Español. Transfermarkt, FBref (algunos clubes) y Tribuna rechazan el acceso.

## v57 (24/12/2026): los puestos de Primera de Uruguay
- **Problema**: cuando la fuente decía solo "delantero" o "volante", el puesto exacto era un relleno (el que le faltaba al plantel). Lo avisó el usuario con Cosentino (estaba de 9 y juega de extremo izquierdo o de 10). De 310 revisados, 131 tenían mal el principal y 86 quedaban lejos de su lugar.
- **Arreglo** (`arma_datos29.py`): principal de Promiedos/365Scores (`uru_pu.txt`) y alternativos de SoccerWiki (`uru_sw.txt`), en 15 clubes de Primera (falta Central Español). `PU_URU` en `parche_pos.py` lo lleva adentro del juego, así también se corrigen las partidas empezadas. Los dichos por el usuario mandan (`MANO`).
- **En el resto**: 21.297 de 41.527 jugadores tienen el puesto de Transfermarkt; los demás, de Wikipedia o relleno. Lo más flojo: la B uruguaya, Chile, Perú, Ecuador, Bolivia, Venezuela, Paraguay, África y casi toda Asia. Promiedos y 365Scores tienen una página por plantel con el puesto exacto (`/team/<club>/<código>`, `/football/team/<club>-<id>/squad`), y SoccerWiki (`squad.php?clubid=`), que se consulta de a una.

## v58 (24/12/2026): los puestos de todos los clubes y los años de nacimiento
- Pedido: "Ponete de club con club hasta terminar con todo". 33.556 de 41.527 jugadores con puesto confirmado (principal y alternativo). Los 7.971 que faltan siguen repartidos por línea: casi todos sin partidos de liga (Nigeria, Irán, Argelia, Túnez, Centroamérica, juveniles). Lista en `falta30.json` (se rehace con el script).
- `arma_datos30.py` vota entre: Transfermarkt, pases de Transfermarkt, planteles de FotMob (`baja_eq.py`, 2.172 clubes), el lugar de titular desde 2023 (`lugares.py`, `lugar_pu.py`: el orden de los once en API-Football es de derecha a izquierda solo desde 2023), EA FC (`cruza_ea.py`) y Football Manager (`fm_junta.py`). Manda lo dicho por el usuario, después Uruguay a mano (`uru_pu29.txt`, `uru_b_pu.txt`). Sin contar a Transfermarkt acierta el puesto exacto de Transfermarkt en 76% y uno pegado en 91%.
- `arma_anios.py`: el origen inventaba el año de nacimiento cuando no lo tenía (Roque Santa Cruz 2002, Fábio 2006). 2.469 corregidos; al que cambia de edad se le rehace el techo. Solo en partidas nuevas: en las empezadas la edad no se toca.
- Partidas empezadas: `puestos.txt` nuevo (nombre y año, viejo y nuevo; sin 135 homónimos que se contradicen), una sola vez, `S.puV=3`. Prueba: `t_pu30.py`. `datosPone` termina antes de que empiece `puPone`.
- FotMob no tiene planteles de Uruguay, Panamá, Nigeria ni casi nada de África. SoccerWiki, worldfootball y FMInside no permiten robots: no usar.
- Pendiente: `sud_falta.txt`, unos 130 jugadores sudamericanos con partidos y sin puesto.
- **v59**: 20 sueltos de Sudamérica (`sud_pu.txt`) y el resto de la B uruguaya: 33.573 de 41.527. En Uruguay ya no queda ninguno con partidos sin puesto (faltan 24, todos en cero). En `paquetes.json` los paquetes están en dos listas, `paquetes` y `nuevos`: actualizar las dos.

## v60 (24/12/2026): lo que decidís en el partido pesa
- `mipeso.js` y `parche_peso.py`, solo Mi club (Mi jugador da igual: `t_igual_mj.py`). Atacar x1,42 a favor y x1,50 en contra; defender x0,60 los dos (antes 1,20/1,25 y 0,74/0,77). Atacar cansa más.
- **El rival reacciona** desde el 65 (`pvAnimo`): si pierde manda gente arriba y si gana se mete atrás. El relato lo avisa (`pvAvisa`) y también anota tu orden (`pvOrden`).
- **El que entra fresco empuja un rato** (`pvFresco`): arriba suma goles a favor, atrás baja los goles en contra; si es flojo, casi nada. Los cambios del rival también cuentan.
- **Medido** (`mide_peso.py`, rival parejo): perdiendo 1 a 0 al 60, atacar con tres cambios arriba gana cerca del 12 al 13 % (antes 9,6 %; sin tocar nada, 6,5 %). Ganando 1 a 0, defender aguanta cerca del 78 al 80 % y atacar baja a 63 a 65 %. Elegir siempre lo mismo no conviene. Temporadas enteras apretando Jugar: 1,40 puntos por partido contra 1,41 de antes; rotando, 1,41 contra 1,44.
- Vista: `t_peso.py ANCHOxALTO`.

### v60, las jugadas con el estilo de los personajes (24/12/2026, aprobado)
- `mj_2d.js`, función `futbolista`: se cambió solo el dibujo; el esqueleto, los movimientos, la cámara y las decisiones son los mismos. Sigue las imágenes 1 a 4: contorno negro en cada pieza, una sombra del lado derecho, pelo con mechones o rulos, cara, pliegues, manos, medias con vuelta y botines con suela.
- **Las 16 caras** (`CARAS`) son las de `per/f0..f15`: tu futbolista sale con la cara que elegiste (antes las jugadas usaban las 8 viejas) y en una jugada no se repite ninguna.
- El número va solo en la espalda y aparece de a poco al girar, para que nunca quede cortado. La cabeza se dibuja un poco levantada hacia la cámara (`INC`), como en las referencias, y va adelante de los brazos estirados.
- **Velocidad**: medido acá sin placa de video, un cuadro tarda cerca de 1,6 veces lo de antes. Si el aparato no llega, `baja()` primero saca los detalles finos (`mj2d.liviano`) y después la nitidez. Falta probarlo en el iPhone y la tablet del usuario.
- Para mirar: `cerca_jug.py` (cuadros de cerca) y `video_jug.py` (video de varias jugadas).

### v60, prensa, oficina, técnicos y cartel (24/12/2026, falta el ok)
- **Prensa y oficina** con futbolista negro con rulos y rubio: `prensa1/2.webp` y `oficina1/2.webp` son solo la cabeza y las manos, encima de la escena de siempre (`parche` en `recorta.py`, `figParche`). En la prensa las usan las caras 0, 2 y 3 (`FIG_PREN`); las otras 13 siguen de frente. En la oficina, el pibe sale igual que en su debut (`pibCara`).
- **Ocho técnicos** (`FIG_DT`, `t4` a `t7`). El caño del apoyabrazos de la oficina ya no se pinta del color del club.
- **Cartel de Google Play**: `docs/marca/google-play-1024x500.png` (el original, `cartel.jpg`).
- En una jugada espejada (d08m), con la falta ya cobrada la pelota entraba al arco: ahora se frena antes de la línea.
- Vista: `t_escenas.py`. **Ojo**: `probar.sh` apaga el servidor; antes de `aud_jug.py` y las demás que lo usan suelto, `bash srv.sh`.
- **Página para ver las 59 jugadas** (pedida por el usuario el 24/12): artefacto "Jugadas de partidos reales" (slug `061ce58c-0964-471d-ac17-2f1191476fe0`), rehecho con el motor del juego. Va en `herramientas/planteles/galeria/index.html`; para actualizarla, subir con `publish_files` ese archivo más `jugadas.js`, `jugadas.json` y `fuentes/saira-condensed-latin-800-normal.woff2` (como `saira.woff2`). Los números de la lista son los que él usa para marcar errores.
- **Brazos y piernas que saltaban** (lo marcó el usuario el 24/12: "a veces queda por debajo del cuerpo, a veces por delante"): `medir`, `camino` y `acomoda` en `mj_2d.js`. El orden se decide para la jugada entera, no cuadro por cuadro, y el brazo del lado de la cámara va adelante. `audita_brazos.py`: de 26.480 saltos a 1.510 en 540 pruebas (los que quedan son futbolistas que se dan vuelta). Los brazos de atrás se pintan antes que las piernas; la cabeza, siempre arriba de los brazos.
- **Número de la camiseta** (también marcado por él: "a veces desaparecen"): va pintado en tiras sobre la espalda curva. No usar transparencia ni umbrales para mostrarlo.
- **Giros raros** (lo marcó el usuario el 24/12: "en la 20, el 5 la pasa y se gira sobre sí mismo... sobre todo cuando le das a encarar"): `rumbo` en `mj_mueve.js` decide hacia dónde mira cada uno con toda la jugada a la vista. Reglas: los pasitos cortos no mandan, siempre por el lado corto, tope de unos 500 grados por segundo, para ver la pelota el cuerpo gira lo justo (`vista`) y si le pasa pegada no la sigue. Después de una patada vuelve a su recorrido sin tironear. En `mj_decide.js`, el que encara sale por el costado por el que gira menos (`vuel`). `audita_giros.py`: de 304 a 66 en 413 pruebas; encarando, de 0,82 a 0,12 por jugada.

## v61 (24/12/2026, publicada): el técnico pesa más
- Pedido: que la mano del técnico se note. Eligió arrancar por **leer al rival** ("que no sea muy pesada, porque puede ser molesto a la hora de jugar") y **el entretiempo**. Quedan para después: momentos para decidir, marca personal y que el equipo aprenda la idea.
- Todo en `mitecnico.js`, `mitecnico.css` y `parche_tecnico.py` (después de `parche_peso.py`). Solo Mi club; `t_igual_mj.py` da igual.
- **La previa**: una franja con una frase del ayudante (el lado flojo del rival si se nota, si no qué idea juega y qué le molesta) y tres botones: por izquierda, por el medio, por derecha (`p.la`). No elegir nada es jugar como siempre.
- **El entretiempo** (`vPvEnt`, sale con `p.ent&&p.pa`): el vestuario pintado con los colores del club (`figVest`, `per/vestuario.webp`, original `herramientas/personajes/v1.jpg`), la charla (`pvCharla`: cae bien, igual o mal según el resultado y quién era favorito; repetir siempre la misma gasta), y cambiar idea (`p.es`) o formación (`pvArma`) solo para ese partido.
- El cruce de ideas pesa .09 (.07 contra uno muy superior; antes .05) y la formación cuenta contra la del rival (`pvForma`), con todas parejas entre sí.
- Medido con `mide_tecnico.py ideas|lados|formas|charla|partes|todo`: rival parejo, 1,41 puntos sin tocar nada y 1,75 haciendo todo bien; contra uno +12, 0,98 y 1,46. Temporadas enteras sin tocar nada: 1,37 (antes 1,40), o sea que no elegir no castiga.
- Pedido del usuario: el retrato del ayudante no se corta por la línea de abajo (busto entero, asoma por arriba de la franja). Anatomía del vestuario revisada persona por persona: las manos entrelazadas del rubio tenían dedos de más y se rehicieron con `arregla_v1.py` (`v1-original.jpg` -> `v1.jpg`). Con cada imagen nueva hay que ampliar manos y caras **antes** de mostrarla.
- Camisetas a rayas: en el vestuario las franjas siguen el cuerpo y cada manga (`figVFran`, medidas en `FIG_VT`), como en el debut. **Nunca pintar franjas rectas sobre un dibujo**: con cada escena nueva hay que medir costados, medio y mangas, y probarla con Peñarol (`t_vest.py`).

### v61, las camisetas de verdad (24/12/2026, publicada)
- Pedido: buscar la camiseta actual de todos los clubes que se pueda y dibujarlas por estilos (rayas, banda cruzada, franja horizontal...) con los colores de cada uno.
- **Fuente**: el dibujo de la camiseta titular en la ficha de Wikipedia. Lo bajó el usuario con una página que ya se sacó (desde acá el sitio frena); quedó en `herramientas/planteles/kits/camisetas.json`. No quiere tener que bajar cosas él: antes de pedírselo, buscar otra forma.
- **1.607 de 1.634 clubes**: 1.392 por el dibujo (`clasifica.py` lo compara con 10.000 plantillas; 119 corregidos a ojo en `corrige.txt` o cruzados con la tabla), 39 por la tabla `conocidas.txt` y 176 solo con sus colores, lisos. 27 no tienen datos (casi todos de Bolivia, Ghana, Congo y Senegal) y siguen con el color inventado.
- **23 estilos** en `mikit.js` (`KIT_N`), definidos una sola vez sobre la tela (ángulo y altura). Cada pantalla solo dice dónde cae la tela: camiseta chica (`kitCam`), personajes de frente (`kitFrente`), debut de espaldas, vestuario (`figVKit`) y jugadas (`mj_2d.js`). Para un estilo nuevo alcanza con agregarlo en `KIT_P`.
- Para cambiar un club: `corrige.txt`, `python3 arma_kits.py` (en /home/claude/kits) y `armar_todo.sh`. Si el usuario le cambia los colores a un club en el juego (`ck`), mandan los suyos y queda el estilo.
- Las selecciones: Argentina y Paraguay a rayas, Perú con banda, Croacia a cuadros.
- Números oscuros con borde blanco en las camisetas claras.
- El peso del técnico quedó como está (decidiendo todo bien, 4 de cada 10 contra uno muy superior): el usuario dijo "está perfecto". Marca personal: descartada por el usuario.

## v62 (24/12/2026, publicada): el ayudante pregunta sobre el final
- De los tres momentos propuestos, el usuario descartó el penal (ya se elige quién patea) y el jugador que pide el cambio (ya está resuelto con los cambios). Quedó uno: **empatando sobre el final**, salir a ganarlo o cuidar el punto.
- Probó un diseño con el ayudante grande y globo de diálogo (`docs/pedidos-imagenes/7-ayudante-descartada.jpg`) y no le convenció: "mucho protagonismo para el ayudante, era un comentario nomás simple, como en la previa". Va la misma franja de la previa en el lugar de los botones de abajo.
- `miduda.js`, `miduda.css`, `parche_duda.py`. Sale una vez, entre los 78 y los 85, solo mirando el partido, solo si no hay ya una orden de Atacar o Defender: en 1 de cada 4 partidos. La frase cambia según el rival, las piernas y las rojas.
- Medido (`mide_duda.py`), rival parejo desde el 80: seguir igual gana 18,5 y pierde 16,0 %; a ganarlo 24,5 y 20,9; cuidar 12,4 y 9,3.
- **El equipo aprende la idea** (`miaprende.js`, `parche_aprende.py`, pedido del usuario): `S.mc.ap`, de 35 a 100; con 82 rinde lo normal. Se ve como una barrita en Equipo > Cómo jugamos, en la lista de ideas y al cambiarla en el entretiempo. Medido con `mide_ap.py` y temporadas enteras.

## Google Play y los nombres reales (24/12/2026, para decidir con el usuario)
- El usuario quiere hacerlo como World Soccer Champs: el juego sin nada registrado y paquetes hechos por terceros. **Un paquete hecho por él no es de un tercero**, y no hay que presentarlo así (ni a Google ni a un club).
- Google Play: prohíbe infringir y también inducir a infringir marcas; pone los escudos de equipos como ejemplo. Si la app da acceso a contenido de usuarios (aunque esté alojado en otro lado), pide términos aceptados, reportar, bloquear y moderar.
- World Soccer Champs: botón Importar con un link directo, página con las instrucciones y plantillas para crear paquetes, y una lista de los más bajados con un aviso de que son de la comunidad.
- **Hoy el juego trae adentro**: `PACK_BASE` y otros nombres (193 clubes reales), la tabla de camisetas `KIT_T` (1.607 clubes), `datos26*.txt`, `puestos.txt` y la lista de paquetes de `zKeleo/master-futbol-paquetes`, repo público con escudos y jugadores reales. Todo eso tiene que salir de la versión de la tienda.
- Ya existe: importar por archivo o link (`packArchivo`, `packLink`), exportar (`exportarPack`), crear torneos propios y `packInventado()`.


## Tanda de penales (v63, publicada el 24/12)

- Si tu partido se define por penales (Mi club, Mi jugador y la selección), antes de la pantalla del final se ve la tanda, jugándolo o salteándolo. Tocar la cancha adelanta; "Saltear" va al final.
- El resultado lo siguen decidiendo `penales()` y `ciPen()`: `mitanda.js` y `mj_penal.js` solo arman un orden de tiros que dé ese tanteo. No cambia el equilibrio.
- `mj_penal.js` (dentro de `jugadas.js`): cámara detrás del pateador, `orden`, `tiro` (gol, atajada, afuera, palo) y `tanda`. `mitanda.js`: quién patea (el elegido para los penales va primero), puntitos, cartel y final.
- El marcador del final dice "3 - 2 en penales" y el detalle de las llaves también los muestra. En las series al mejor de varios queda guardado en `t.pu`.
- Con "reducir movimiento" o sin la animación bajada, se pasa directo al final con el resultado.
- Pruebas: `t_tanda.py ANCHOxALTO`, `t_tansel.py`.
- **Los movimientos** (pedido del usuario: "la animación es muy mejorable, buscá gente pateando penales y goleros tirándose"): el pateador usa cuatro grabaciones completas de Carnegie Mellon, de la carrera a después del golpe (`pen1` a `pen4` en `mocap/saca.py`; en el guion, `pen` en el tramo de la pelota). La volada (`mj_volada.js`, gesto `tira`) se arma con las fases y los tiempos medidos en goleros: paso, carga, empuje de la pierna de atrás, después la de adelante, despegue en diagonal, contacto, caída con las piernas arriba y resbalada. Fuentes nombradas en el archivo. Por ahora solo la usan los penales; las jugadas de Mi jugador siguen con la volada vieja (`vuela`).
- Para mirarlos: `t_vol.py semilla tiro` (cuadro por cuadro) y `t_volz.py` (de cerca), con `/home/claude/jug` servido en el 8766.
- **Se juegan en Mi jugador** (idea aprobada el 24/12: "me gusta que el resultado dependa de vos"): si estás en la cancha, la tanda se juega ANTES de anotar el partido (`pvTermina` -> `p.tj`), el resultado queda en `p.tp` y `penales()`/`ciAnota` usan ese. Patear: seis zonas del arco, según el remate y si el golero adivina (no se avisa para dónde se tira: al usuario no le gustó). Atajar: tres zonas mientras el otro corre en cámara lenta, con una pista que acierta más y llega antes con mejores reflejos. Se guarda tiro a tiro: cerrar el juego no la reinicia. En Mi club es solo para mirar.
- `pvVaPen(p)` dice si se va a penales, para copas clásicas, por etapas, playoffs y selección. Medido con `t_tanbal.py` (1035 partidos, sin errores): patear convierte 70 a 85 % según remate y zona; el golero gana 57 % de las tandas con reflejos 45 y 77 % con 90 si usa la pista. Prueba con toques: `t_tanj.py pat|arq ANCHOxALTO`. En qué turno pateás se sortea (`tj.yo`).
- Antes la copa clásica sorteaba los penales por su cuenta; ahora todo pasa por `penales()`.
- Las rayas de la manga nacen arriba del hombro (el usuario marcó dos veces la bola lisa en Wanderers). Revisar siempre con `t_hombros.py`, que recorre todos los estilos de camiseta con clubes reales.
- Los puntos errados van en rojo liso, sin cruz (pedido del usuario).

## Penal en medio del partido (v64, publicada el 24/12)

- `mipenal.js`: al mirar un partido, si hay penal se ve con la misma animación y el partido sigue. No agrega goles: uno de cada diez goles es de penal, y algunos tiros atajados o errados (0,36 penales por partido, entran 76 %). Queda en `p.pe` hasta que se resuelve (`peAnota`), así cerrar el juego no lo pierde. Patea el elegido en "Quién le pega".
- En Mi jugador se juega si sos el golero, o si te toca patear (según tu remate).
- **Dos goles en el mismo minuto** (lo vio el usuario: se festejaba uno solo): el del rival pasa al minuto siguiente (`p.pd`). Pasaba en 2 % de los partidos. `t_pegol.py` compara goles por partido: 1,24 y 1,44 antes, 1,23 y 1,42 ahora.
- `t_igual_mj` da DISTINTO contra la v63 por ese cambio de orden del azar; desde la v64 vuelve a servir.
- Pruebas: `t_pe.py`, `t_pemj.py pat|arq`.

## Mundo inventado (26/12: generador hecho y probado, falta el ok de los nombres y conectarlo)

- `herramientas/planteles/mundo/mimundo.js`: `mmArma(semilla)` da un paquete entero (1.634 clubes, 227 torneos, 93 clásicos). No se edita a mano: sale de `mimundo_base.js`, `nombres.txt`, `jugadores.txt` y `formatos.json` (`arma_formatos.py`, `compacta.js`, `arma_mimundo.js`). `arma_juego.py` tiene los cambios al juego, base para `parche_mimundo.py`.
- Controles: 300 mundos sin ningún club real; 0 futbolistas reales en 40.850; 12 temporadas con los mismos puntos y goles que el Mundo real. Suma 84 KB. Las listas de nombres reales para controlar (`famosos.txt`, `retirados.txt`) no se suben al repo.
- Nombres a confirmar con el usuario: "Gran Copa de X", "Duelo de Campeones de X" (supercopas), "Copa de Clubes de Sudamérica", "Copa del Planeta". "Supercopa de España" y parecidos son nombres reales, por eso no se usan.
- Falta: la pantalla de inicio sin paquetes (dibujarla antes), y guardar en cada partida vieja su camiseta y colores antes de sacar las tablas reales (sin eso quedan lisas).
- Mejoras vistas: el escudito sale siempre a rayas aunque la camiseta sea lisa; los nombres de México y Centroamérica son muy rioplatenses; la Vitrina muestra copas de otro continente como "por ganar".

## El paquete Mundo completo (26/12, guardado)

- Un solo archivo de 13 MB con todo adentro, escudos incluidos, y una clave `extra` con lo que hoy vive en el juego (camisetas, colores, promedios). Se le mandó al usuario por el chat y se rehace con `mundo/completo/arma.py`. Importado por archivo da la misma partida que el Mundo de siempre.
- Para que sirva en la versión nueva: botón de importar al elegir paquete, que Mi club y Mi jugador arranquen desde un archivo, y que el juego lea `extra` (cambio probado en `t_extra.py`).
- **`mundo/completo/inventario.md`**: todo lo real que hay que sacar del juego base, dónde está y qué pasa si se saca.

## Nivel y techo a lo largo de las temporadas (v65, publicada el 25/12)

- Medido con `mide_techos.py` (Mundo completo, 30 temporadas, 8 partidas; `corre_techos.sh`, `ve_techos.py`, `cuadro_techos.py`; `ACA=1` = un club se lleva a todos los de 90 desde 2031).
- Hoy: el total de cracks se mantiene (90 o más: 59 en 2027, unos 43 en 2038-50; el promedio baja de 57,5 a 54,4), pero se corren de puesto: con 88 o más, arqueros 4 → 22, extremos izquierdos 16 → 8, centrodelanteros 28 → 14. De 94 o más, 11 → 2. Los inventados con techo 90+ tienen 67 a los 21 y casi ninguno llega (8 % pasa los 90; de los reales, la mitad).
- Por qué: los clubes compran y mejoran buscando el mismo nivel en las cuatro líneas (en los reales la delantera está 2,4 arriba y el arquero 2,4 abajo: `mide_lin.js`), y las joyas nacen muy lejos de su techo y crecen lento.
- `parche_techos.py` (ya en `armar_todo.sh`): `LINEA` (cada línea apunta a su nivel, en compras, trabajo del año y juveniles), crecimiento según lo que falta, menos joyas pero que llegan, alguno de 94 a 97 cada tanto, y dos frenos para que no se junten de más arriba (`creceOtro` con techo 85+, trabajo del año de 85 a 87). Medido en 2038-50 (10 partidas): de 90+ 47, de 88+ 127, extremos izquierdos de 88+ 12, arqueros 9, de 94+ 3, techo 90+ que llega a 90 el 46 %. El usuario no quiere más jugadores de 90 que al principio.
- Para probar otros valores: `BASE=copia_sin_el_parche.html prueba_techos.sh nombre veces W=.. C=.. J=..` y `cuadro_techos.py nombre`.

## La plata, las cláusulas y los suplentes (v65, publicada el 25/12)

- Por qué: con el City en 2050 sobraban miles de millones (11.000 sin fichar, 25.000 fichando). La hinchada crecía 25 veces también en un gigante, los sueldos casi no subían y nadie tocaba lo que sobraba. Los precios del comienzo estaban bien.
- `parche_plata.py`: tope de hinchada según el tamaño (`ecHinT`), sueldos no menores al 55 % de lo que entra, y al empezar el año la directiva se lleva el 80 % de lo que pasa de una reserva (`ecGuarda`: 0,3 a 1,5 años de ingresos; los chicos pueden ahorrar). Aviso en La semana (`e.di`).
- `micontrato.js` / `parche_contrato.py` (idea del usuario, en vez de encarecer a las figuras): contratos calculados, no guardados (`ctFin`, `ctLibre`, `ctCl`). A la mayoría de las figuras de clubes de 80 o más no las venden: cláusula (España 3,1 a 4,2 veces el valor; Francia no usa) o esperar. El que termina contrato y no renueva se compra más barato o firma desde la mitad del año y llega gratis (`S.mc.pre`, `ctLlegan`, prima del 30 %). Filtro Precio: "Quedan libres". Un crack no viene a ser suplente.
- `mibanco.js` / `parche_banco.py`: el que por nivel debería jugar y no juega quiere jugar más y después pide irse (`S.mc.bq`); si es de 85 o más se va al terminar esa temporada, los demás un año después.
- Medido (`corre_plata.sh`, 24 años): City fichando termina cada año con 0 a 700 millones, casi siempre menos de 500. Wanderers igual que antes.
- Pruebas: `t_contrato.py`, `t_banco.py`, `t_merc2.py`. Sin hacer: renovar los contratos propios y que otros paguen la cláusula de los tuyos.

## Los sueldos (v65, publicada el 25/12)

- `misueldos.js` / `parche_sueldos.py`. El total que antes era "Sueldos" se parte en Jugadores (65 %) y Personal del club. A cada uno le toca según su nivel (`suRef`; Mbappé 63, Haaland 88 millones).
- Fichar tiene dos pasos: el club acepta y después se habla con el jugador (`O.r.t==='habla'`, `suVista`, `suCierra`). `suPide`: el que viene en alza pide más de lo que gana; el que pasó los 30, bajó de nivel o es suplente acepta menos (`piso`). Ofrecer de más convence un poco al que duda; tres intentos. Si te vas sin cerrar, el club mantiene el precio. Lo arreglado queda en `S.mc.sl` (4 años) y las primas en `S.mc.pr`.
- El que queda libre pide el 75 % de su valor como prima, en 5 cuotas, y un 25 % más de sueldo (idea del usuario: el caso Mbappé).
- El usuario no quiere el sueldo de cada jugador a la vista: aparece solo al hablar con él.
- Medido 24 años fichando: City 617 millones de caja como máximo, Real Madrid 513; Wanderers igual de justo. Las pruebas `t_merc*.py` ya hacen el segundo paso.
- Para la 66: renovar los contratos propios y que otros paguen la cláusula de los tuyos (pantallas nuevas: mostrarlas dibujadas antes).

## Contratos de los tuyos y cláusulas (v66, publicada el 26/12, aprobada por el usuario)

- `mirenueva.js` (reglas), `mirenueva_ui.js` (pantallas), `mirenueva.css` y `parche_renueva.py` (va después de `parche_sueldos.py`).
- Las tres pantallas salen de las imágenes de Nano Banana del 26/12 (`docs/pedidos-imagenes/8, 9 y 10`) y están en el lienzo, hoja "Contratos y cláusulas" (`lienzo27.py`). No se agregó una pestaña: Contratos es un botón arriba, al lado de Vender. La charla reusa la barra y los botones de los sueldos (`ui.mrcO` con `rn:1`).
- Reglas: a los suplentes los renueva el club solo; los titulares, las promesas y los que superan el nivel del club (`rnImp`) los arregla el técnico, unos 3 por año. Se puede desde el año anterior, una vez por año. Desde la mitad del año otro club puede arreglar con ellos (`rn.sa`) y se van gratis.
- La cláusula queda fija en plata al firmar (`S.mc.sl[k][2]`), en tres alturas (`RN_CL`); la alta se paga en el sueldo. Solo en España, Portugal, Brasil, Argentina y Uruguay.
- Si pagan una (`rn.cp`), el club no puede negarse: `rnQueda()` intenta convencerlo con un 25 % más de sueldo, `rnVa()` lo deja ir. Si se juega la fecha sin contestar, se va.
- Partidas viejas: el primer año no se le termina a nadie (`rn.g`).
- Medido (`mide_renueva.py`, `ve_renueva.py`, 14 temporadas, 3 veces cada club): renovando, Peñarol y Wanderers quedan con el mismo nivel y plata parecida que sin el cambio. Los sueldos suben hasta 12 %. Cláusulas pagadas: de 2 a 6 en 14 años. Sin renovar a nadie, el club pierde de 5 a 10 puntos de nivel.
- Mi jugador da igual (`t_igual_mj`). Reglas y capturas: `t_renueva.py [index] ANCHOxALTO` (844x390, 740x360 y 1180x820).

## Paquetes de afuera (v67 publicada el 26/12: seguridad)

- `misegu.js` / `parche_segu.py`: todo paquete o partida que llega por archivo o link se limpia antes de usarse (texto y claves sin < > " `, imágenes solo las que vienen adentro, sin links de afuera, tope de peso). Antes, el nombre de un país podía ejecutar código. Prueba: `t_pack_malo.py index.html`.
- En marcha: importador con vista previa y biblioteca, creador de paquetes en el juego, guía y plantillas para la web. Imágenes de referencia: `docs/pedidos-imagenes/11` a `14`. Sin estrellas ni calificaciones (decisión del usuario).
- **Paquetes y creador para la v68** (26/12, pantallas aprobadas, sin publicar): `micreador.js` (motor), `parche_creador.py`, `mipaqui.js` y `mipaqui.css`. Copia de prueba y capturas: `pendiente/arma.py` y `pendiente/fotos.py ANCHOxALTO`. Andan: elegir mundo, crear, clubes, torneos, clásicos, datos y compartir. "De la comunidad" está dibujada, sin estrellas, leyendo `ui.pk.comu`.
- Falta: el importador (`mipaq.js`, apenas empezado, ver `pendiente/AVANCE.md`), conectar los botones Importar, Jugar, planilla, completar, foto y pegar jugadores, y la auditoría de seguridad. Los agentes se detuvieron el 26/12 a las 2:48.
- La lista de la comunidad: un archivo chico con nombre, autor, link, peso y huella de cada paquete aprobado. La huella hace que nadie pueda cambiar el archivo después de aprobado; para sacarlo alcanza con borrar su renglón.

## Mundo inventado, paquetes y creador (v68, publicada el 27/12, aprobada por el usuario)

**Qué trae.** Al empezar, "¿Con qué mundo jugás?": Mundo Master (inventado, 128 países y 1.634 clubes, `mimundo.js`), Tus paquetes, De la comunidad, Importar (link o archivo) y Crear el mío. Los paquetes viejos ya no se ofrecen para partidas nuevas; las partidas empezadas siguen igual.

**Orden de los parches**: … `parche_segu`, `parche_version`, `parche_mimundo`, `parche_creador`, `parche_paqui` (pantallas, `mipaqui.js` y `.css`), `parche_paq` (entrada segura, `mipaq.js`), `parche_audita`. `parche_csp.py` va último de todo, lo corre `pub.sh` después de poner el número: lleva la huella del código y si después se cambia una letra ese script no corre.

**Revisión de seguridad**: `herramientas/planteles/auditoria/audita_segu.py CARPETA [largo]`. La corta (2 a 3 min) corre sola en `pub.sh` y frena la publicación si algo falla. Necesita `salida/partida-mc.json` y `-sim.json`: se hacen con `pruebas/genera.py CARPETA`. Un solo navegador a la vez.

**Lista de la comunidad**: `comunidad.json`, al lado del juego. `python3 comunidad.py` con `sumar LINK`, `revisar`, `lista`, `sacar ID [--bloquear]`. Guarda la huella del archivo: si el autor lo cambia, no baja hasta aprobarlo de nuevo.

**Links**: andan GitHub y Dropbox (este, sin probar con un archivo de verdad). Drive no, desde un navegador.

**Pruebas viejas**: las que tocan `.bv-pk` y `bvBajar` esperan la pantalla anterior; para correrlas, en una copia cambiar `pkEntra();return vPk();` por `setTimeout(bvPreguntar);return vBienvenida();`. Las nuevas: `v68_flujo.py`, `v68_fotos.py`, `v68_afuera.py`, `v68_celu.py`.

**Falta decidir (usuario)**: a dónde llegan los reportes y los paquetes para la lista (`PAQ_REPORTA` en `mipaq.js` y dos lugares en `guia.md`); la web con la guía (`herramientas/planteles/web`, el diseño primero en Nano Banana).

**Volver atrás**: publicar lo viejo con un número más alto.

## Creador completo (v69, publicada el 27/12, aprobada por el usuario)

- **Pedido del usuario**: personalización total en los paquetes.
- **Club, jugador, países, ajustes y clásicos**: `mipaqui.js`. **Torneos**: `mitorneos.js` (`parche_torneos.py`): quiénes entran a cada copa, tabla con zonas, grupos, etapas, promedios, repechajes, historia. **Datos nuevos**: `mimas.js` (`parche_mas.py`): suplente, tela con imagen, logo e importancia de torneos, bandera y selección de países, contratos, caras, técnico, instalaciones, cambios y mercado. Funciones y campos en `masdatos/FUNCIONES.md`.
- **Orden**: … `parche_audita`, `parche_mas`, `parche_torneos`, y `parche_csp` en `pub.sh`.
- **Pruebas**: `v69_club.py`, `v69_ropa.py`, `torneos/casos.py` y `mono.py`, `masdatos/`.
- **Quedó afuera**: otras copas dibujadas (piden dibujo nuevo, pasa por Nano Banana), imagen del estadio (ninguna pantalla la muestra), cupo de extranjeros (el juego no tiene esa regla), fotos de jugadores.

## Trofeos, vitrina, retiro e historial (pedido del 27/12, para la v70)

- **Pedido del usuario**: que cada torneo lleve su trofeo en el paquete; una vitrina con las copas ganadas en la carrera; poder retirarse como técnico y como futbolista, con una pantalla que recorra la carrera; y un registro de todas las partidas jugadas, donde se puedan borrar o dejar. Fotos de jugadores: quedó en que no.
- **Los trofeos nuestros son inventados.** No se dibujan ni se piden copias de trofeos reales; cada uno puede cargar su imagen en su paquete.
- **Diseño**: cuatro pedidos de Nano Banana en `docs/pedidos-imagenes/pedidos-v70.md` (copas, vitrina, retiro, historial). Falta que el usuario mande las imágenes.
- **Parte interna**: `mitrofeo.js` y `mihist.js`.

### v70, avance del 27/12

Publicado como v70:

- Trofeos: `mitrofeo.js`, `parche_trofeo.py`, lámina `per/copas*.webp` (12 modelos, de `docs/pedidos-imagenes/18-copas.jpg` con `alisa_copas.py` y `recorta_copas.py`). Cada torneo lleva un modelo o una imagen propia del paquete; el creador carga de a una o varias por nombre de archivo.
- Retiro, vitrina e historial: `mihist.js`, `parche_hist.py`. Fichas en la base `master-futbol-historial`; no se borran al borrar la partida. El técnico se retira al terminar una temporada, a cualquier edad, y es obligatorio a los 75; el futbolista igual, obligatorio a los 39.
- La despedida usa al futbolista del debut (`per/adios0-2.webp`) en el túnel (`per/tunel.webp`), con `adios_corta.py` y `adios_capas.py`.
- Pruebas: `v70_igual.py` (misma suerte que la 69 en los dos modos), `v70_func.py`, `v70_crea.py`, `v70_ve.py`; auditoría corta 35 de 36 (la que falta es el número de versión, que pone `pub.sh`). Auditoría larga 84 de 85 (la misma).
- Botón de retirarse: chico y rojo, solo en Mi carrera, con pregunta aparte ("Seguir jugando" es el botón lima). Pedido del usuario: que no quede cerca de los que hacen seguir.
- Trofeos con nombre real: `trofeos.json` del repo de paquetes (78 ligas y copas, imágenes libres de Wikimedia Commons, créditos en `TROFEOS.md`). El juego lo baja con `trOficial()` para los paquetes de `ESC_PACK`, también en partidas ya empezadas; si un torneo ya tiene trofeo propio, lo respeta. Al cambiar el archivo, subir `TR_OFI`. Cómo se armó: `herramientas/planteles/copas/` (Wikimedia pide identificarse, ir de a un pedido y usar miniaturas de 250, 330, 500 o 960).

### v71, 27/12: trofeos del paquete, todos dibujos

- El usuario no quiere fotos en las copas de su paquete. `trofeos.json` tiene ahora los 227 torneos: 59 dibujos libres de Wikimedia y 168 diseños propios (`herramientas/planteles/copas/dibuja.py` las formas, `todos.py` el reparto por país). Los propios son inventados: no copian el trofeo real.
- `TR_OFI=2`: las partidas que ya habían bajado los anteriores los cambian solas (`antes` en el archivo dice cuáles). Un trofeo cargado a mano se respeta.

## v72: Mi jugador solo juega

- El usuario avisó que en Mi jugador salían cosas de técnico. Eran de la v61: la franja del ayudante con "por dónde atacar" en la previa y el vestuario del entretiempo (charla, idea, formación y cambios). La idea, la formación y los cambios de verdad cambiaban el partido.
- **Regla**: en Mi jugador no se elige nada del equipo. Todo lo nuevo de `vPvPre`, `vPv` y `pvAct` pregunta antes por `S.mj`. Además `pvAct` corta ahí los botones de técnico (`parche_tecnico.py`), aunque una pantalla los muestre por error.
- El entretiempo de Mi jugador vuelve al de antes: el partido en pausa y "Segundo tiempo".
- `t_mjsolo.py` recorre las pestañas, la previa, el partido, el entretiempo y el final buscando botones de técnico: correrla siempre que se agregue algo a Mi club. `t_igual_mj.py` da IGUAL.
- `t_mjug_base.py` y `t_igual_mj.py` ahora arrancan con el mundo inventado (desde la v68 no hay paquete Sudamérica para elegir).
- En un entorno nuevo, antes de `pub.sh`: `mkdir -p herramientas/planteles/auditoria/salida` y `python3 herramientas/planteles/auditoria/pruebas/genera.py /home/claude/master-futbol`. Usa el paquete Sudamérica, porque con el mundo inventado la partida va a IndexedDB y la revisión no probaría nada.
