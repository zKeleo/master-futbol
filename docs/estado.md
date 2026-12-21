# Master Fútbol: estado del proyecto y lo que sigue

Hoja de traspaso para retomar el trabajo en un chat nuevo. Actualizada el 21/12/2026.

## Dónde está todo

- Juego: https://zkeleo.github.io/master-futbol/ (repo `zKeleo/master-futbol`, rama `main`, GitHub Pages).
- Revisión de escudos: https://zkeleo.github.io/master-futbol/escudos.html
- Armar paquete con imágenes: https://zkeleo.github.io/master-futbol/armar-paquete.html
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

- El servidor de trabajo de Claude no puede bajar imágenes de Wikimedia (bloqueo por robots / 429). Desde un navegador normal sí: por eso existe `armar-paquete.html`.
- El lienzo no carga imágenes de otros sitios; para ver escudos usar páginas en GitHub Pages.
- Google Play pone los escudos de equipos como ejemplo de contenido que infringe: la versión de la tienda va con escudos de colores y el paquete con escudos reales vive aparte (como los datapacks de comunidad de World Soccer Champs).

## Lo que sigue

1. El usuario arma el paquete con imágenes en `armar-paquete.html` desde su tablet o PC y lo prueba (Armado → Cargar paquete desde archivo). Después crea un repo aparte (por ejemplo `master-futbol-paquetes`) para alojarlo.
2. En la pantalla "¿De qué país es tu partida?", una lista de paquetes para bajar con un toque (como World Soccer Champs). Diseñarla en el lienzo primero.
3. Decisiones que tiene que tomar el usuario:
   - "Empezar de cero": ¿vuelve al paquete Sudamérica o al paquete que esté usando?
   - El historial entre clubes hace crecer la partida (+30–40 %; unos 100 KB, muy por debajo del límite). ¿Se acepta así?
   - Revisar nombres de clásicos dudosos (Defensor–Danubio, San Lorenzo–Huracán, Colo-Colo–Católica) y agregar los de Liga de Quito.
4. Portal: la columna "Cómo viene la temporada" repite estructura; cuando una liga terminó y siguen las copas, repite la tabla final.
5. Plan de juego acordado antes de Android: historia de cada club (temporadas en Primera, máximo goleador histórico), pases de jugadores y envejecimiento, una segunda copa internacional y una Supercopa, rediseño de las llaves de las copas y de las pantallas Equipos y Armado.
6. Después: app Android con Capacitor (APK armado con GitHub Actions), cuenta de Play Console (US$25), política de privacidad, prueba cerrada con 12 testers durante 14 días. Más adelante: Mi club, monetización (nunca anuncios en medio de una fecha, nada de sobres al azar pagos) y Mi jugador.
