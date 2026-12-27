# Cómo hacer y compartir un paquete

Un paquete cambia el mundo del juego: los países, las ligas, las copas, los clubes y los jugadores. Podés armar el tuyo, jugarlo y pasárselo a otros. No hace falta saber programar.

- [Hacerlo desde el celular](#hacerlo-desde-el-celular)
- [Hacerlo en la computadora con planillas](#hacerlo-en-la-computadora-con-planillas)
- [Subirlo y conseguir el link](#subirlo-y-conseguir-el-link)
- [Cargar un paquete](#cargar-un-paquete)
- [Que aparezca en "De la comunidad"](#que-aparezca-en-de-la-comunidad)
- [Las reglas](#las-reglas)
- [Reportar un paquete o pedir que se saque](#reportar-un-paquete-o-pedir-que-se-saque)
- [Preguntas frecuentes](#preguntas-frecuentes)

## Hacerlo desde el celular

1. En "¿Con qué mundo jugás?", tocá **Crear el mío**.
2. Elegí de dónde arrancás:
   - **El mundo entero**: todos los países, con clubes inventados. Le cambiás lo que quieras.
   - **Un solo país**: más chico y rápido de terminar.
   - **De cero**: una liga de 8 clubes.
   - **Mi partida**: los clubes y torneos que estás jugando.
3. En **Clubes**, tocá uno. Vas a ver varias solapas:
   - **Club**: nombre, sigla, ciudad, colores, camiseta, escudo y jugadores.
   - **Ropa**: la titular y la suplente, con mangas, pantalón y medias. También podés usar una imagen de la camiseta.
   - **Ficha**: nombre completo, estadio, técnico, presidente, títulos y goleador histórico.
   - **Arranque**: nivel, plata para fichar, socios e instalaciones.
   - **Más**: mandarlo a otra liga, hacerlo filial, copiarlo o sacarlo.
   
   Tocá un jugador para cambiarle nombre, puesto, nivel, techo, edad y nacionalidad. En **Contrato y cara** están el pie, el sueldo, la cláusula, cuánto vale y su cara.
4. En **Torneos**, elegí uno para cambiarle todo: cómo se juega, los puntos, los ascensos, quiénes entran a cada copa, los campeones de antes, el logo y la importancia. Desde una liga, en **Copas**, tocá un puesto de la tabla para decir a qué copa va. Con **Nuevo torneo** sumás otro.
5. En **Países** está el nombre, el continente, la bandera y la selección. Podés inventar países. En **Clásicos** elegís dos clubes, aunque sean de países distintos. En **Ajustes** decidís cuántas sorpresas hay, cómo cambian los clubes, cuántos cambios se permiten y en qué año arranca.
6. En **Datos**, poné el nombre del paquete, tu apodo y de qué se trata. Ahí mismo el juego te dice qué falta arreglar.
7. Tocá **Probarlo** para ver una fecha jugada, y después **Jugar con él** si querés empezar una partida.

Se guarda solo con cada cambio. Si te equivocás adentro de un club, tocá **Deshacer**.

**Para ir más rápido**, en Clubes:

- **Pegar una lista de nombres** cambia todos los clubes de la liga. Va un nombre por renglón, en el mismo orden en que se ven.
- **Completar con inventados** llena lo que falte.

Adentro de un club, **Pegar una lista** carga los jugadores. Va uno por renglón, y lo que no pongas lo completa el juego:

```
Bruno Tintero, arquero, 24, 75
Nico Mandarina, defensa central, 30, 72
Tomás Bastidor, delantero, 19, 68
```

El orden es nombre, puesto, edad y nivel. También sirve una lista con títulos:

```
Arqueros: Bruno Tintero, Vito Barrilete
Defensas: Nico Mandarina, Leo Jazminero
```

## Hacerlo en la computadora con planillas

Sirve para cambiar muchos clubes o jugadores juntos, con Excel, Google Sheets o LibreOffice.

1. En el celular, creá el paquete y elegí la liga en **Clubes**.
2. Tocá **Cargar una planilla** y bajá la de clubes o la de jugadores.
3. Pasala a la computadora, por mail o por Drive, y abrila.
4. Cambiá lo que quieras. No toques el primer renglón ni la columna Codigo.
5. Guardala como **CSV**. En Excel: Archivo, Guardar como, "CSV UTF-8". En Google Sheets: Archivo, Descargar, "Valores separados por comas".
6. Pasala al celular y, en la misma liga, tocá **Cargar una planilla** y **Buscar la planilla**.
7. El juego te dice qué va a cambiar y qué no entendió, con el número de renglón. Si está bien, tocá **Cargarla**.

Primero va la de clubes y después la de jugadores, porque la segunda busca a los clubes por el nombre.

También podés arrancar con planillas ya hechas, con 8 clubes inventados: [clubes.csv](plantillas/clubes.csv) y [jugadores.csv](plantillas/jugadores.csv). Creá un paquete **De cero** y cargalas en ese orden.

**Si te animás a editar el archivo entero**, bajá [una liga de 8 clubes](plantillas/liga-de-8.json) o [un país con dos divisiones y copa](plantillas/pais-dos-divisiones.json) y abrilo con un editor de texto. En [la página del formato](formato.md) está explicado cada campo.

## Subirlo y conseguir el link

Primero sacá el archivo del juego: tocá **Compartir**, leé las reglas, tocá **Acepto, armarlo** y después **Mandarlo**. Sale un archivo que termina en `.mfp`. Según el teléfono, puede terminar en `.json` o `.txt`: es el mismo paquete.

Podés mandarlo directo por WhatsApp o por mail. Si querés un link, subilo a uno de estos lugares:

**Dropbox**

1. Subí el archivo.
2. Tocá Compartir y copiá el vínculo.

**Google Drive**

Sirve para pasar el archivo, pero no como link dentro del juego: Google no deja que otra página lo baje. Quien lo recibe tiene que descargarlo y cargarlo con **Buscar un archivo**. Para la lista "De la comunidad" usá Dropbox o GitHub.

**Otro sitio**

Sirve si el link empieza con `https://` y baja el archivo sin pedir cuenta ni clave. Por ejemplo, un archivo en un repositorio público de GitHub. No sirven WeTransfer, Mega, MediaFire ni los links de WhatsApp, Telegram o Discord.

El link tiene que ser el del archivo, no el de una carpeta. Antes de pasarlo, probalo en el juego. Si no baja, usá otro sitio o mandá el archivo.

## Cargar un paquete

1. En "¿Con qué mundo jugás?", tocá **Importar**.
2. Pegá el link y tocá **Ver qué trae**. Si tenés el archivo, tocá **Buscar un archivo**.
3. Vas a ver quién lo hizo, cuántos clubes y torneos trae y cuánto pesa. Todavía no cambió nada.
4. Tocá **Empezar con este paquete**, o **Guardarlo para después**.

Empieza una partida nueva. Las que ya tenías quedan como están.

## Que aparezca en "De la comunidad"

"De la comunidad" es una lista de paquetes que cualquiera puede bajar desde el juego. Para que el tuyo esté:

1. Subí el archivo a internet y conseguí el link. El archivo queda en tu cuenta: nosotros no lo guardamos.
2. Mandanos el link, el nombre del paquete y tu apodo a **[FALTA PONER EL MAIL O FORMULARIO]**.
3. Lo revisamos: que cargue, que se pueda jugar y que cumpla las reglas.
4. Si está bien, lo sumamos a la lista. Si no, no aparece.

Tené en cuenta:

- **Si cambiás el archivo, mandalo otra vez.** Aprobamos ese archivo exacto. Si lo reemplazás por otro, el juego no lo carga hasta que lo revisemos de nuevo.
- **Si borrás el archivo o cambiás el link, deja de bajar.**
- No hay estrellas, puntajes ni comentarios.

## Las reglas

1. Todo lo que subís es tuyo o tenés permiso para usarlo: nombres, escudos y fotos.
2. Nada ofensivo, violento ni que discrimine.
3. Nada sexual.
4. Nada de personas que no son públicas: ni nombres completos, ni teléfonos, ni direcciones, ni fotos.
5. Sos responsable de lo que compartís. Si alguien reclama con razón, lo sacás.

Al paquete que no las cumple lo sacamos de la lista.

## Reportar un paquete o pedir que se saque

**Desde el juego:** abrí el paquete para ver qué trae y tocá **Reportar**. Se arma un mensaje con los datos del paquete. Contá qué tiene de malo y mandalo.

**Si algo tuyo está en un paquete sin tu permiso:** escribí a **[FALTA PONER EL MAIL O FORMULARIO]** con el nombre del paquete, qué es tuyo y cómo contactarte.

**Si el paquete es tuyo y ya no lo querés en la lista:** pedilo en el mismo lugar.

Sacarlo de la lista no borra el archivo de internet. Eso lo puede hacer quien lo subió, o el sitio donde está.

## Preguntas frecuentes

**¿Se pierde mi partida si cargo un paquete?**
No. Empieza una partida nueva y la otra queda guardada. Si no te queda lugar, primero tenés que borrar alguna.

**¿Qué lleva el archivo que comparto?**
Lo que hay en el paquete: clubes, torneos, jugadores y los datos que escribiste. No lleva tus partidas ni nada de tu teléfono. A los escudos se les saca el lugar y la fecha de la foto.

**¿Se puede cerrar el juego a mitad de camino?**
Sí. Los cambios se guardan en el momento. Lo que estés escribiendo en un cuadro y todavía no aceptaste se puede perder.

**¿Dónde se guardan mis paquetes?**
En tu teléfono. Si lo cambiás o borrás los datos del juego, se pierden. Para tener una copia, compartilo y guardá el archivo.

**¿Cuántos puedo hacer?**
Hasta 20. Cada uno puede tener hasta 3.000 clubes, 64 por liga y 40 jugadores por club.

**¿Tengo que cargar todos los jugadores?**
No. Si un club no tiene plantel, el juego se lo inventa.

**¿Puedo ponerles escudo a los clubes?**
Sí, con una imagen tuya: PNG, JPG o WebP. El juego la achica solo.

**¿Puedo cambiar un paquete que hizo otro?**
Desde el juego, por ahora no.

**Mi planilla no carga.**
Fijate que sea un CSV y no un Excel, y que el primer renglón tenga los títulos. Si dice que un club no está, es porque el nombre no coincide con el de la liga.

**El link no funciona.**
Fijate que cualquiera pueda abrirlo sin cuenta, y que sea del archivo y no de una carpeta. Si sigue igual, bajalo vos y cargalo con **Buscar un archivo**.

**¿Cuánto puede pesar?**
Hasta 57 MB. Conviene que no pase de 16, para que se pueda bajar con poco internet.
