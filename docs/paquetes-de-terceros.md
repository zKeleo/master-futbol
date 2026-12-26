# Paquetes hechos por otros: investigación y plan (26/12/2026)

No es consejo legal: hay que confirmarlo con un abogado de marcas antes de salir en Google Play.

## Cómo lo hace World Soccer Champs
- El paquete es un zip con planillas (clubes, jugadores, estadios, competencias) e imágenes .webp, atadas a códigos de una plantilla del juego.
- Cada autor lo sube a su Drive, Dropbox u OneDrive. El jugador toca Importar al empezar una carrera y pega el link directo. No hay galería dentro del juego.
- El estudio publica instrucciones, plantillas y un Discord. Lista los tres más bajados y avisa que no los revisa ni controla, pero esos tres se bajan de su propio sitio (`worldsoccerchamps-dp-local/`). Sus términos no nombran los paquetes. Que lo hagan no prueba que sea legal.
- https://www.monkeyibrowstudios.com/worldsoccerchamps-dp-instructions/v88/instructions.html

## Lo legal
- Manchester United contra Sega (Inglaterra): en 2020 el juez no dejó sumar el reclamo por los parches (quien los usa para jugar no lo hace en el comercio), pero podían volver a pedirlo. Arreglaron en 2021 y el club pasó a llamarse "Man UFC". El reclamo principal era por el nombre solo, sin escudo.
- Google Play: escudos de equipos como ejemplo de infracción, y prohíbe inducir a infringir. Una app que lleva a contenido de usuarios alojado en otro lado también cuenta: términos aceptados, reportar, bloquear, moderar.
- La protección de EE.UU. para quien aloja (DMCA) es solo por derechos de autor, no por marcas, y pide agente registrado y no saber de la infracción.

## Decisión propuesta (falta el ok del usuario)
1. El juego no trae, no aloja, no lista ni promociona paquetes con nombres reales. Importa por link o archivo y tiene el creador.
2. El paquete Mundo real no lo publica el usuario ni alguien en su nombre. Queda para uso privado.
3. Antes de Google Play: `master-futbol-paquetes` a privado y la web sin esa descarga.
4. Más adelante, una galería solo de paquetes inventados, revisados a mano.

## Seguridad
- `misegu.js` / `parche_segu.py` (en `armar_todo.sh`, sin publicar): el nombre de un país podía ejecutar código al cargar un paquete ajeno. Ahora se limpia todo el texto y las claves, se sacan los links de afuera y hay tope de tamaño, para paquetes y partidas. Prueba: `t_pack_malo.py index`.
- Falta: vista previa antes de cargar, links de Drive y Dropbox convertidos solos, compartir desde Android, borrar un paquete, lista de bloqueados por huella.
