# corre_techos.sh carpeta veces temporadas [index]: varias partidas, de a dos
cd /home/claude/master-futbol; mkdir -p $1; python3 -m http.server 8765 >/dev/null 2>&1 & P=$!; sleep 1
seq 1 $2 | xargs -P 2 -I{} sh -c "python3 /home/claude/scripts/mide_techos.py $1/{}.json $3 mundo $4 > $1/{}.log 2>&1"; kill $P
