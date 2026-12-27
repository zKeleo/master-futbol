# pub.sh NUMERO "mensaje": sube el número, guarda los scripts, publica y espera a que esté en línea
cd /home/claude/master-futbol; [ "$(git branch --show-current)" = planteles ] || exit 1
sed -i "s/master-futbol-v[0-9]*/master-futbol-v$1/" sw.js
sed -i "s/const JUEGO_V=[0-9]*/const JUEGO_V=$1/" index.html
# la política de seguridad va última (lleva la huella del código) y, si la revisión falla, no se publica
python3 /home/claude/scripts/parche_csp.py index.html || exit 1
python3 herramientas/planteles/auditoria/audita_segu.py /home/claude/master-futbol || { echo 'NO SE PUBLICÓ: falló la revisión de seguridad'; exit 1; }
for f in /home/claude/scripts/{armar_todo.sh,parche_*.py,mi*.js,mi*.css,t_*.py,v68_*.py,comunidad.py,pub.sh,mkfp.py,probar.sh}; do b=$(basename $f); case $b in t_x*|t_ini*|t_fp[24m]*) ;; *) cp $f herramientas/planteles/;; esac; done
git add -A; git status --short | head -30; git ls-files -s | grep ^160000 && exit 1
git -c user.name=zKeleo -c user.email=zKeleo@users.noreply.github.com commit -qm "v$1: $2"; git switch -q main && git merge -q --ff-only planteles && git -c push.negotiate=true push -q origin main; git switch -q planteles
L=$(md5sum < index.html); U=https://zkeleo.github.io/master-futbol
for i in $(seq 1 16); do sleep 7; v=$(curl -s "$U/sw.js?x=$RANDOM" | grep -o "master-futbol-v[0-9]*"|head -1); [ "$v" = "master-futbol-v$1" ] && break; done; echo "$v"; [ "$(curl -s "$U/index.html?x=$RANDOM" | md5sum)" = "$L" ] && echo "igual en línea" || echo "DISTINTO"
