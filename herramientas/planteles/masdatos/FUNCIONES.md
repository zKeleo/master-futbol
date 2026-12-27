# Lo nuevo del paquete y las funciones del creador (para las pantallas)

Todo es opcional. Lo que no está queda como hoy. Las funciones siguen el estilo de siempre: un paso para deshacer, y devuelven `{ok:true,…}` o `{mal:'por qué no'}`.
En todas, `null` (o `''`) saca el dato y lo que no se nombra no se toca. Todo color es `#rrggbb`.
Copia para probar: `python3 /home/claude/masdatos/arma.py` (deja `/home/claude/masdatos/juego/index.html`).

## 1. Campos nuevos en el paquete

**Club** (`equipos[]`)
| Campo | Qué es | Límite |
|---|---|---|
| `ropa` | `{m, sh, so}`: colores de mangas, pantalón y medias de la titular | |
| `k2` | La suplente: `{c1, c2, k, m, sh, so}`. `c1` obligatorio; `k` como el `k` del club (`"r"`, `"t:112233"`) | |
| `tela`, `tela2` | Imagen de la tela (titular y suplente), recortada por la silueta. Necesita igual los colores: las jugadas dibujadas usan los colores | como el escudo |
| `info.dt`, `info.pres` | Técnico y presidente | 30 letras |
| `info.socios` | Socios | 0 a 5.000.000 |
| `info.hin` | Cuánta gente va a la cancha en un partido normal | 100 a 250.000 |
| `info.plata` | Con cuánto arranca para fichar (US$) | 100.000 a 2.000.000.000 |
| `info.ins` | Instalaciones `{pre, can, med, fis}`: predio, cantera, médicos, preparación física | 1 a 5 |

**Jugador**: lugar 12 de la lista (opcional), un objeto:
`{pie:'D'|'I'|'A', con: año en que termina el contrato, cl: cláusula en US$ (0 = no tiene), su: sueldo por año en US$, val: cuánto vale en US$, car: 0 a 15 (cara dibujada, per/f0.webp a f15.webp)}`

**Torneo** (`competiciones[]`)
| Campo | Qué es | Límite |
|---|---|---|
| `logo` | Imagen | como el escudo |
| `col` | Color del torneo | |
| `metal` | Color de la copa dibujada: `"oro"`, `"plata"`, `"bronce"` | |
| `imp` | Importancia | 1 a 5 |
| `tramo` | Copa "durante": en qué parte de la temporada se juega, `[0, 50]` = primera mitad | 0 a 100 |

**Países**: `fichas`, al lado de `paises`: `{"TIZ": {…}}`
| Campo | Qué es | Límite |
|---|---|---|
| `ban` | Bandera de tres colores: `{d:'h'` franjas acostadas `|'v'` paradas `|'d'` en diagonal`, c:[…]}` (2 o 3 colores) | |
| `img` | Bandera con imagen (gana sobre `ban`) | como el escudo |
| `c1, c2, k, m, sh, so` | Camiseta de la selección | |
| `nom` | Código del país del que suenan los nombres de los inventados | |
| `plata` | Cuánta plata mueve su fútbol | 1 a 5 (3 = un país mediano de Europa) |
| `tal` | Cuántas figuras salen de su cantera | 1 a 5 |
| `conf` | Continente donde juega la selección: `S` Sudamérica, `E` Europa, `N` Norte y Centroamérica, `F` África, `A` Asia, `O` Oceanía. Con esto un país inventado tiene selección, eliminatorias y Mundial | |
| `nv` | Nivel de la selección | 40 a 95 |

**Ajustes** (`config`): `cambios` (1 a 9, normal 5), `mercado` (`'normal'`, `'siempre'`, `'inicio'` = solo antes de la primera fecha).

## 2. Funciones

**cdpClub(id, c)** — acepta además: `completo, dt, pres` (texto), `socios, hin, plata, loc` (número), `gol:[nombre, goles]`, `tit:{liga:4, segunda:1, copa:2, [id de una copa]:n}` (reemplaza todo), `ins:{pre,can,med,fis}`, `filial: id`, `ropa:{m,sh,so}`, `k2:{c1,c2,e,c3,m,sh,so}` (`e` estilo y `c3` tercer color, igual que en la titular; se puede mandar una parte sola; `k2:null` la saca), `tela:null`, `tela2:null`.

**cdpJug(id, i, c)** y **cdpJugMas(id, c)** — además: `pie, con, cl, su, val, car, alt` (altura en cm, 140 a 220), `pj`, `go` (partidos y goles).

**cdpComp(id, c)** — además: `col, metal, imp, tramo, logo:null`.

**cdpPaisFicha(k, c)** — `ban:{d,c}, img:null, c1, c2, e, c3, m, sh, so, nom, plata, tal, conf, nv`. `cdpPaisFicha(k, null)` saca toda la ficha.

**Imágenes** (async, reciben el archivo elegido y devuelven `{ok,w,h,bytes}`): `cdpTela(id, f, suplente)`, `cdpLogo(idTorneo, f)`, `cdpBandera(codigoPais, f)`. Como `cdpEscudo`.

**cdpConfig(c)** — `sorpresas, evolucion, localia, cambios, mercado`. `null` vuelve a lo normal.
**cdpAnio(y)** — el año en que arranca. Corre los nacimientos, contratos e historia, así todos quedan con la misma edad.
**cdpCampeones(idTorneo, L)** — `L=[[año, id de club o nombre], …]`. Reemplaza la lista.
**cdpContinente(nombre, paises, antes)** — crea o cambia un grupo de países; `antes` es el nombre viejo si se renombra. `cdpContinenteSaca(nombre)`.
**cdpPrevia(idLiga, año, idClub, puntos, partidos)** — los puntos de antes, para el promedio. Sin puntos, los saca.

## 3. Para dibujar (no cambian nada)

- `cdpMasClub(id)` → `{completo, apodo, cap, fund, dt, pres, socios, hin, plata, loc, filial, gol, tit, ins, ropa:{m,sh,so}, k2:{c1,c2,c3,estilo,m,sh,so}|null, tela, tela2, kit, kit2|null, auto:{plata, hin, ins}, titulos:[[clave, nombre, cuántos]]}`. `kit` y `kit2` van derecho a `kitCam(kit,{w})`; la tela sale adentro. `auto` es lo que pone el juego si no se elige (para mostrar en gris).
- `cdpMasJug(id, i)` → `{pie, con, cl, su, val, car, alt, pj, go, auto:{val, car}}`.
- `cdpMasTorneo(id)` → `{logo, col, metal, imp, tramo, auto:{imp}}`.
- `cdpMasPais(k)` → `{n, ban, img, c1, c2, c3, estilo, m, sh, so, nom, plata, tal, conf, nv, kit, bandera (html listo), auto:{nom, plata, tal, conf, nv}, sel (si va a tener selección)}`.
- `cdpMasDatos()` → `{anio, config:{…con los normales puestos}, continentes:[[n,[…]]]}`.
- `cdpCaras()` → `[0…15]`; `cdpCara(n, kit)` → html de la cara dibujada.
- Opciones para los selectores, `[valor, nombre]`: `CDP_IMP, CDP_METAL, CDP_CONF, CDP_BAN, CDP_PIE, CDP_PLATA, CDP_TAL, CDP_MERCADO, CDP_INS`, y `cdpNombresDe()` → `[código, país]` para `nom`.
