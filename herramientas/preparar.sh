# Deja todo listo en un entorno nuevo. Antes: clonar los dos repos en /home/claude (master-futbol y master-futbol-paquetes).
cd /home/claude && mkdir -p scripts pq ref && cp master-futbol/herramientas/planteles/*.* scripts/ && cp master-futbol-paquetes/*.json pq/
mkdir -p per/out img && cp master-futbol/herramientas/personajes/* per/ && cp master-futbol/per/*.webp per/out/
# lo que necesita arma_jugadas.py
mkdir -p mocap/jugadas/datos guion jug && cp scripts/../master-futbol/herramientas/planteles/jugadas/LICENCIA-SkillCorner.txt mocap/jugadas/datos/LICENSE && cp master-futbol/herramientas/planteles/jugadas/guiones.json guion/ && cp master-futbol/jugadas.js* jug/
cd master-futbol && { git switch -q planteles 2>/dev/null || git switch -q -c planteles origin/planteles 2>/dev/null || git switch -q -c planteles; }
bash /home/claude/scripts/armar_todo.sh && git diff --stat index.html && echo "listo (si no salió ninguna diferencia, el juego se arma igual que el publicado)"
