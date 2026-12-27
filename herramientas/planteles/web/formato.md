# El archivo de un paquete, campo por campo

Un paquete es un archivo de texto en formato JSON. El creador del juego lo escribe solo. Esta página es para quien quiere armarlo o corregirlo a mano en la computadora.

Lo más fácil es partir de una plantilla: [una liga de 8 clubes](plantillas/liga-de-8.json) o [un país con dos divisiones y copa](plantillas/pais-dos-divisiones.json).

En las tablas:

- **Obligatorio**: si falta, el juego no acepta el paquete.
- **Límite**: hasta dónde llega el creador. Un texto más largo se corta y un número que se pasa se lleva al tope.

## Reglas generales

- El archivo termina en `.json` y se guarda en UTF-8, para que se vean bien las tildes y la ñ. El `.mfp` que hace el creador es ese mismo texto comprimido: un zip con un `paquete.json` adentro.
- Puede tener hasta 60 millones de letras. Desde unos 16 MB, el creador avisa que va a costar bajarlo.
- En los textos no van `<`, `>`, `"` ni `` ` ``: el juego los cambia por `‹`, `›`, `”` y `’`. Las letras invisibles se sacan.
- Los links a imágenes de internet se borran. Los escudos van adentro del archivo.
- Lo que no figura en esta página se ignora.

## El archivo más chico que funciona

```json
{
  "formato": "master-futbol-pack",
  "version": 1,
  "nombre": "Mi primer paquete",
  "paises": {"TIZ": "Costa de Tiza"},
  "equipos": [
    {"id": "t1", "n": "Puerto Tiza", "p": "TIZ", "lv": 70},
    {"id": "t2", "n": "Nube Alta", "p": "TIZ", "lv": 66}
  ],
  "competiciones": [
    {"id": "liga", "type": "liga", "name": "Liga de la Costa", "p": "TIZ", "tier": 1, "formato": "iv", "teams": ["t1", "t2"]}
  ]
}
```

Los jugadores, los colores y todo lo demás los pone el juego.

## Datos del paquete

| Campo | Obligatorio | Qué es | Límite | Ejemplo |
|---|---|---|---|---|
| `formato` | Sí | Siempre el mismo texto | | `"master-futbol-pack"` |
| `version` | Sí | Siempre 1 | | `1` |
| `nombre` | Sí | Cómo se llama | 40 letras | `"Liga de ocho"` |
| `autor` | No | Un apodo, no tu nombre completo | 30 letras | `"Tinta"` |
| `descripcion` | No | De qué se trata | 200 letras | `"Una liga de barrio"` |
| `anio` | No | Año en que arranca. Sin este dato, el juego arranca en 2026 y el creador en 2027 | 1950 a 2100 | `2027` |
| `paises` | Sí | Código y nombre de cada país | 250 países, 24 letras cada nombre | `{"TIZ": "Costa de Tiza"}` |
| `equipos` | Sí | La lista de clubes | 3.000 | ver "Un club" |
| `competiciones` | Sí | Ligas y copas. Al menos una liga con dos clubes | 600 | ver "Una liga" y "Una copa" |
| `clasicos` | No | La lista de clásicos | | ver "Un clásico" |
| `continentes` | No | Grupos de países | 12 | `[["Mares", ["TIZ", "CDL"]]]` |
| `config` | No | Cómo se comporta el juego | | ver "Ajustes" |
| `campeones` | No | Campeones de años anteriores | | ver "Historia" |
| `previas` | No | Puntos de años anteriores, para los promedios | | ver "Historia" |

El código de un país son tres letras mayúsculas, sin tilde ni ñ. Hay dos que ya están tomados: `INT` (copas entre países) y `OTR` (otro país).

Los `id` de clubes, torneos y etapas llevan solo letras sin tilde, números, `-` y `_`, hasta 32. No se repiten.

## Un club

```json
{"id": "t1", "n": "Puerto Tiza", "p": "TIZ", "lv": 74, "c1": "#0b5fa5", "c2": "#ffffff", "k": "r", "s": "PTI", "info": {"ciudad": "Puerto Tiza", "estadio": "Muelle Blanco", "cap": 12000, "fund": 1931}}
```

| Campo | Obligatorio | Qué es | Límite | Ejemplo |
|---|---|---|---|---|
| `id` | Sí | Código del club, sin repetir. Es el que usan las ligas, las copas y los clásicos | 32 letras | `"t1"` |
| `n` | Sí | Nombre | 32 letras. Con más de 19 se puede ver cortado | `"Puerto Tiza"` |
| `p` | Sí | Código del país | Tiene que estar en `paises`, o ser `OTR` | `"TIZ"` |
| `lv` | Sí | Nivel | 1 a 99 | `74` |
| `c1`, `c2` | No | Los dos colores | `#` y 3 o 6 cifras | `"#0b5fa5"` |
| `k` | No | Camiseta: una letra de la lista. Con tres colores, dos puntos y el tercero sin `#` | | `"r"`, `"t:112233"` |
| `s` | No | Sigla | 3 letras | `"PTI"` |
| `escudo` | No | Imagen adentro del archivo: PNG, JPG, WebP o GIF en base64 | 2 millones de letras. El creador la achica a unas 40.000 | `"data:image/webp;base64,UklG…"` |
| `info` | No | Datos de la ficha | | ver abajo |
| `loc` | No | Cuánto pesa jugar en su cancha. Lo normal es 1 | 0.3 a 2 | `1.2` |
| `filial` | No | `id` del club del que es filial. Un filial no sube ni juega copas | | `"t1"` |
| `pl` | No | El plantel. Si no está, lo inventa el juego | 40 jugadores | ver "Un jugador" |

### Camisetas (`k`)

| Letra | Estilo | Letra | Estilo | Letra | Estilo |
|---|---|---|---|---|---|
| `l` | Lisa | `a` | Aros | `c` | Cuadros |
| `r` | A rayas | `o` | Aros finos | `y` | La V |
| `g` | Bastones anchos | `h` | Franja horizontal | `u` | Hombros |
| `f` | Rayas finas | `i` | Franja horizontal con vivos | `s` | Costados |
| `v` | Franja vertical | `x` | Banda cruzada | `k` | Cruz |
| `w` | Franja vertical con vivos | `z` | Banda cruzada al revés | `t` | Rayas de tres colores |
| `m` | Mitades | `n` | Banda cruzada doble | `j` | Doble franja |
| `q` | Cuartos | `d` | Diagonal | | |

Llevan tercer color: `t`, `w`, `i`, `j` y `n`.

### Ficha (`info`)

| Campo | Qué es | Límite | Ejemplo |
|---|---|---|---|
| `ciudad` | Ciudad | 30 letras | `"Puerto Tiza"` |
| `estadio` | Estadio | 40 letras | `"Muelle Blanco"` |
| `apodo` | Apodo | 30 letras | `"Los tizeros"` |
| `completo` | Nombre completo | 80 letras | `"Club Social Puerto Tiza"` |
| `cap` | Cuánta gente entra | 100 a 250.000 | `12000` |
| `fund` | Año de fundación | Desde 1800 | `1931` |
| `gol` | Goleador histórico: nombre y goles | 40 letras | `["Bruno Tintero", 87]` |
| `tit` | Títulos ganados antes de empezar | 0 a 999 cada uno | `{"liga": 4, "segunda": 1, "copa": 2}` |

## Un jugador

Cada jugador es una lista de 11 datos, siempre en este orden:

```json
["Bruno Tintero", 1, "P", "TIZ", 2003, 75, 76, 0, 0, null, "0"]
```

| Lugar | Qué es | Límite | Ejemplo |
|---|---|---|---|
| 1 | Nombre | 32 letras | `"Bruno Tintero"` |
| 2 | Número. 0 es sin número | 0 a 99 | `1` |
| 3 | Línea: `P` arquero, `D` defensa, `M` volante, `A` delantero | | `"P"` |
| 4 | País, con su código | Tres mayúsculas | `"TIZ"` |
| 5 | Año en que nació | Entre 14 y 50 años antes de `anio` | `2003` |
| 6 | Nivel | 1 a 99 | `75` |
| 7 | Techo: hasta dónde puede llegar. Nunca menos que el nivel | 1 a 99 | `76` |
| 8 | Partidos jugados | 0 a 2.000 | `0` |
| 9 | Goles | 0 a 2.000 | `0` |
| 10 | Altura en centímetros, o `null` | 140 a 220 | `null` |
| 11 | Puesto, entre comillas. Con dos cifras, la segunda es el otro puesto que conoce | | `"0"`, `"97"` |

Los puestos: `0` arquero, `1` lateral derecho, `2` defensa central, `3` lateral izquierdo, `4` medio centro defensivo, `5` medio centro, `6` medio centro ofensivo, `7` extremo derecho, `8` extremo izquierdo, `9` delantero centro.

Conviene que cada plantel tenga 18 jugadores o más. Para compartirlo desde el creador, tiene que haber al menos un arquero.

## Una liga

```json
{"id": "primera", "type": "liga", "name": "Primera de Candela", "p": "CDL", "tier": 1, "formato": "iv", "baja": {"a": "segunda", "n": 2, "up": 2}, "teams": ["t1", "t2", "t3", "t4"]}
```

| Campo | Obligatorio | Qué es | Límite | Ejemplo |
|---|---|---|---|---|
| `id` | Sí | Código del torneo, sin repetir | 32 letras | `"primera"` |
| `type` | Sí | Siempre `"liga"` | | `"liga"` |
| `name` | Sí | Nombre | 40 letras | `"Primera de Candela"` |
| `p` | Sí | Código del país | | `"CDL"` |
| `tier` | Sí | División: 1 es la más alta | 1 a 9 | `1` |
| `formato` | Sí | `"iv"` ida y vuelta, `"i"` solo ida | | `"iv"` |
| `teams` | Sí | Los `id` de sus clubes, en el orden de la tabla del año pasado. De ese orden salen los que entran a las copas el primer año. Un club va en una sola liga | 2 a 64 | `["t1", "t2"]` |
| `baja` | No | Descenso: `a` es la liga de abajo, `n` cuántos bajan y `up` cuántos suben. `null` si no baja nadie | 0 a 20 | `{"a": "segunda", "n": 2, "up": 2}` |
| `etapas` | No | Las partes de un torneo más armado | 12 | ver "Etapas" |
| `campeon` | No | Con etapas: el `id` de la que define al campeón, `"anual"` o `"titulos"` (cada etapa da su título) | | `"fin"` |
| `puntos` | No | Por ganar, empatar y perder, de mayor a menor | 0 a 10 | `[3, 1, 0]` |
| `desempate` | No | `"dg"` diferencia de gol, `"victorias"` o `"entre"` (los partidos entre ellos) | | `"dg"` |
| `descenso` | No | `"anual"`, `"promedio"` o `"mixto"` | | `"promedio"` |
| `promTemp` | No | Cuántas temporadas cuenta el promedio | 1 a 10 | `3` |

## Una copa

```json
{"id": "copa", "type": "copa", "name": "Copa de las Islas", "p": "CDL", "cuando": "durante", "formato": "eliminacion", "fuentes": [{"liga": "primera", "desde": 1, "hasta": 10}, {"liga": "segunda", "desde": 1, "hasta": 6}]}
```

| Campo | Obligatorio | Qué es | Límite | Si no está |
|---|---|---|---|---|
| `id`, `name` | Sí | Código y nombre | 32 y 40 letras | |
| `type` | Sí | Siempre `"copa"` | | |
| `p` | Sí | País, o `"INT"` si es entre países | | |
| `fuentes` | Sí | De dónde salen los clubes | | |
| `formato` | No | `"eliminacion"`, `"grupos"` (grupos y llaves) o `"todos"` (solo grupos) | | `"eliminacion"` |
| `cuando` | No | `"durante"` la temporada o `"despues"` de las ligas | | `"despues"` |
| `grupos` | No | Cantidad de grupos | 1 a 32 | `2` |
| `pasan` | No | Cuántos pasan de cada grupo | 1 a 16 | `2` |
| `gruposIV` | No | Grupos de ida y vuelta | `true` o `false` | `false` |
| `llavesIV` | No | Llaves de ida y vuelta | `true` o `false` | `false` |
| `finalUnica` | No | La final a un solo partido | `true` o `false` | `true` |
| `cruces` | No | `"posicion"` (el mejor con el peor) o `"sorteo"` | | `"posicion"` |
| `orden` | No | `"puesto"` ordena por cómo terminaron; `"lista"` respeta el orden de `fuentes` | | `"puesto"` |
| `efecto` | No | Reparte lugares en vez de un título: `{"arriba": "primera", "abajo": "segunda", "plazas": 1}` | 1 a 20 plazas | `null` |
| `tit` | No | Con qué nombre se cuenta en los títulos (`info.tit`) | | |
| `sin` | No | Copas que se arman antes. El que juega una de esas no juega esta | | |
| `inicio` | No | Los clubes de la primera temporada | | |
| `cada` | No | No todos los años: `{"n": 4, "desde": 2029}` | Cada 1 a 10 años | |
| `etapas`, `campeon` | No | Igual que en una liga | | |

### De dónde salen los clubes (`fuentes`)

| Forma | Quién entra |
|---|---|
| `{"liga": "primera", "desde": 1, "hasta": 4}` | Del 1 al 4 de esa liga |
| `{"liga": "primera", "desde": 1, "hasta": 2, "abajo": true}` | Los dos últimos |
| `{"copa": "copa", "desde": 1, "hasta": 1, "sino": "primera"}` | El campeón de otra copa. Si ya entró, el que sigue en esa liga |
| `{"copa": "copa", "ultimas": 4}` | Los campeones de las últimas 4 ediciones |
| `{"equipo": "t1"}` | Siempre ese club |
| `{"lista": ["t1", "t2", "t3"], "cuantos": 2}` | Dos de esa lista: los que lleguen mejor |
| `{"paises": ["TIZ", "CDL"], "cuantos": 8, "tope": 5}` | Los 8 mejores de esos países, con no más de 5 de cada uno |

En los puestos (`desde`, `hasta`) se llega hasta 99, en `cuantos` hasta 128 y en `ultimas` hasta 20.

## Etapas

Sirven para armar torneos con partes: fase regular y playoffs, Apertura y Clausura, grupos y llaves. Se juegan una atrás de la otra. Lo más cómodo es elegir un modelo en el creador ("Cómo se juega").

```json
{"id": "liga", "type": "liga", "name": "Liga de la Costa", "p": "TIZ", "tier": 1, "formato": "iv", "campeon": "fin", "teams": ["t1", "t2", "t3", "t4", "t5", "t6", "t7", "t8"], "etapas": [
  {"id": "reg", "n": "Fase regular", "tipo": "todos", "vueltas": 2},
  {"id": "fin", "n": "Playoffs", "tipo": "llave", "iv": true, "entran": [{"e": "reg", "desde": 1, "hasta": 4}]}
]}
```

Todas llevan `id` (sin repetir, y que no sea `anual` ni `entrada`), `n` (el nombre) y `tipo`: `"todos"` (todos contra todos) o `"llave"` (eliminación).

| Campo | Para | Qué es | Límite |
|---|---|---|---|
| `entran` | Las dos | Quiénes la juegan: `e` es una etapa anterior o `"anual"`, y `desde` y `hasta` los puestos. `mejores` deja solo a los mejores tantos. Sin `entran`, la juegan todos | 1 a 256 |
| `titulo` | Las dos | Ganarla vale un título con ese nombre | |
| `vueltas` | `todos` | Cuántas ruedas | 1 a 4 |
| `partidos` | `todos` | Cada club juega solo esa cantidad | 1 a 40 |
| `zonas` | `todos` | Cuántos grupos | 1 a 32 |
| `reparto` | `todos` | Cómo se arman los grupos: `"sorteo"` u `"orden"` | |
| `extra` | `todos` | Fechas entre clubes de distintos grupos | 0 a 20 |
| `cruza` | `todos` | `true`: los que quedan libres juegan entre ellos | |
| `suma` | `todos` | `false`: no cuenta para la tabla anual | |
| `puestos` | `todos` | Parte la tabla en grupos: `[[1, 6], [7, 12]]` | |
| `arrastra` | `todos` | Con `puestos`, qué puntos se llevan: `"todo"`, `"mitad"` o `"nada"` | |
| `iv`, `finalIV` | `llave` | `true`: ida y vuelta, en las llaves y en la final | |
| `mejor`, `mejorF` | `llave` | Series al mejor de 3, 5 o 7, en las llaves y en la final | 3, 5 o 7 |
| `golVis` | `llave` | `true`: vale el gol de visitante | |
| `tercero` | `llave` | `true`: hay partido por el tercer puesto | |
| `cruces` | `llave` | `"posicion"`, `"sorteo"` o `"zona"` | |
| `rondas` | `llave` | Juega solo las primeras rondas y quedan varios ganadores | 1 a 8 |
| `total` | `llave` | Completa con la tabla anual hasta ese número | 2 a 256 |
| `directo` | `llave` | Etapas anteriores: si las ganó todas el mismo, gana sin jugar | |

## Más datos, todos opcionales

Si no están, el juego los calcula. Los colores van con `#` y seis cifras. Las imágenes van adentro del archivo, como el escudo.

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

## Un clásico

Los `id` de los dos clubes y el nombre, de hasta 40 letras:

```json
["t1", "t2", "Clásico de la Costa"]
```

## Ajustes

```json
{"sorpresas": "normal", "evolucion": "real", "localia": true}
```

| Campo | Qué es | Valores | Si no está |
|---|---|---|---|
| `sorpresas` | Cuántas veces gana el más débil | `"pocas"`, `"normal"`, `"muchas"` | `"normal"` |
| `evolucion` | Cómo cambian los clubes con los años | `"fijos"`, `"real"`, `"suave"`, `"movido"` | `"real"` |
| `localia` | Si jugar en casa ayuda | `true`, `false` | `true` |

## Historia

`campeones` lleva, por torneo, el año y el `id` del campeón. Si el club no está en el paquete, va su nombre. `previas` lleva, por liga y por año, los puntos y los partidos de cada club: solo hace falta si se desciende por promedio.

```json
{
  "campeones": {"primera": [[2025, "t1"], [2026, "t3"]]},
  "previas": {"primera": {"2026": {"t1": [38, 18], "t2": [31, 18]}}}
}
```

## Las planillas

El creador también lee planillas CSV, de a una liga. Ejemplos: [clubes.csv](plantillas/clubes.csv) y [jugadores.csv](plantillas/jugadores.csv).

- Pesan hasta 4 MB. Un Excel (`.xlsx`) hay que guardarlo antes como CSV.
- Las celdas se separan con punto y coma, coma, tabulador o barra. El juego se da cuenta solo.
- El primer renglón lleva los títulos. El orden de las columnas no importa y las que no conoce las saltea.
- Lo que no entiende lo avisa con el número de renglón, y sigue con lo demás.

**Clubes**

| Columna | Qué va | Límite |
|---|---|---|
| Club | El nombre. Es la única obligatoria, con al menos otra más | 32 letras |
| Codigo | Viene en la planilla que baja el juego: no la toques. Con ella se le puede cambiar el nombre a un club | |
| Sigla | Tres letras | 3 |
| Ciudad, Estadio | Texto | 30 y 40 letras |
| Color 1, Color 2, Color 3 | `#0b5fa5`, o el nombre: rojo, azul, verde, amarillo, negro, blanco, celeste, violeta, naranja, bordo, rosa, gris, marrón, dorado, turquesa | |
| Camiseta | El nombre del estilo ("A rayas") o su letra | |
| Nivel | Número | 1 a 99 |

**Jugadores**

| Columna | Qué va | Límite |
|---|---|---|
| Club | Igual que en la liga | |
| Jugador | El nombre | 32 letras |
| Puesto | ARQ, LD, DFC, LI, MCD, MC, MCO, ED, EI, DC, o en palabras: "lateral derecho". Dos puestos van con barra: `DC/ED` | |
| Edad | Años, o el año en que nació | 15 a 45 |
| Nivel, Techo | Números | 1 a 99 |
| Numero | El de la camiseta | 0 a 99 |
| Pais | El nombre o el código | |

Los jugadores de la planilla reemplazan al plantel que tenía ese club. Los clubes que no aparecen quedan como están.
